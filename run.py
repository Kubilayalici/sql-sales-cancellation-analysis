"""python run.py mevcut CSV dosyalarını işler.
python run.py --demo örnek CSV dosyalarını yeniden yazar ve sonuçları doğrular.
"""

import argparse
import csv
import json
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
CLEAN = ROOT / "data" / "processed"
OUT = ROOT / "outputs"


def read(path):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


def run_script(name):
    subprocess.run([sys.executable, "-B", str(ROOT / "src" / name)], check=True)


def verify():
    stats = json.loads((OUT / "ozet.json").read_text(encoding="utf-8"))
    assert stats["siparis"] == 1200 and stats["tamamlanan"] == 1140
    assert stats["iptal"] == 60 and stats["iptal_yuzdesi"] == 5
    assert stats["ciro_tl"] == 16966600
    assert len(read(OUT / "02_ay.csv")) == 6
    print("Örnek verinin doğrulaması tamamlandı.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--demo", action="store_true", help="Ham örnek dosyalarını yeniden oluştur"
    )
    args = parser.parse_args()
    if args.demo:
        run_script("veri_uret.py")
    run_script("analiz.py")
    if args.demo:
        verify()
