-- 3. Bölge bazında iptal oranı
SELECT bolge, COUNT(*) AS toplam,
 SUM(CASE WHEN durum = 'İptal' THEN 1 ELSE 0 END) AS iptal,
 ROUND(100.0 * AVG(CASE WHEN durum = 'İptal' THEN 1 ELSE 0 END),2) AS iptal_yuzdesi
FROM siparis GROUP BY bolge ORDER BY iptal_yuzdesi DESC;
