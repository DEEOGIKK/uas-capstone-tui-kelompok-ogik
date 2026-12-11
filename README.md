# StudyLog TUI — Aplikasi Jurnal Kegiatan & Belajar Mahasiswa

Proyek Ujian Akhir Semester (Capstone Project) gabungan mata kuliah **Dasar-Dasar Pemrograman** dan **Konsep Basis Data**.

---

## 1. Deskripsi Aplikasi dan Studi Kasus

**StudyLog TUI** adalah aplikasi pencatatan jurnal kegiatan belajar mahasiswa berbasis terminal (*Text-based User Interface*) yang dibangun menggunakan bahasa pemrograman **Python** dan sistem manajemen basis data **SQLite (`sqlite3`)**.

### Latar Belakang & Studi Kasus
Mahasiswa sering kesulitan melacak riwayat materi yang telah dipelajari pada setiap mata kuliah, menghitung total durasi belajar per mata kuliah, maupun mencari kembali catatan tertentu berdasarkan dosen atau tanggal kegiatan. **StudyLog TUI** hadir untuk menyelesaikan masalah tersebut dengan menyediakan:
- **Normalisasi Data & Auto-Lookup:** Pengguna cukup memasukkan **NIM** dan **Kode Mata Kuliah** saat mencatat jurnal baru; sistem otomatis menarik nama mahasiswa, program studi, nama mata kuliah, nama dosen pengampu, dan jumlah SKS dari tabel master.
- **Pencarian Multi-Kriteria Fleksibel:** Pengguna dapat mencari riwayat jurnal dengan mengisi satu atau beberapa parameter saja (NIM, Kode Matkul, Nama Dosen, Nama Mata Kuliah, atau Tanggal) tanpa harus mengisi semuanya.
- **Laporan Rekapitulasi Otomatis:** Menyajikan ringkasan total sesi dan total durasi belajar per mata kuliah maupun per mahasiswa menggunakan query relasional (`JOIN`) dan fungsi agregasi (`COUNT`, `SUM`, `ROUND`, `GROUP BY`).

---

## 2. Struktur Basis Data

Aplikasi ini menggunakan **SQLite (`database/studylog.db`)** dengan mengaktifkan `PRAGMA foreign_keys = ON;` untuk menjaga integritas referensial antar-tabel.

### Daftar Tabel & Relasi

1. **`mahasiswa`** *(Tabel Master 1 — Referensi & CRUD)*
   - `id_mahasiswa` (`INTEGER PRIMARY KEY AUTOINCREMENT`) — Identitas unik internal mahasiswa
   - `nim` (`TEXT NOT NULL UNIQUE`) — Nomor Induk Mahasiswa sebagai kunci pencarian otomatis (*lookup*)
   - `nama_mahasiswa` (`TEXT NOT NULL`) — Nama lengkap mahasiswa
   - `prodi` (`TEXT NOT NULL`) — Program studi mahasiswa

2. **`mata_kuliah`** *(Tabel Master 2 — Referensi & CRUD)*
   - `id_matkul` (`INTEGER PRIMARY KEY AUTOINCREMENT`) — Identitas unik internal mata kuliah
   - `kode_matkul` (`TEXT NOT NULL UNIQUE`) — Kode mata kuliah (misal `BD102`, `DDP101`) sebagai kunci pencarian otomatis
   - `nama_matkul` (`TEXT NOT NULL`) — Nama mata kuliah
   - `nama_dosen` (`TEXT NOT NULL`) — Nama dosen pengampu
   - `sks` (`INTEGER NOT NULL CHECK (sks > 0)`) — Bobot satuan kredit semester

3. **`jurnal_kegiatan`** *(Tabel Transaksi — CRUD Utama)*
   - `id_jurnal` (`INTEGER PRIMARY KEY AUTOINCREMENT`) — Identitas unik catatan jurnal
   - `id_mahasiswa` (`INTEGER NOT NULL`, `FOREIGN KEY` $\rightarrow$ `mahasiswa.id_mahasiswa`) — Relasi ke tabel mahasiswa (`ON UPDATE CASCADE ON DELETE RESTRICT`)
   - `id_matkul` (`INTEGER NOT NULL`, `FOREIGN KEY` $\rightarrow$ `mata_kuliah.id_matkul`) — Relasi ke tabel mata kuliah (`ON UPDATE CASCADE ON DELETE RESTRICT`)
   - `tanggal` (`TEXT NOT NULL`) — Tanggal kegiatan belajar berformat `YYYY-MM-DD`
   - `kegiatan` (`TEXT NOT NULL`) — Topik atau aktivitas belajar yang dilakukan
   - `durasi_menit` (`INTEGER NOT NULL CHECK (durasi_menit > 0)`) — Lama waktu belajar dalam satuan menit
   - `keterangan` (`TEXT NOT NULL`) — Catatan tambahan atau progres pengerjaan

### Ringkasan Relasi Antar-Tabel
- `mahasiswa (1)` $\longrightarrow$ `(N) jurnal_kegiatan`: Satu mahasiswa dapat mencatat banyak riwayat jurnal kegiatan belajar.
- `mata_kuliah (1)` $\longrightarrow$ `(N) jurnal_kegiatan`: Satu mata kuliah dapat memiliki banyak catatan jurnal dari berbagai mahasiswa.

---

## 3. Daftar Fitur & Tangkapan Layar

Berikut adalah seluruh fitur yang telah diimplementasikan dan diuji coba pada aplikasi:

### 1. Lihat Daftar Jurnal Kegiatan (`JOIN` 3 Tabel)
Menampilkan seluruh riwayat jurnal secara terurut dari tanggal terbaru lengkap dengan detail mahasiswa, mata kuliah, dosen pengampu, SKS, durasi, dan keterangan.
![Daftar Jurnal Kegiatan](assets/screenshots/01_lihat_jurnal.png)

