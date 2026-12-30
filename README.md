# TTVS (Türkiye Trafik Veri Seti)
<a href="https://imgbb.com/"><img src="https://cdn.webshopapp.com/shops/94414/files/54949672/turkey-flag-icon-free-download.jpg" alt="turkey-flag-icon-32" border="0" height=32 ></a><small> Trafik İşaretleri Veri Seti </small> <br>
<sub> <i> Veri seti paylaştıkça çoğalır! </i></sub>

![Katılımcı 73](https://img.shields.io/badge/Katılımcı-73-green.svg)
![Görüntü 60575](https://img.shields.io/badge/Görüntü-60575-blue.svg)

#### Veri seti kullanıma tekrar açılmıştır!!

## Veri setine nasıl erişebilirim?
Bu veri setine erişebilmek için en az 500 adet görüntüyü etiketlemeniz gerekmektedir. Bu şekilde veri setimizin doğal bir şekilde büyümesini sağlıyoruz.

## Etiketlemek için elimizde görüntü/levha yok.
Merak etmeyin, levha satın almanıza gerek yok. Google Haritalar üzerinden tüm şehirlerimizi hız limiti olmadan gezebilirsiniz.


## Veri setine nasıl katkıda bulunurum?

Kısaca: bize mail atıyorsunuz, görüntüleri Drive'a, etiketleri GitHub'a yüklüyorsunuz. Aşağıda takım adı olarak `OrnekTakim` kullandık, siz kendi takımınızın adını yazın.

### 1. Bize yazın

[ituracingdriverless@gmail.com](mailto:ituracingdriverless@gmail.com) adresine takımınızın adını, yaklaşık kaç görüntünüz olduğunu ve Drive'da kullanacağınız Google hesabını yazın. Size bir yükleme klasörü açıp linkini gönderelim.

### 2. Görüntüleri adlandırın

Her görüntünün adı farklı olsun. Türkçe karakter ve boşluk kullanmayın, takım adınızla başlatmanız yeterli:

```
ornektakim_0001.jpg
ornektakim_0002.jpg
```

Adları etiketlemeye başlamadan önce verin. Etiket ve görüntü birbirini adından bulur, sonradan sadece birinin adı değişirse eşleşme bozulur.

### 3. Etiketleyin

[LabelImg](https://github.com/HumanSignal/labelImg), [makesense.ai](https://www.makesense.ai) ya da [CVAT](https://www.cvat.ai) gibi bir programla görüntüdeki her levhayı ve trafik ışığını kutu içine alın, sonucu **YOLO** biçiminde kaydedin.

Her görüntü için aynı adda bir `.txt` dosyası oluşur: `ornektakim_0001.jpg` için `ornektakim_0001.txt`. Dosyada her satır bir kutudur. İki levha olan bir görüntünün etiketi, son haliyle şöyle görünür:

```
40 0.500000 0.333333 0.062500 0.111111
12 0.750000 0.400000 0.050000 0.088889
```

Beş sayı sırasıyla sınıf numarası, kutunun merkezinin x ve y konumu, genişliği ve yüksekliğidir. Son dördü piksel değil, görüntünün boyutuna orandır, o yüzden 0 ile 1 arasında olur.

İlk satırın hesabı, 1280x720 bir görüntüde sol üst köşesi (600, 200), sağ alt köşesi (680, 280) olan "Dur" levhası için:

| Değer | Hesap | Sonuç |
|---|---|---:|
| Sınıf | `siniflar.yaml` içinde "Dur" | 40 |
| x merkez | (600 + 680) / 2 / 1280 | 0.500000 |
| y merkez | (200 + 280) / 2 / 720 | 0.333333 |
| Genişlik | (680 - 600) / 1280 | 0.062500 |
| Yükseklik | (280 - 200) / 720 | 0.111111 |

Bu hesabı etiketleme programı sizin yerinize yapar. Sizin dikkat etmeniz gereken sınıf numarası, onu 6. adımda düzelteceğiz.

### 4. Görüntüleri Drive'a yükleyin

Görüntüleri size gönderdiğimiz klasöre zip yapmadan yükleyin. Adları etiketlerle aynı olmalı.

### 5. Etiketleri GitHub'a hazırlayın

Bilgisayarınızda [Git](https://git-scm.com/downloads) ve [Python](https://www.python.org/downloads/) kurulu olmalı. Mac ve Linux'ta komutlardaki `python` yerine `python3` yazın. Daha önce pull request açmadıysanız önce [bu videoyu](https://youtu.be/N_qEmSRsFlI) izleyin.

1. Bu sayfanın sağ üstündeki **Fork** düğmesine basın. Depo kendi hesabınıza kopyalanır.
2. Kopyayı bilgisayarınıza indirin. Depoda 60 binden fazla dosya var, bu komutlar sadece size gerekenleri indirir. `KULLANICI` yerine GitHub kullanıcı adınızı yazın:

    ```
    git clone --filter=blob:none --sparse https://github.com/KULLANICI/TTVS.git
    cd TTVS
    git sparse-checkout set araclar OrnekTakim
    git switch -c ornek-takim
    ```

3. `TTVS` klasörünün içinde takımınız için bir klasör açın ve etiketleri `labels` klasörüne koyun:

    ```
    TTVS/
      OrnekTakim/
        README.md
        labels/
          ornektakim_0001.txt
          ornektakim_0002.txt
          ...
    ```

4. Klasörünüzdeki `README.md` dosyasına takımınızı ve görüntüleri nerede çektiğinizi yazın. Birkaç cümle yeter:

    ```
    # Örnek Takım

    512 görüntü, 803 etiket.

    Görüntüler 2026 baharında Kocaeli'de telefonla çekildi.
    ```

Görüntüleri ve zip dosyalarını buraya koymayın, onların yeri Drive.

### 6. Sınıf numaralarını çevirin

Etiketleme programları sınıflara sizin eklediğiniz sırayla 0, 1, 2 diye numara verir. LabelImg bu sırayı `classes.txt` dosyasına yazar, ilk satır 0'dır. Bu veri setinde ise her levhanın numarası [siniflar.yaml](siniflar.yaml) dosyasında yazar ve bütün takımlarda aynıdır. Örneğin:

| Levha | Sizin numaranız | Ortak numara |
|---|---:|---:|
| Dur | 0 | 40 |
| Durak | 1 | 57 |
| Sola Dönülmez | 2 | 12 |

Levhanız `siniflar.yaml` içinde yoksa önce listenin en sonuna, sıradaki numarayla ekleyin. Var olan numaraları değiştirmeyin.

Bu örnekte çevirme komutu şöyle olur:

```
python araclar/numara_cevir.py OrnekTakim/labels 0=40 1=57 2=12
```

Komut sonunda hangi levhadan kaç kutu olduğunu yazar, beklediğiniz gibi mi diye bakın. Sadece bir kere çalıştırın. Etiketlerken zaten ortak numaraları kullandıysanız bu adımı atlayın.

### 7. Kontrol edip gönderin

```
git add .
git commit -m "OrnekTakim etiketleri eklendi"
python araclar/etiket_kontrol.py
```

Git ilk commit'te adınızı ve mailinizi sorarsa ekranda yazan iki `git config` komutunu kendi bilgilerinizle çalıştırıp devam edin. "LF will be replaced by CRLF" uyarıları sorun değil.

Kontrol "Sorun yok." diyorsa gönderin:

```
git push -u origin ornek-takim
```

Hata varsa hangi dosyanın hangi satırında olduğu yazar. Düzeltip bu adımdaki komutları yeniden çalıştırın. Sık çıkanlar:

| Mesaj | Ne yapmalı |
|---|---|
| Satırda 5 değer olmalı | Etiketler poligon olarak kaydedilmiş olabilir, kutu olarak yeniden dışa aktarın |
| Koordinatlar 0 ile 1 arasında olmalı | Koordinatlar piksel olarak kaydedilmiş, YOLO biçimini seçin |
| ... numaralı sınıf siniflar.yaml dosyasında yok | 6. adımdaki gibi numarayı çevirin ya da levhayı listeye ekleyin |
| Sınıf listesi siniflar.yaml dosyasında, bu dosyayı silin | LabelImg'in oluşturduğu `classes.txt` dosyasını silin |
| En az 500 etiketli görüntü lazım | Eksik etiketleri `labels` klasörüne ekleyin |

### 8. Pull request açın

GitHub'da kendi kopyanızın sayfasına girip **Compare & pull request** düğmesine basın. Açıklamaya mailde yazdığınız takım adını ve kaç görüntü yüklediğinizi yazın.

Aynı kontrol PR'da otomatik çalışır. İlk PR'ınızsa bizim başlatmamız gerekebilir. Kırmızı çarpı çıkarsa yeni PR açmayın, düzeltip aynı branch'e gönderin, kontrol yeniden çalışır.

<h4>Görüntüleri ve etiketleri gözden geçirip PR'ınızı birleştirdikten sonra <b>veri setinin tamamına</b> erişiminizi açarız.</h4>

## Veri setini nasıl kullanırım?

Erişiminiz açılınca Drive'daki `TTVS` klasörünü indirin, içindeki zip ve rar dosyalarını kendi takım klasörlerine açın. Etiketler için bu depoyu da indirin (`git clone https://github.com/ituracingdriverless/TTVS.git`).

Görüntüler Drive'da, etiketler burada olduğu için ikisini birleştiren bir script var. Görüntüler `D:/TTVS` klasöründeyse, indirdiğiniz deponun içinde şunu çalıştırın:

```
python araclar/birlestir.py D:/TTVS D:/ttvs-egitim
```

`D:/ttvs-egitim` içinde eğitime hazır `images` ve `labels` klasörleriyle `data.yaml` oluşur. Script her takım için görüntüsü bulunamayan etiketlerin sayısını da yazar. Bazı eski takımların görüntüleri elimizde yok, onlarda bu sayı yüksek çıkar.

`data.yaml` eğitim ve doğrulama için aynı klasörü gösterir. Eğitime başlamadan önce doğrulama için ayrı görüntü ayırın.

--------------------------------

## Katılımcılar

Bütün takımlar [siniflar.yaml](siniflar.yaml) dosyasındaki ortak sınıf numaralarını kullanıyor. Eski numaralar ve eski klasör düzeni [v1](https://github.com/ituracingdriverless/TTVS/tree/v1) etiketinde.


| Katılımcı | Görüntü | Etiket |
|---|---:|---:|
| [ITU Racing Driverless](ITU-RacingDriverless) | 1264 | 1908 |
| [1.5 Adana Otonom](1.5%20Adana%20Otonom) | 559 | 953 |
| [AFZ01](AFZ01) | 527 | 860 |
| [AI2X](AI2X) | 796 | 1872 |
| [AITT](AITT) | 515 | 722 |
| [ASU](ASU) | 500 | 758 |
| [ACAR](Acar) | 481 | 616 |
| [AKÜ Bilgisayar Mühendisliği](Ak%C3%BC_Bilgisayar_M%C3%BChendisli%C4%9Fi) | 510 | 597 |
| [Alkanlar](Alkanlar) | 705 | 840 |
| [Atilim Racing-AV](Atilim%20Racing-AV) | 544 | 1204 |
| [Atlas Otonom](AtlasOtonom) | 507 | 1066 |
| [BOUN BURST](BURST) | 510 | 511 |
| [Basarsoft](Basarsoft) | 1097 | 1315 |
| [BeeM](BeeM) | 996 | 1293 |
| [BeeRide](BeeRide) | 514 | 531 |
| [Bilkent BPC Turtle](Bilkent_BPC_Turtle) | 520 | 520 |
| [Biruni Üni -Gencer](Biruni%20%C3%9Cni%20-Gencer) | 125 | 134 |
| [Bit](Bit) | 523 | 780 |
| [BTU Elektronomi](Btu-Elektronomi) | 500 | 501 |
| [CeitssLab](CeitssLab) | 745 | 1055 |
| [CUKUROVA Hidromobil](Cukurova_Hidromobil) | 1201 | 1763 |
| [DTSIS](DTSIS) | 564 | 673 |
| [Duscart Dumlupınar](DUSCART) | 842 | 992 |
| [Dukate](Dukate) | 502 | 502 |
| [ETOTEK ErciyesOtonom](ETOTEK%20ErciyesOtonom) | 3801 | 3783 |
| [EVA Otonom](EVA-Otonom) | 846 | 1410 |
| [Fesleğen](Feslegen) | 499 | 533 |
| [GMOAT](GMOAT) | 503 | 693 |
| [GTU](GTU) | 10919 | 14185 |
| [GobeklitepeOSAT](GobeklitepeOSAT) | 550 | 744 |
| [GumusArge](GumusArge) | 503 | 646 |
| [HK Tech](HK-Tech) | 1134 | 2246 |
| [HUMA](HUMA) | 716 | 883 |
| [HUNKAR](HUNKAR) | 570 | 599 |
| [ISA REVO](ISA_REVO) | 500 | 521 |
| [ITU GAE](ITU-GAE) | 600 | 954 |
| [KATOT](KATOT) | 513 | 664 |
| [KU AIRS](KU-AIRS-Spark) | 508 | 532 |
| [KUDRET](KUDRET) | 590 | 1010 |
| [Kasva](Kasva) | 543 | 872 |
| [Kızılelma](K%C4%B1z%C4%B1l-Elma) | 1279 | 1996 |
| [METU Funtastics](METU_Funtastics) | 556 | 563 |
| [Marmarover](Marmarover) | 511 | 719 |
| [Moonlox](Moonlox) | 500 | 651 |
| [Mostra](Mostra) | 1308 | 1600 |
| [Noodles](Noodles) | 504 | 692 |
| [Nova Drive](Nova%20Drive) | 507 | 520 |
| [ODTU TEK](ODTU_TEK) | 503 | 914 |
| [Parabol](Parabol) | 511 | 964 |
| [Raclab Sigun](RACLAB-Sigun) | 503 | 716 |
| [ROTA Akdeniz](ROTA_Akdeniz) | 500 | 501 |
| [ROTA Marmara](RoTa%20Marmara) | 500 | 501 |
| [SDU-OtoTech](SDU-OtoTech) | 507 | 693 |
| [SUBU-AISET](SUB%C3%9C-AISET) | 633 | 1250 |
| [SamRobotik](SamRobotik) | 524 | 551 |
| [Simsek Mcqueen](SimsekMcqueen) | 498 | 897 |
| [TEAM-Biruni](TEAM-Biruni) | 520 | 782 |
| [Team IMU](TEAM-IMU) | 520 | 583 |
| [TTTech Auto Turkey](TTTechAuto) | 515 | 1064 |
| [TrafficEye](TrafficEye) | 506 | 1344 |
| [UTF-8](UTF-8) | 978 | 1108 |
| [UludagOTAGG](UludagOTAGG) | 500 | 1222 |
| [VoltaTeam](VoltaTeam) | 593 | 1103 |
| [Xenos](Xenos) | 540 | 1591 |
| [YTU AESK](YTU-AESK) | 1771 | 2788 |
| [YTU Astrid](YTU-Astrid) | 572 | 579 |
| [Yeditepe Automotive](Yeditepe-Automotive) | 522 | 659 |
| [emreekiz](emreekiz) | 501 | 579 |
| [erdituna](erdituna) | 502 | 613 |
| [mahmouddello](mahmouddello) | 510 | 714 |
| [moruex](moruex) | 512 | 1198 |
| [SavHascelik](savhascelik) | 502 | 1668 |
| [İLTELİS](%C4%B0LTEL%C4%B0S) | 1811 | 2554 |
| [İTÜ EV](%C4%B0T%C3%9C%20EV) | 469 | 907 |
| [İYTE BoldPilot](%C4%B0YTE_BoldPilot) | 500 | 500 |
| **Toplam** | **61530** | **87525** |


![ITU Racing Driverless](https://avatars0.githubusercontent.com/u/60224556?s=200&v=4 "ITU Racing Driverless")
<!---
<img src="https://img.techpowerup.org/200320/gtu-logo.png" width="250" height='200'>
<br>
<img src="https://img.techpowerup.org/200529/air.png" width="200" height='200'>
<br>
<img src="https://img.techpowerup.org/200529/feslegen.png" width="200" height='200'>
<br>
<img src="https://img.techpowerup.org/200814/download.png" width="200" height='200'>
<img src="https://img.techpowerup.org/200816/evalogo.png" width="200" height='200'>
<img src="https://img.techpowerup.org/201112/hydromobilelogotransparan.png" width="200" height='200'>
-->
<img src="https://i.ibb.co/8Mnb2x0/aitt-logo.jpg" width="200" height='200'>
<img src="https://i.ibb.co/Hhf8C1j/1608217690955.jpg" width="200" height='200'>
<img src="https://i.ibb.co/YWWMKy8/gaelogo.jpg" width="200" height='200'>
<img src="https://i.ibb.co/D8N83ZL/tttech-auto-s.jpg" width="200" height='200'>
<img src="https://i.ibb.co/Njs6byX/rota.jpg" width="200" height='200'></a>
<img src="https://i.ibb.co/DYh3Zkp/team-imu2.jpg" width="200" height='200'></a>
<img src="https://i.hizliresim.com/587kqva.png" width="200" height='200'>
<img src="https://i.ibb.co/gSNT7rb/logopng.png" width="200" height='200'>
<img src="https://user-images.githubusercontent.com/60902294/117417813-65b4dc80-af23-11eb-8092-7696a2c0b2b8.png" width="200" height='150'>
<img src="https://i.ibb.co/Tb3xVKs/logo.png" width="200" height='200'>
<img src="https://i.ibb.co/gvZfG5m/YTU-Astrid.jpg" width="200" height='200'>
<img src="https://i.ibb.co/9cK1Kyp/DUSCART.jpg" width="200" height='200'>
<img src="https://i.ibb.co/Vxy2nJX/osat-gobeklitepe.jpg" width="200" height='200'>
<img src="https://i.ibb.co/6m8p1MN/hktech-square.png" width="200" height='200'>
<img src="https://i.ibb.co/6cnSymf1/otagg-Logo.png" width="200" height='200'>
<img src="https://i.ibb.co/Qj1dscdD/Volta-TEAM-b.png" width="200" height='200'>
<img src="https://i.hizliresim.com/fpp4571.jpeg" width="200" height='200'>
<img src="https://i.hizliresim.com/len8zzr.png" width="200" height='200'>

## Lisans
Lisans metni: https://github.com/ituracingdriverless/TTVS/blob/master/cla.md

###### Proje Koordinatörü: [İhsan SOYDEMİR](https://github.com/Isydmr)
