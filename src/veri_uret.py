"""İlk örnekteki tohum ve rastgele sayı üretim sırası korunur."""

import random
from dosyalar import RAW, save

SEED = 44
CATEGORIES = ["Bilgisayar", "Monitör", "Aksesuar", "Yazıcı"]
PRICES = [18500, 5200, 650, 3700]
REGIONS = ["Marmara", "Ege", "Akdeniz", "İç Anadolu"]
FIELDS = ["id", "tarih", "urun_id", "adet", "fiyat_kr", "bolge", "durum"]


def generate():
    rng = random.Random(SEED)
    rows = []
    for i in range(1200):
        k = rng.randrange(4)
        day = f"2026-{rng.randint(1, 6):02d}-{rng.randint(1, 28):02d}"
        rows.append(
            [
                i + 1,
                day,
                k + 1,
                rng.randint(1, 3),
                PRICES[k] * 100,
                rng.choice(REGIONS),
                "İptal" if i % 20 == 0 else "Tamamlandı",
            ]
        )
    save(RAW / "urun.csv", ["id", "kategori"], enumerate(CATEGORIES, 1))
    save(RAW / "siparis.csv", FIELDS, rows)


if __name__ == "__main__":
    generate()
