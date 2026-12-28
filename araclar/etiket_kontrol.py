"""PR'daki etiketleri kontrol eder.

Kullanım: python araclar/etiket_kontrol.py [taban] [yeni]
Örnek:    python araclar/etiket_kontrol.py origin/master HEAD

Sadece iki commit arasında değişen dosyalara bakar.
"""
import collections
import os
import re
import subprocess
import sys

EN_AZ = 500
YASAK = {".jpg", ".jpeg", ".png", ".bmp", ".webp", ".heic", ".zip", ".rar", ".7z", ".tar", ".gz"}
GEREKSIZ = {".ds_store", "desktop.ini", "thumbs.db"}
SINIF_LISTESI = {"classes.txt", "predefined_classes.txt", "obj.names"}
ORTAK = {".github", "araclar"}  # takım klasörü olmayanlar
LISTE = "siniflar.yaml"
ETIKET = re.compile(r"[^/]+/([^/]+/)?labels/[^/]+\.txt")
ROBOFLOW = re.compile(r"\.rf\.[0-9a-zA-Z]{16,}\.txt$")


def git(*args, girdi=None):
    komut = ["git", "-c", "core.quotepath=off", *args]
    return subprocess.run(komut, input=girdi, capture_output=True, check=True).stdout


def liste(*args):
    return [p for p in git(*args).decode("utf-8", "replace").split("\0") if p]


def oku(commit, yollar):
    """Dosyaları tek seferde okur, {yol: içerik} döndürür."""
    kimlik = {}
    for satir in liste("ls-tree", "-r", "-z", commit):
        bilgi, yol = satir.split("\t", 1)
        kimlik[yol] = bilgi.split()[2]
    cikti = git("cat-file", "--batch", girdi="".join(kimlik[y] + "\n" for y in yollar).encode())
    sonuc, i = {}, 0
    for yol in yollar:
        son = cikti.index(b"\n", i)
        boyut = int(cikti[i:son].split()[2])
        sonuc[yol] = cikti[son + 1:son + 1 + boyut]
        i = son + boyut + 2
    return sonuc


def sinif_listesi(commit):
    metin = oku(commit, [LISTE])[LISTE].decode("utf-8")
    return {int(no): ad.strip() for no, ad in re.findall(r"^\s+(\d+):\s*(.+)$", metin, re.M)}


def satir_hatasi(satir, siniflar):
    q = satir.split()
    if len(q) != 5:
        return f"Satırda 5 değer olmalı, {len(q)} tane var: sınıf x y genişlik yükseklik"
    if not re.fullmatch(r"\d+", q[0]):
        return f"Sınıf numarası 0 ya da daha büyük bir tam sayı olmalı: {q[0]}"
    ad = siniflar.get(int(q[0]))
    if ad is None:
        return f"{q[0]} numaralı sınıf {LISTE} dosyasında yok"
    if ad.startswith("Kullanılmıyor"):
        return f"{q[0]} numaralı sınıf artık kullanılmıyor: {ad}"
    try:
        x, y, w, h = map(float, q[1:])
    except ValueError:
        return "Koordinatlar sayı olmalı"
    if not all(0 <= v <= 1 for v in (x, y, w, h)):
        return "Koordinatlar 0 ile 1 arasında olmalı"
    if w == 0 or h == 0:
        return "Kutunun genişliği ya da yüksekliği 0"
    if min(x - w / 2, y - h / 2) < -0.01 or max(x + w / 2, y + h / 2) > 1.01:
        return "Kutu görüntünün dışına taşıyor"
    return None


