-- Query 1: Menampilkan seluruh jurnal belajar lengkap dengan nama mata kuliah & kategori (JOIN)
SELECT
    j.id_jurnal,
    j.tanggal,
    m.kode_matkul,
    m.nama_matkul,
    k.nama_kategori,
    j.materi,
    j.durasi_menit,
    j.keterangan
FROM jurnal_belajar j
INNER JOIN mata_kuliah m ON j.id_matkul = m.id_matkul
INNER JOIN kategori_belajar k ON j.id_kategori = k.id_kategori
ORDER BY j.tanggal DESC, j.id_jurnal DESC;

-- Query 2: Rekap total sesi dan total waktu belajar per mata kuliah (JOIN + Agregasi + GROUP BY)
SELECT
    m.kode_matkul,
    m.nama_matkul,
    COUNT(j.id_jurnal) AS jumlah_sesi,
    COALESCE(SUM(j.durasi_menit), 0) AS total_menit,
    ROUND(COALESCE(SUM(j.durasi_menit), 0) / 60.0, 2) AS total_jam
FROM mata_kuliah m
LEFT JOIN jurnal_belajar j ON m.id_matkul = j.id_matkul
GROUP BY m.id_matkul, m.kode_matkul, m.nama_matkul
ORDER BY total_menit DESC;

-- Query 3: Rekap aktivitas belajar berdasarkan kategori (JOIN + Agregasi + GROUP BY)
SELECT
    k.nama_kategori,
    COUNT(j.id_jurnal) AS total_aktivitas,
    SUM(j.durasi_menit) AS total_menit,
    ROUND(AVG(j.durasi_menit), 1) AS rata_rata_menit
FROM kategori_belajar k
INNER JOIN jurnal_belajar j ON k.id_kategori = j.id_kategori
GROUP BY k.id_kategori, k.nama_kategori
ORDER BY total_aktivitas DESC;

-- Query 4: Filter riwayat jurnal belajar berdasarkan bulan dan tahun tertentu (misal Desember 2026)
SELECT
    j.tanggal,
    m.nama_matkul,
    k.nama_kategori,
    j.materi,
    j.durasi_menit,
    j.keterangan
FROM jurnal_belajar j
INNER JOIN mata_kuliah m ON j.id_matkul = m.id_matkul
INNER JOIN kategori_belajar k ON j.id_kategori = k.id_kategori
WHERE strftime('%Y-%m', j.tanggal) = '2026-12'
ORDER BY j.tanggal ASC;