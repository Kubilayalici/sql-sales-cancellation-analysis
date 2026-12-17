-- SQLite 3. Satışlar kuruş cinsinden saklanır. İptaller ciroya dahil edilmez.
-- 1. Kategori bazında satışlar
SELECT u.kategori, COUNT(*) AS siparis, SUM(s.adet) AS adet,
       SUM(s.adet * s.fiyat_kr) / 100.0 AS ciro_tl
FROM siparis AS s
JOIN urun AS u ON s.urun_id = u.id
WHERE s.durum = 'Tamamlandı'
GROUP BY u.kategori
ORDER BY ciro_tl DESC;
