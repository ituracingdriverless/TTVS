"""Görüntüleri etiketlerle eşleştirip eğitime hazır tek bir klasör oluşturur.

Kullanım: python araclar/birlestir.py <görüntüler> <çıktı>
Örnek:    python araclar/birlestir.py D:/TTVS D:/ttvs-egitim

<görüntüler> Drive'dan indirilen TTVS klasörü. İçindeki takım klasörlerinin adı
repodakilerle aynı olmalı, zip ve rar dosyalarını önce açın.
"""
import collections
import os
import shutil
import sys
import unicodedata

UZANTI = {".jpg", ".jpeg", ".png", ".bmp", ".webp"}
ATLA = {"BeeM"}  # etiketlerin yarısı görüntülerle eşleşmiyor, düzelince buradan çıkarın
REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def sade(metin):
    return unicodedata.normalize("NFC", metin).casefold()


def goruntuler(kok):
    """{takım: {ad: [yollar]}}"""
    sonuc = collections.defaultdict(lambda: collections.defaultdict(list))
    for klasor, _, dosyalar in os.walk(kok):
        takim = sade(os.path.relpath(klasor, kok).split(os.sep)[0])
        for d in dosyalar:
            ad, uzanti = os.path.splitext(d)
            if uzanti.lower() in UZANTI:
                sonuc[takim][sade(ad)].append(os.path.join(klasor, d))
    return sonuc


def sec(adaylar, parca):
    """Takımın görüntüleri parçalara ayrılmışsa sadece etiketin parçasındakine bakar."""
    if parca:
        adaylar = [y for y in adaylar if sade(parca) in map(sade, y.split(os.sep))]
    return adaylar[0] if adaylar else None


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    kaynak, cikti = map(os.path.abspath, sys.argv[1:])
    bulunan = goruntuler(kaynak)
    for d in ("images", "labels"):
        os.makedirs(os.path.join(cikti, d), exist_ok=True)

    print(f"{'Takım':32} {'Etiket':>7} {'Görüntüsü yok':>14}")
    for takim in sorted(set(os.listdir(REPO)) - ATLA):
        toplam = eksik = 0
        for klasor, _, dosyalar in os.walk(os.path.join(REPO, takim)):
            if os.path.basename(klasor) != "labels":
                continue
            parca = os.path.relpath(os.path.dirname(klasor), os.path.join(REPO, takim))
            parca = "" if parca == "." else parca
            for d in sorted(dosyalar):
                ad = os.path.splitext(d)[0]
                toplam += 1
                goruntu = sec(bulunan[sade(takim)][sade(ad)], parca)
                if goruntu is None:
                    eksik += 1
                    continue
                yeni = "__".join(p for p in (takim, parca, ad) if p)
                uzanti = os.path.splitext(goruntu)[1].lower()
                shutil.copyfile(goruntu, os.path.join(cikti, "images", yeni + uzanti))
                shutil.copyfile(os.path.join(klasor, d), os.path.join(cikti, "labels", yeni + ".txt"))
        if toplam:
            print(f"{takim:32} {toplam:7} {eksik:14}")

    with open(os.path.join(REPO, "siniflar.yaml"), encoding="utf-8") as f:
        siniflar = f.read()
    with open(os.path.join(cikti, "data.yaml"), "w", encoding="utf-8") as f:
        f.write("train: images\nval: images  # doğrulama için ayrı görüntü ayırın\n\n" + siniflar)


if __name__ == "__main__":
    main()
