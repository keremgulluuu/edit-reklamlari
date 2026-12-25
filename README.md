# Edit reklamları

Kerem'in edit hizmeti için iki yatay reklam filmi. İkisi de 2560×1440, 60 fps. Renkler ve arayüz [Havalan](https://github.com/keremgulluuu/Havalan) filminden, hareket mantığı [moyşın](https://github.com/keremgulluuu/moysin) prensiplerinden geliyor.

## Filmler

### 1. Edit hizmeti (95 sn)
En iyi edit, en uygun fiyata: dikey video, motion design, karikatür ve animasyon, yapay zekâ ile video.

[1080p izle/indir](https://github.com/keremgulluuu/edit-reklamlari/releases/download/v1.0/edit-hizmeti-seslendirmeli-1080p.mp4) · [1440p](https://github.com/keremgulluuu/edit-reklamlari/releases/download/v1.0/edit-hizmeti-seslendirmeli-1440p.mp4) · [seslendirmesiz 1080p](https://github.com/keremgulluuu/edit-reklamlari/releases/download/v1.0/edit-hizmeti-1080p.mp4)

![Edit hizmeti filminden 16 kare](gorsel/edit-hizmeti.jpg)

### 2. Kendi edit sistemini kur (67 sn)
Her video için editör beklemek yerine, tarzını bir kere öğrettiğin sistem.

[1080p izle/indir](https://github.com/keremgulluuu/edit-reklamlari/releases/download/v1.0/kendi-edit-sistemini-kur-seslendirmeli-1080p.mp4) · [1440p](https://github.com/keremgulluuu/edit-reklamlari/releases/download/v1.0/kendi-edit-sistemini-kur-seslendirmeli-1440p.mp4) · [seslendirmesiz 1080p](https://github.com/keremgulluuu/edit-reklamlari/releases/download/v1.0/kendi-edit-sistemini-kur-1080p.mp4)

![Kendi edit sistemini kur filminden 16 kare](gorsel/kendi-edit-sistemini-kur.jpg)

## Klasörler

| Klasör | İçinde |
|---|---|
| `belge/` | [Sahne sahne senaryo, renkler ve hareket dili](belge/TASLAK.md), [kullanılan kaynaklar](belge/KAYNAKLAR.md) |
| `kod/film/` | Filmlerin kendisi: `motor.js` hareket motoru, `ortak.js` ortak parçalar, `f1/` ve `f2/` sahneler, `veri.js` rakamlar |
| `kod/` | Kare çekimi (`render.py`, `tam_render.py`), denetim, müzik, ses efektleri, kodlama |
| `seslendirme/` | Metinler, cümlelerin zamanları ve ham ses |

## Nasıl çalışıyor
Her kare, zamanı verilince hesaplanan bir HTML sahnesidir. `render.py` tarayıcıda kareleri tek tek çeker, harekete göre çok örnekli bulanıklık ekler; `encode_film.py` ses ile birleştirir.

Kod okumak ve örnek almak içindir, bu hâliyle filmi baştan üretmez: `varlik/` klasörü (müşteri çekimleri, hazır videolar, müzik, ses efektleri, logolar) repoda yok.
