"""SQLite 3.25+ ile CSV dosyalarını yükler ve üç sorguyu çalıştırır."""

import sqlite3
import json
from contextlib import closing
from dosyalar import ROOT, RAW, OUT, CLEAN, save, read, report


def main():
    results = {}
    with closing(sqlite3.connect(":memory:")) as db:
        db.execute("PRAGMA foreign_keys = ON")
        db.executescript("""
            CREATE TABLE urun(id INTEGER PRIMARY KEY, kategori TEXT NOT NULL);
            CREATE TABLE siparis(
                id INTEGER PRIMARY KEY, tarih TEXT NOT NULL,
                urun_id INTEGER NOT NULL REFERENCES urun(id),
                adet INTEGER NOT NULL CHECK(adet > 0),
                fiyat_kr INTEGER NOT NULL CHECK(fiyat_kr >= 0),
                bolge TEXT NOT NULL,
                durum TEXT NOT NULL CHECK(durum IN ('İptal', 'Tamamlandı'))
            );
        """)
        db.executemany(
            "INSERT INTO urun VALUES (:id, :kategori)", read(RAW / "urun.csv")
        )
        db.executemany(
            "INSERT INTO siparis VALUES (:id,:tarih,:urun_id,:adet,:fiyat_kr,:bolge,:durum)",
            read(RAW / "siparis.csv"),
        )
        db.commit()
        with closing(sqlite3.connect(CLEAN / "satis.db")) as target:
            db.backup(target)
        for path in sorted((ROOT / "sql").glob("*.sql")):
            cursor = db.execute(path.read_text(encoding="utf-8"))
            columns = [c[0] for c in cursor.description]
            rows = cursor.fetchall()
            save(OUT / (path.stem + ".csv"), columns, rows)
            results[path.stem[3:]] = [dict(zip(columns, row)) for row in rows]
    total = sum(r["toplam"] for r in results["bolge"])
    cancelled = sum(r["iptal"] for r in results["bolge"])
    revenue = sum(r["ciro_tl"] for r in results["kategori"])
    assert revenue == sum(r["ciro_tl"] for r in results["ay"])
    assert total - cancelled == sum(r["siparis"] for r in results["kategori"])
    (OUT / "sonuclar.json").write_text(
        json.dumps(results, ensure_ascii=False, indent=2), encoding="utf8"
    )
    report(
        dict(
            siparis=total,
            tamamlanan=total - cancelled,
            iptal=cancelled,
            iptal_yuzdesi=100 * cancelled / total if total else None,
            ciro_tl=revenue,
        )
    )


if __name__ == "__main__":
    main()
