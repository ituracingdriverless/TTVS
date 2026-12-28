# GTU

Veri seti iki parça: `Dataset1` ve `Dataset2`. Aynı ad iki parçada farklı görüntüler için kullanılmış, o yüzden ayrı klasörlerde duruyorlar.

| Klasör | Görüntü | Etiket |
|---|---:|---:|
| `Dataset1/labels` | 5364 | 6656 |
| `Dataset2/labels` | 5555 | 7529 |

Etiketler YOLO biçiminde. Eskiden XML'di, kutular aynı kaldı.

## Sınıflar

| No | Sınıf | Dataset1 | Dataset2 |
|---:|---|---:|---:|
| 0 | Sola donulmez | 367 | 2243 |
| 1 | Saga donulmez | 339 | 717 |
| 2 | Giris olmayan yol | 588 | 1758 |
| 3 | Park yeri | 502 | 1770 |
| 4 | Park etmek yasaktir | 295 | 179 |
| 5 | Dur | 505 | 0 |
| 6 | Durak | 557 | 862 |
| 7 | Tasit trafigine kapali yol | 388 | 0 |
| 10 | Ileriden sola mecburi yon | 480 | 0 |
| 11 | Ileriden saga mecburi yon | 500 | 0 |
| 12 | Ileri ve saga mecburi yon | 510 | 0 |
| 13 | Ileri ve sola mecburi yon | 432 | 0 |
| 14 | Azami hiz sinirlamasi (20 km/saat) | 404 | 0 |
| 15 | Hiz sinirlamasi sonu (20 km/saat) | 337 | 0 |
| 16 | Azami hiz sinirlamasi (30 km/saat) | 452 | 0 |

8 ve 9 kırmızı ve yeşil ışık için ayrılmış ama bu etiketlerde kullanılmamış.
