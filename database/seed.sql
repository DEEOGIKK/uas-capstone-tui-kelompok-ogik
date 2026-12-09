PRAGMA foreign_keys = ON;

-- 10 Data Sampel Tabel mata_kuliah
INSERT INTO mata_kuliah (kode_matkul, nama_matkul, sks, dosen) VALUES
('SI101', 'Konsep Basis Data', 3, 'I Made Andi, S.Kom., M.T.'),
('SI102', 'Dasar-Dasar Pemrograman', 3, 'Ni Putu Sari, S.Kom., M.Cs.'),
('SI103', 'Pengantar Sistem Informasi', 2, 'I Wayan Buda, S.Kom., M.M.'),
('SI104', 'Logika Matematika', 3, 'Drs. I Ketutarta, M.Si.'),
('SI105', 'Algoritma dan Struktur Data', 3, 'I Gede Putra, S.T., M.Kom.'),
('SI106', 'Arsitektur dan Organisasi Komputer', 2, 'I Komang Jaya, S.Kom., M.T.'),
('SI107', 'Interaksi Manusia dan Komputer', 2, 'Ni Luh Ayu, S.Ds., M.Kom.'),
('SI108', 'Jaringan Komputer Dasar', 3, 'I Nyoman Surya, S.T., M.T.'),
('SI109', 'Statistika Dasar', 2, 'Ni Ketut Dewi, S.Si., M.Stat.'),
('SI110', 'Bahasa Inggris Teknik', 2, 'Made Ratna, S.Pd., M.Hum.');

-- 10 Data Sampel Tabel kategori_belajar
INSERT INTO kategori_belajar (nama_kategori, deskripsi) VALUES
('Teori Kelas', 'Penyampaian konsep dan materi dasar saat perkuliahan'),
('Praktikum Lab', 'Latihan teknis langsung menggunakan komputer atau software'),
('Tugas Kelompok', 'Pengerjaan proyek atau diskusi bersama tim'),
('Belajar Mandiri', 'Eksplorasi materi tambahan di luar jam kuliah'),
('Review Materi', 'Mengulang catatan kuliah agar lebih paham'),
('Latihan Coding', 'Menulis dan menguji program dari studi kasus'),
('Persiapan UTS', 'Latihan soal dan rangkuman menjelang ujian tengah semester'),
('Persiapan UAS', 'Penyusunan proyek akhir dan pendalaman materi UAS'),
('Diskusi Studi Kasus', 'Analisis pemecahan masalah nyata bersama dosen/teman'),
('Eksplorasi Dokumentasi', 'Membaca dokumentasi resmi bahasa pemrograman atau DBMS');

-- 12 Data Sampel Tabel jurnal_belajar
INSERT INTO jurnal_belajar (id_matkul, id_kategori, tanggal, materi, durasi_menit, keterangan) VALUES
(1, 1, '2026-10-05', 'Entity Relationship Diagram (ERD)', 90, 'Belajar menentukan entitas, atribut, dan kardinalitas relasi antar tabel'),
(2, 2, '2026-10-07', 'Tipe Data dan Percabangan Python', 120, 'Praktik menggunakan if, elif, else untuk validasi input angka dan teks'),
(3, 1, '2026-10-12', 'Komponen Sistem Informasi', 60, 'Memahami peran hardware, software, data, prosedur, dan brainware'),
(4, 5, '2026-10-15', 'Tabel Kebenaran dan Proposisi', 75, 'Review materi negasi, konjungsi, disjungsi, dan implikasi'),
(1, 2, '2026-11-02', 'Perintah DDL dan Constraint SQL', 100, 'Membuat tabel dengan PRIMARY KEY, FOREIGN KEY, UNIQUE, dan NOT NULL'),
(2, 6, '2026-11-05', 'Perulangan dan Struktur Data List', 110, 'Membuat menu berulang dengan while True dan menyimpan data ke dalam list'),
(5, 4, '2026-11-10', 'Pengenalan Stack dan Queue', 80, 'Simulasi prinsip LIFO dan FIFO menggunakan list Python'),
(7, 9, '2026-11-18', 'Prinsip Usability Antarmuka Teks', 60, 'Merancang tata letak menu TUI agar mudah dibaca pengguna'),
(1, 2, '2026-12-01', 'Query JOIN dan Fungsi Agregasi', 120, 'Menggabungkan 3 tabel dengan INNER JOIN serta menghitung SUM dan COUNT pakai GROUP BY'),
(2, 3, '2026-12-04', 'Koneksi Python dengan SQLite', 95, 'Menerapkan parameterized query dengan tanda tanya (?) untuk mencegah SQL Injection'),
(1, 3, '2026-12-08', 'Kolaborasi Git dan GitHub', 90, 'Membuat branch terpisah per anggota, commit perubahan, dan menggabungkan lewat Pull Request'),
(2, 8, '2026-12-08', 'Integrasi Aplikasi Capstone TUI', 120, 'Menghubungkan modul CRUD database dengan tampilan menu terminal utama');