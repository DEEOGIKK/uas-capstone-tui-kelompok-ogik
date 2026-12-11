-- Query 1: Menampilkan seluruh jurnal lengkap hasil JOIN 3 tabel
SELECT
    j.id_jurnal,
    mhs.nim,
    mhs.nama_mahasiswa,
    mk.kode_matkul,
    mk.nama_matkul,
    mk.nama_dosen,
    mk.sks,
    j.tanggal,
    j.kegiatan,
    j.durasi_menit,
    j.keterangan
FROM jurnal_kegiatan j
INNER JOIN mahasiswa mhs ON j.id_mahasiswa = mhs.id_mahasiswa
INNER JOIN mata_kuliah mk ON j.id_matkul = mk.id_matkul
ORDER BY j.tanggal DESC, j.id_jurnal DESC;

-- Query 2: Laporan total sesi dan total menit belajar per mata kuliah (JOIN + GROUP BY)
SELECT
    mk.kode_matkul,
    mk.nama_matkul,
    mk.nama_dosen,
    mk.sks,
    COUNT(j.id_jurnal) AS jumlah_sesi,
    COALESCE(SUM(j.durasi_menit), 0) AS total_menit,
    ROUND(COALESCE(SUM(j.durasi_menit), 0) / 60.0, 2) AS total_jam
FROM mata_kuliah mk
LEFT JOIN jurnal_kegiatan j ON mk.id_matkul = j.id_matkul
GROUP BY mk.id_matkul, mk.kode_matkul, mk.nama_matkul, mk.nama_dosen, mk.sks
ORDER BY total_menit DESC;

-- Query 3: Laporan rekap keaktifan belajar per mahasiswa (JOIN + GROUP BY)
SELECT
    mhs.nim,
    mhs.nama_mahasiswa,
    COUNT(j.id_jurnal) AS total_kegiatan,
    COALESCE(SUM(j.durasi_menit), 0) AS total_menit
FROM mahasiswa mhs
LEFT JOIN jurnal_kegiatan j ON mhs.id_mahasiswa = j.id_mahasiswa
GROUP BY mhs.id_mahasiswa, mhs.nim, mhs.nama_mahasiswa
ORDER BY total_menit DESC;

-- Query 4: Contoh pencarian multi-kriteria (NIM, Kode Matkul, Dosen, Matkul, Tanggal)
SELECT
    j.id_jurnal,
    mhs.nim,
    mhs.nama_mahasiswa,
    mk.kode_matkul,
    mk.nama_matkul,
    mk.nama_dosen,
    j.tanggal,
    j.kegiatan,
    j.durasi_menit
FROM jurnal_kegiatan j
INNER JOIN mahasiswa mhs ON j.id_mahasiswa = mhs.id_mahasiswa
INNER JOIN mata_kuliah mk ON j.id_matkul = mk.id_matkul
WHERE mhs.nim LIKE '%2798%'
  AND mk.kode_matkul LIKE '%BD%'
  AND j.tanggal LIKE '%2026-12%';