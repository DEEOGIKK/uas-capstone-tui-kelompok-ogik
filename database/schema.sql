PRAGMA foreign_keys = ON;

DROP TABLE IF EXISTS jurnal_kegiatan;
DROP TABLE IF EXISTS mata_kuliah;
DROP TABLE IF EXISTS mahasiswa;

-- Tabel 1: Master Mahasiswa (Lookup via NIM + CRUD)
CREATE TABLE mahasiswa (
    id_mahasiswa INTEGER PRIMARY KEY AUTOINCREMENT,
    nim TEXT NOT NULL UNIQUE,
    nama_mahasiswa TEXT NOT NULL,
    prodi TEXT NOT NULL
);

-- Tabel 2: Master Mata Kuliah (Lookup via Kode Matkul + CRUD)
CREATE TABLE mata_kuliah (
    id_matkul INTEGER PRIMARY KEY AUTOINCREMENT,
    kode_matkul TEXT NOT NULL UNIQUE,
    nama_matkul TEXT NOT NULL,
    nama_dosen TEXT NOT NULL,
    sks INTEGER NOT NULL CHECK (sks > 0)
);

-- Tabel 3: Transaksi Jurnal Kegiatan (CRUD Utama)
CREATE TABLE jurnal_kegiatan (
    id_jurnal INTEGER PRIMARY KEY AUTOINCREMENT,
    id_mahasiswa INTEGER NOT NULL,
    id_matkul INTEGER NOT NULL,
    tanggal TEXT NOT NULL,
    kegiatan TEXT NOT NULL,
    durasi_menit INTEGER NOT NULL CHECK (durasi_menit > 0),
    keterangan TEXT NOT NULL,
    FOREIGN KEY (id_mahasiswa) REFERENCES mahasiswa(id_mahasiswa)
        ON UPDATE CASCADE
        ON DELETE RESTRICT,
    FOREIGN KEY (id_matkul) REFERENCES mata_kuliah(id_matkul)
        ON UPDATE CASCADE
        ON DELETE RESTRICT
);