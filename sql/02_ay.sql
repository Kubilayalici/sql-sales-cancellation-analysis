-- 2. Aylık ciro ve önceki aya göre fark
WITH aylik AS (
 SELECT substr(tarih,1,7) AS ay, SUM(adet * fiyat_kr) AS kurus
 FROM siparis WHERE durum = 'Tamamlandı' GROUP BY substr(tarih,1,7)
)
SELECT ay, kurus / 100.0 AS ciro_tl,
 (kurus - LAG(kurus) OVER (ORDER BY ay)) / 100.0 AS fark_tl
FROM aylik ORDER BY ay;
