PRAGMA foreign_keys = ON;

-- 10 Data Sampel Tabel mahasiswa
INSERT INTO mahasiswa (nim, nama_mahasiswa, prodi) VALUES
('279838', 'ogikaja', 'Sistem Informasi'),
('279801', 'unyilantara', 'Sistem Informasi'),
('279812', 'wiraguna', 'Sistem Informasi'),
('279845', 'siti rahma', 'Sistem Informasi'),
('279850', 'budi santoso', 'Sistem Informasi'),
('279861', 'rina putri', 'Sistem Informasi'),
('279872', 'dimas pratama', 'Sistem Informasi'),
('279883', 'nadia kusuma', 'Sistem Informasi'),
('279894', 'rizky maulana', 'Sistem Informasi'),
('279905', 'ayu lestari', 'Sistem Informasi');

-- 10 Data Sampel Tabel mata_kuliah
INSERT INTO mata_kuliah (kode_matkul, nama_matkul, nama_dosen, sks) VALUES
('DDP101', 'DDP', 'Pak Dik', 3),
('BD102', 'Basis Data', 'Pak Andi', 3),
('ALJ103', 'Aljabar Linear', 'Bu Sari', 3),
('KAL104', 'Kalkulus', 'Pak Hendra', 2),
('SI105', 'Pengantar Sistem Informasi', 'Pak Buda', 2),
('SO106', 'Sistem Operasi', 'Bu Rina', 3),
('JAR107', 'Jaringan Komputer', 'Pak Bagus', 3),
('RPL108', 'Rekayasa Perangkat Lunak', 'Bu Dewi', 3),
('WEB109', 'Pemrograman Web', 'Pak Eko', 2),
('IMK110', 'Interaksi Manusia Komputer', 'Bu Ayu', 2);

-- 11 Data Sampel Tabel jurnal_kegiatan
INSERT INTO jurnal_kegiatan (id_mahasiswa, id_matkul, tanggal, kegiatan, durasi_menit, keterangan) VALUES
(1, 1, '2026-12-11', 'mengerjakan kuis', 60, 'Kuis percabangan dan perulangan Python'),
(2, 2, '2026-12-10', 'merancang tabel dan relasi', 90, 'Menyusun struktur data dan skema awal'),
(3, 2, '2026-12-10', 'menulis query SQL', 85, 'Membuat CREATE TABLE dan INSERT data'),
(1, 2, '2026-12-09', 'latihan JOIN dan GROUP BY', 75, 'Menguji rekap data per mata kuliah'),
(4, 1, '2026-12-08', 'praktikum list dan dictionary', 95, 'Menyimpan banyak data mahasiswa'),
(5, 3, '2026-12-07', 'mengerjakan latihan matriks', 70, 'Latihan perkalian dan determinan matriks'),
(6, 4, '2026-12-06', 'membahas soal turunan', 60, 'Review aturan rantai dan turunan dasar'),
(7, 6, '2026-12-05', 'ringkasan materi proses dan thread', 80, 'Membandingkan proses dan thread di OS'),
(8, 7, '2026-12-04', 'simulasi IP address dan subnetting', 90, 'Menghitung host dan subnet mask'),
(9, 8, '2026-12-03', 'diskusi alur branch dan PR Git', 65, 'Pembagian tugas dan alur kerja tim'),
(10, 9, '2026-12-02', 'latihan struktur HTML dasar', 75, 'Membuat halaman profil sederhana');