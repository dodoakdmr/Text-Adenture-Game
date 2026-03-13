# Aurora Protokolü (Terminal Oyun)

Bu proje, **Aurora Protokolü** hikayesini terminalde oynanabilir bir macera olarak sunar. Oyun boyunca kilit açma, hack bulmacası ve lazer koridoru gibi mini oyunlar yer alır. Tüm akış tek dosyada (`game.py`) toplanmıştır.

## Gereksinimler
- Python 3.8+
- Unix/macOS/Linux veya Windows Terminal

Not: Lazer oyunu, **terminalde anlık tuş okuma** yaptığı için standart terminal gerektirir.

## Çalıştırma
```bash
python3 game.py
```

## Oyun Akışı
- Dünya ve CELL sistemi hakkında giriş
- Müdür ofisine sızma (maymuncuk kilit oyunu)
- Bilgisayara erişim (sudoku/hack bulmacası)
- Sunucu odası (lazer koridoru)
- Aurora bölgesi ve final

## Kontroller
### Maymuncuk Kilit Oyunu
- `A / D`: Pin seçimi
- `W / S`: Pin yukarı/aşağı
- `E`: Kilidi dene

### Hack (Sudoku) Oyunu
- `X kaç olmalı?` sorusuna doğru değeri yaz

### Lazer Oyunu
- `SPACE`: Koridor değiştir

## Durum Göstergesi
Ekranın en üstünde:
- `ENVANTER`
- `CAN` (kırmızı kalpler)
- `ENERJİ` (sarı şimşekler)

Mini oyunlar sonrasında can ve enerji azalır. Can veya enerji sıfıra düşerse ölüm ekranı gösterilir.

## Dosyalar
- `game.py`: Tüm oyun kodu
- `story.md`, `story2.md`: Hikaye metinleri
- `dead.py`, `hack.py`, `lasergame.py`, `lock.py`: Kaynak/özgün mini oyun dosyaları (referans)
