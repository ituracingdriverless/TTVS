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

1. Bize yazın: [ituracingdriverless@gmail.com](mailto:ituracingdriverless@gmail.com). Drive'da size bir yükleme klasörü açalım.
1. Görüntülerinizi bu klasöre yükleyin.
1. Bu depoyu (repository) forklayın ve takımınızın adıyla bir klasör açın:
    ```
    TakımAdı/
      README.md
      labels/
        goruntu1.txt
        goruntu2.txt
    ```
1. Etiketleri YOLO biçiminde `labels` klasörüne koyun. Her satır bir kutu: `sınıf x_merkez y_merkez genişlik yükseklik`. Koordinatlar 0 ile 1 arasında olmalı.
1. Etiket ve görüntü aynı adı taşımalı: `goruntu1.jpg` için `goruntu1.txt`.
1. Sınıf numaralarını [siniflar.yaml](siniflar.yaml) dosyasından alın. Levhanız listede yoksa listenin sonuna ekleyin.
1. `README.md` içine takımınızı ve görüntüleri nerede çektiğinizi kısaca yazın.
1. Pull request açın. Etiketler otomatik kontrol edilir, hata çıkarsa düzeltip aynı branch'e göndermeniz yeterli.

Görüntüleri ve zip dosyalarını depoya koymayın, onlar Drive'da duruyor.

Göndermeden önce kendiniz de kontrol edebilirsiniz: `python araclar/etiket_kontrol.py`

Daha önce PR yapmamış iseniz lütfen [tıklayın](https://youtu.be/N_qEmSRsFlI).
<h4>Eklediğiniz görüntüler ve etiketler gözden geçirildikten sonra <b>veri setinin tamamına</b> erişiminiz sağlanacaktır.</h4>

--------------------------------

## Katılımcılar

Bütün takımlar [siniflar.yaml](siniflar.yaml) dosyasındaki ortak sınıf numaralarını kullanıyor. Eski numaralar ve eski klasör düzeni [v1](https://github.com/ituracingdriverless/TTVS/tree/v1) etiketinde.

Görüntüleri Drive'dan indirdikten sonra eğitime hazır tek klasör için: `python araclar/birlestir.py <görüntüler> <çıktı>`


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
| [BOUN BURST](BURST) | 510 | 511 |
| [Basarsoft](Basarsoft) | 1097 | 1315 |
| [BeeM](BeeM) | 996 | 1289 |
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
| [HUMA](HUMA) | 737 | 920 |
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
| [TrafficEye](TrafficEye) | 506 | 1210 |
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
| [İYTE BoldPilot](%C4%B0YTE_BoldPilot) | 500 | 500 |
| **Toplam** | **60575** | **85451** |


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