def kontrol(taban, yeni):
    hatalar, uyarilar = [], []
    degisen = liste("diff", "--name-only", "-z", "--no-renames", "--diff-filter=AM", taban, yeni)
    eski_takimlar = {p.rstrip("/") for p in liste("ls-tree", "--name-only", "-z", taban)}
    hepsi = liste("ls-tree", "-r", "--name-only", "-z", yeni)
    takimlar = collections.defaultdict(list)

    for yol in degisen:
        ad, uzanti = os.path.basename(yol), os.path.splitext(yol)[1].lower()
        if uzanti in YASAK:
            hatalar.append((yol, 0, "Görüntü ve arşivler repoya değil Drive'a yüklenmeli"))
        elif ad.lower() in GEREKSIZ or "/.idea/" in f"/{yol}":
            hatalar.append((yol, 0, "Bu dosya repoda durmamalı"))
        elif "/" in yol and yol.split("/")[0] not in ORTAK:
            if ad.lower() in SINIF_LISTESI:
                hatalar.append((yol, 0, f"Sınıf listesi {LISTE} dosyasında, bu dosyayı silin"))
                continue
            takimlar[yol.split("/")[0]].append(yol)
            if uzanti == ".txt" and not ETIKET.fullmatch(yol):
                hatalar.append((yol, 0, "Etiketler <Takım>/labels klasöründe olmalı"))
            elif uzanti == ".xml":
                hatalar.append((yol, 0, "Etiketler XML değil, YOLO biçiminde .txt olmalı"))

    etiketler = [y for d in takimlar.values() for y in d if ETIKET.fullmatch(y)]
    icerik = oku(yeni, etiketler)
    ortak_liste = sinif_listesi(yeni)
    siniflar, kutu, bos = collections.defaultdict(set), collections.Counter(), collections.defaultdict(list)
    for yol in etiketler:
        takim = yol.split("/")[0]
        try:
            satirlar = icerik[yol].decode("utf-8-sig").splitlines()
        except UnicodeDecodeError:
            hatalar.append((yol, 0, "Dosya düz metin değil"))
            continue
        gorulen = set()
        for no, satir in enumerate(satirlar, 1):
            if not satir.strip():
                continue
            hata = satir_hatasi(satir, ortak_liste)
            if not hata and tuple(satir.split()) in gorulen:
                hata = "Aynı kutu iki kere yazılmış"
            gorulen.add(tuple(satir.split()))
            if hata:
                hatalar.append((yol, no, hata))
            else:
                siniflar[takim].add(int(satir.split()[0]))
                kutu[takim] += 1
        if not gorulen:
            bos[takim].append(yol)

    ozet = []
    for takim in sorted(takimlar):
        if bos[takim]:
            uyarilar.append((bos[takim][0], 0, f"{len(bos[takim])} etiket boş, ilki bu. Görüntülerinde levha yoksa sorun değil"))
        if any(ROBOFLOW.search(y) for y in takimlar[takim]):
            uyarilar.append((takim, 0, "Etiket adlarında Roboflow eki var (.rf. ile başlayan kısım). Drive'daki görüntülerin adları da birebir aynı olmalı"))
        sayi = sum(1 for y in hepsi if y.startswith(takim + "/") and ETIKET.fullmatch(y))
        if takim not in eski_takimlar and sayi < EN_AZ:
            hatalar.append((takim, 0, f"En az {EN_AZ} etiketli görüntü lazım, {sayi} tane var"))
        beniokur = f"{takim}/README.md"
        if beniokur not in hepsi:
            hatalar.append((beniokur, 0, "README.md yok, takımınızı ve görüntüleri nerede çektiğinizi kısaca yazın"))
        ozet.append((takim, sayi, kutu[takim], len(siniflar[takim])))
    return hatalar, uyarilar, ozet


def rapor(hatalar, uyarilar, ozet, sinir=30):
    satirlar = ["## Etiket kontrolü", ""]
    satirlar.append("Sorun yok." if not hatalar else f"{len(hatalar)} hata var, düzeltip aynı branch'e gönderin. PR'ı yeniden açmanıza gerek yok.")
    if ozet:
        satirlar += ["", "| Takım | Etiket dosyası | Bu PR'daki kutu | Sınıf |", "|---|---:|---:|---:|"]
        satirlar += [f"| {t} | {s} | {k} | {c} |" for t, s, k, c in ozet]
    for baslik, kayitlar in (("Hatalar", hatalar), ("Uyarılar", uyarilar)):
        if kayitlar:
            satirlar += ["", f"### {baslik}", ""]
            satirlar += [f"- `{y}`{f', satır {n}' if n else ''}: {m}" for y, n, m in kayitlar[:sinir]]
            if len(kayitlar) > sinir:
                satirlar.append(f"- ve {len(kayitlar) - sinir} tane daha")
    return "\n".join(satirlar) + "\n"


def kacis(metin):
    return metin.replace("%", "%25").replace("\r", "%0D").replace("\n", "%0A").replace(":", "%3A").replace(",", "%2C")


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    taban = sys.argv[1] if len(sys.argv) > 1 else "origin/master"
    yeni = sys.argv[2] if len(sys.argv) > 2 else "HEAD"
    hatalar, uyarilar, ozet = kontrol(taban, yeni)
    metin = rapor(hatalar, uyarilar, ozet)
    print(metin)
    if os.environ.get("GITHUB_STEP_SUMMARY"):
        with open(os.environ["GITHUB_STEP_SUMMARY"], "a", encoding="utf-8") as f:
            f.write(metin)
        for tur, kayitlar in (("error", hatalar), ("warning", uyarilar)):
            for yol, no, mesaj in kayitlar[:10]:
                print(f"::{tur} file={kacis(yol)},line={no or 1}::{mesaj}")
    return 1 if hatalar else 0


if __name__ == "__main__":
    sys.exit(main())
