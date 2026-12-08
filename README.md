# Nama Aplikasi TUI Kelompok

## 1. Deskripsi Aplikasi dan Studi Kasus
Jelaskan latar belakang masalah, tujuan aplikasi, dan alur kerja sistem secara ringkas.

## 2. Struktur Basis Data
Menggunakan DBMS: **SQLite / MySQL** *(pilih salah satu)*

### Daftar Tabel & Relasi
- **`tabel_1`**: `id_tabel1` (PK), `kolom_unik` (UNIQUE, NOT NULL), ...
- **`tabel_2`**: `id_tabel2` (PK), `id_tabel1` (FK -> `tabel_1.id_tabel1`), ...
- **`tabel_3`**: `id_tabel3` (PK), `id_tabel2` (FK -> `tabel_2.id_tabel2`), ...

## 3. Daftar Fitur & Tangkapan Layar
1. **CRUD Tabel Utama 1**
   ![Screenshot Fitur 1](assets/screenshots/fitur1.png)
2. **CRUD Tabel Utama 2**
   ![Screenshot Fitur 2](assets/screenshots/fitur2.png)
3. **Laporan Informasi (JOIN & Agregasi)**
   ![Screenshot Laporan](assets/screenshots/laporan.png)

## 4. Pembagian Tugas Anggota
| Nama Anggota               | NIM | Branch GitHub | Bagian yang Dikerjakan |
| :------------------------- | :--------- | :------------------ | :------------------------------------------------------- |
| I GEDE YOGI ADITYA PRATAMA | 2601010053 | `fitur/database`    | Perancangan ERD, `schema.sql`, `seed.sql`, `queries.sql` |
| I PUTU WIRAGUNA CAHYANDIKA | 2601010037 | `fitur/crud-utama`  | Koneksi DB, CRUD Tabel 1 & 2, validasi input             |
| I GEDE JUNIANTARA          | 2601010025 | `fitur/laporan-tui` | Menu TUI, fitur laporan JOIN/agregasi, `README.md`       |

## 5. Cara Instalasi dan Menjalankan Aplikasi
1. Clone repository ini:
   ```bash
   [git clone [https://github.com/username/uas-capstone-tui.git](https://github.com/username/uas-capstone-tui.git)
   cd uas-capstone-tui](https://github.com/DEEOGIKK/uas-capstone-tui-kelompok-ogik)
