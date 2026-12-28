"""Etiketlerdeki sınıf numaralarını ortak listedeki numaralara çevirir.

Kullanım: python araclar/numara_cevir.py <etiket klasörü> eski=yeni eski=yeni ...
Örnek:    python araclar/numara_cevir.py OrnekTakim/labels 0=40 1=57 2=12

Bir kere çalıştırın, ikinci çalıştırmada numaralar bir daha çevrilir.
"""
import collections
import glob
import os
import re
import sys

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

SINIF_LISTESI = {"classes.txt", "predefined_classes.txt"}  # etiket değil, atlanır


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    ciftler = [re.fullmatch(r"(\d+)=(\d+)", c) for c in sys.argv[2:]]
    if len(sys.argv) < 3 or not all(ciftler):
        sys.exit(__doc__)
    klasor = sys.argv[1]
    harita = {int(c[1]): int(c[2]) for c in ciftler}
    with open(os.path.join(REPO, "siniflar.yaml"), encoding="utf-8") as f:
        adlar = {int(no): ad.strip() for no, ad in re.findall(r"^\s+(\d+):\s*(.+)$", f.read(), re.M)}
    for yeni in harita.values():
        if adlar.get(yeni, "Kullanılmıyor").startswith("Kullanılmıyor"):
            sys.exit(f"{yeni} numarası kullanılamaz: {adlar.get(yeni, 'siniflar.yaml dosyasında yok')}")

    # Önce hepsini oku, bir sorun varsa hiçbir dosyayı değiştirme.
    sonuc, sayi = {}, collections.Counter()
    for yol in sorted(glob.glob(os.path.join(glob.escape(klasor), "*.txt"))):
        if os.path.basename(yol).lower() in SINIF_LISTESI:
            continue
        satirlar = []
        with open(yol, encoding="utf-8-sig") as f:
            for no, satir in enumerate(f, 1):
                if not satir.strip():
                    continue
                eski, *kutu = satir.split()
                if not eski.isdigit() or int(eski) not in harita:
                    sys.exit(f"{yol}, satır {no}: {eski} için karşılık yazmadınız. Hiçbir dosya değişmedi.")
                satirlar.append(" ".join([str(harita[int(eski)]), *kutu]) + "\n")
                sayi[int(eski)] += 1
        sonuc[yol] = "".join(satirlar)
    if not sonuc:
        sys.exit(f"{klasor} klasöründe .txt dosyası yok")

    for yol, metin in sonuc.items():
        with open(yol, "w", encoding="utf-8") as f:
            f.write(metin)
    print(f"{len(sonuc)} dosya çevrildi.")
    for eski, yeni in sorted(harita.items()):
        print(f"  {eski} -> {yeni} {adlar[yeni]}: {sayi[eski]} kutu")


if __name__ == "__main__":
    main()