### 2. Pencarian Jurnal Fleksibel Multi-Kriteria
Memungkinkan pencarian data berdasarkan kombinasi bebas dari 5 parameter (`NIM`, `Kode Matkul`, `Nama Dosen`, `Nama Mata Kuliah`, atau `Tanggal`).
![Pencarian Jurnal Fleksibel](assets/screenshots/02_cari_jurnal.png)

### 3. Tambah Jurnal Baru dengan Auto-Lookup NIM & Kode Matkul
Menarik data mahasiswa dan data mata kuliah secara otomatis setelah pengguna memasukkan NIM dan Kode Matkul yang terdaftar.
![Tambah Jurnal Auto-Lookup](assets/screenshots/03_tambah_jurnal.png)

### 4. Ubah & Hapus Catatan Jurnal (`UPDATE` & `DELETE`)
Memperbarui detail catatan jurnal berdasarkan ID (mendukung pengosongan kolom untuk mempertahankan nilai lama) serta menghapus data dengan konfirmasi keamanan.
- **Ubah Catatan Jurnal:**
  ![Ubah Jurnal](assets/screenshots/04_ubah_jurnal.png)
- **Hapus Catatan Jurnal:**
  ![Hapus Jurnal](assets/screenshots/05_hapus_jurnal.png)

### 5. Kelola Data Master Mahasiswa & Mata Kuliah (CRUD Master)
Submenu khusus untuk menambah, melihat, mengubah, dan menghapus data pada tabel `mahasiswa` dan `mata_kuliah` yang dilindungi aturan `UNIQUE` dan `FOREIGN KEY`.
- **Submenu Master Mahasiswa:**
  ![Kelola Master Mahasiswa](assets/screenshots/06_menu_mahasiswa.png)
- **Submenu Master Mata Kuliah:**
  ![Kelola Master Mata Kuliah](assets/screenshots/07_menu_matkul.png)

### 6. Laporan & Rekapitulasi Waktu Belajar (`LEFT JOIN` + `GROUP BY`)
Menampilkan agregasi jumlah sesi, total menit, dan konversi total jam belajar per mata kuliah maupun rekap keaktifan belajar per mahasiswa.
![Laporan Rekap Waktu Belajar](assets/screenshots/08_laporan_rekap.png)

---

## 4. Pembagian Tugas Anggota

| Nama Anggota | NIM | Branch GitHub | Bagian yang Dikerjakan |
| :--- | :--- | :--- | :--- |
| **Unyil** (`I Gede Juniantara`) | `2601010025` | `dev-unyilantara` | Perancangan struktur data awal, penyusunan data sampel 10+ entri, dan kerangka antarmuka menu TUI (`src/main.py`) |
| **Wira** (`I Putu Wiraguna Cahyandika`) | `2601010037` | `dev-wiraguna` | Implementasi skrip database (`schema.sql`, `seed.sql`, `queries.sql`), koneksi SQLite, modul CRUD & *search* (`src/db.py`), serta penyusunan dokumentasi proyek (`README.md`) dan tangkapan layar |
| **Ogik** (`I Gede Yogi Aditya Pratama`) | `2601010053` | `dev-ogikkajaa` | Implementasi fitur *auto-lookup* NIM & Kode Matkul, integrasi sistem TUI dengan SQLite, validasi input, fitur laporan agregasi, pengelolaan *branch* & *Pull Request* GitHub, serta pembimbing penyusunan dokumentasi |

---

## 5. Cara Instalasi dan Menjalankan Aplikasi

### Prasyarat Sistem
- **Python 3.8+** sudah terpasang di sistem operasi (Windows, macOS, atau Linux).
- Tidak memerlukan instalasi library eksternal karena menggunakan pustaka bawaan Python (`sqlite3`, `os`, `datetime`).

### Langkah Instalasi & Menjalankan Program
1. **Clone repository GitHub kelompok:**
   ```bash
   git clone https://github.com/DEEOGIKK/uas-capstone-tui-kelompok-ogik.git
   cd uas-capstone-tui-kelompok-ogik
   ```
2. **Jalankan aplikasi utama:**
   - **Windows (PowerShell / CMD):**
     ```bash
     python src/main.py
     ```
   - **macOS / Linux (Terminal):**
     ```bash
     python3 src/main.py
     ```
3. **Inisialisasi Database Otomatis:**
   Saat pertama kali dijalankan, program akan otomatis mengecek keberadaan `database/studylog.db`. Jika belum tersedia, fungsi `init_db()` akan mengeksekusi `database/schema.sql` dan `database/seed.sql` secara otomatis sehingga database siap digunakan dengan data awal.

---

## 6. Struktur Direktori Proyek

```text
uas-capstone-tui/
├── assets/
│   └── screenshots/          # Dokumentasi tangkapan layar seluruh fitur TUI
├── database/
│   ├── schema.sql            # DDL CREATE TABLE 3 tabel berelasi + constraints
│   ├── seed.sql              # DML INSERT data sampel (>= 10 baris/tabel)
│   ├── queries.sql           # Kumpulan query JOIN, GROUP BY, dan pencarian
│   └── studylog.db           # File database SQLite aktif (auto-generated)
├── src/
│   ├── db.py                 # Koneksi SQLite, parameterized query CRUD, lookup & laporan
│   └── main.py               # Antarmuka utama TUI, navigasi menu & validasi input
├── .gitignore                # Daftar file/folder yang dikecualikan dari Git
└── README.md                 # Laporan proyek resmi UAS
```
