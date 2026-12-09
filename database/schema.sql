PRAGMA foreign_keys = ON;

DROP TABLE IF EXISTS jurnal_belajar;
DROP TABLE IF EXISTS kategori_belajar;
DROP TABLE IF EXISTS mata_kuliah;

-- Tabel 1: Master Mata Kuliah (CRUD Utama 1)
CREATE TABLE mata_kuliah (
    id_matkul INTEGER PRIMARY KEY AUTOINCREMENT,
    kode_matkul TEXT NOT NULL UNIQUE,
    nama_matkul TEXT NOT NULL,
    sks INTEGER NOT NULL CHECK (sks > 0),
    dosen TEXT NOT NULL
);

-- Tabel 2: Master Kategori Belajar
CREATE TABLE kategori_belajar (
    id_kategori INTEGER PRIMARY KEY AUTOINCREMENT,
    nama_kategori TEXT NOT NULL UNIQUE,
    deskripsi TEXT NOT NULL
);

-- Tabel 3: Transaksi Jurnal Belajar (CRUD Utama 2)
CREATE TABLE jurnal_belajar (
    id_jurnal INTEGER PRIMARY KEY AUTOINCREMENT,
    id_matkul INTEGER NOT NULL,
    id_kategori INTEGER NOT NULL,
    tanggal TEXT NOT NULL,
    materi TEXT NOT NULL,
    durasi_menit INTEGER NOT NULL CHECK (durasi_menit > 0),
    keterangan TEXT NOT NULL,
    FOREIGN KEY (id_matkul) REFERENCES mata_kuliah(id_matkul)
        ON UPDATE CASCADE
        ON DELETE RESTRICT,
    FOREIGN KEY (id_kategori) REFERENCES kategori_belajar(id_kategori)
        ON UPDATE CASCADE
        ON DELETE RESTRICT
);