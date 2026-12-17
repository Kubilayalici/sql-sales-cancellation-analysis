# Sales and Cancellation Analysis with SQL (SQLite)

Three SQL queries on an order and product database that answer the questions a sales manager asks every month: which categories bring the revenue, how did this month compare to the last, and where are orders being cancelled.

![Preview](images/preview.png)

## Data

`data/processed/satis.db` (SQLite), built from `data/raw/siparis.csv` and `data/raw/urun.csv`:

- `siparis`: 1,200 orders (January-June 2026, synthetic) with date, region, product, quantity, unit price and status
- `urun`: products and categories

Prices are stored in kuruş (integers) to avoid rounding errors; cancelled orders are excluded from revenue.

## Queries and results

**1. Revenue by category** (`sql/01_kategori.sql`, JOIN + GROUP BY)

| Category | Orders | Units | Revenue (TL) |
|---|---:|---:|---:|
| Bilgisayar | 306 | 638 | 11,803,000 |
| Monitör | 274 | 544 | 2,828,800 |
| Yazıcı | 272 | 533 | 1,972,100 |
| Aksesuar | 288 | 558 | 362,700 |

**2. Monthly revenue and change from the previous month** (`sql/02_ay.sql`, CTE + `LAG` window function)

| Month | Revenue (TL) | Change (TL) |
|---|---:|---:|
| 2026-01 | 2,917,650 | |
| 2026-02 | 3,173,100 | +255,450 |
| 2026-03 | 3,256,600 | +83,500 |
| 2026-04 | 2,298,450 | -958,150 |
| 2026-05 | 2,933,050 | +634,600 |
| 2026-06 | 2,387,750 | -545,300 |

**3. Cancellation rate by region** (`sql/03_bolge.sql`, conditional aggregation)

| Region | Orders | Cancelled | Rate |
|---|---:|---:|---:|
| İç Anadolu | 310 | 23 | 7.42% |
| Marmara | 323 | 16 | 4.95% |
| Ege | 300 | 13 | 4.33% |
| Akdeniz | 267 | 8 | 3.00% |

Overall 60 of 1,200 orders were cancelled (5%); İç Anadolu is well above the average and would be the first place to look at delivery and stock issues.

## Run

Python 3.10+, standard library only (`sqlite3`).

```bash
python run.py          # build the database, run the three queries, write outputs/*.csv
python run.py --demo   # regenerate the sample data and check the totals
```

The queries are plain SQL and can be run in any SQLite client (DB Browser for SQLite, DBeaver). With small changes (`substr` -> `FORMAT`/`DATE_TRUNC`) they work on SQL Server or PostgreSQL.
