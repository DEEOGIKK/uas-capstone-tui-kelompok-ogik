import os
import sqlite3

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB_PATH = os.path.join(BASE_DIR, "database", "studylog.db")
SCHEMA_PATH = os.path.join(BASE_DIR, "database", "schema.sql")
SEED_PATH = os.path.join(BASE_DIR, "database", "seed.sql")


def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON;")
    return conn


def init_db():
    """Membuat atau memperbarui struktur database otomatis dari schema.sql dan seed.sql."""
    perlu_init = not os.path.exists(DB_PATH)
    if not perlu_init:
        conn = get_connection()
        try:
            cek = conn.execute(
                "SELECT name FROM sqlite_master WHERE type='table' AND name='mahasiswa'"
            ).fetchone()
            if not cek:
                perlu_init = True
        finally:
            conn.close()

    if perlu_init:
        conn = get_connection()
        try:
            with open(SCHEMA_PATH, "r", encoding="utf-8") as f:
                conn.executescript(f.read())
            with open(SEED_PATH, "r", encoding="utf-8") as f:
                conn.executescript(f.read())
            conn.commit()
        finally:
            conn.close()


# ============================================================
# LOOKUP OTOMATIS BERDASARKAN NIM & KODE MATKUL
# ============================================================
def get_mahasiswa_by_nim(nim):
    conn = get_connection()
    try:
        row = conn.execute(
            "SELECT id_mahasiswa, nim, nama_mahasiswa, prodi FROM mahasiswa WHERE nim = ?",
            (nim.strip(),),
        ).fetchone()
        return dict(row) if row else None
    finally:
        conn.close()


def get_matkul_by_kode(kode_matkul):
    conn = get_connection()
    try:
        row = conn.execute(
            "SELECT id_matkul, kode_matkul, nama_matkul, nama_dosen, sks FROM mata_kuliah WHERE kode_matkul = ?",
            (kode_matkul.strip().upper(),),
        ).fetchone()
        return dict(row) if row else None
    finally:
        conn.close()


# ============================================================
# CRUD TABEL 1: MAHASISWA
# ============================================================
def get_all_mahasiswa():
    conn = get_connection()
    try:
        rows = conn.execute(
            "SELECT id_mahasiswa, nim, nama_mahasiswa, prodi FROM mahasiswa ORDER BY nim ASC"
        ).fetchall()
        return [dict(r) for r in rows]
    finally:
        conn.close()


def tambah_mahasiswa(nim, nama_mahasiswa, prodi="Sistem Informasi"):
    conn = get_connection()
    try:
        conn.execute(
            "INSERT INTO mahasiswa (nim, nama_mahasiswa, prodi) VALUES (?, ?, ?)",
            (nim.strip(), nama_mahasiswa.strip(), prodi.strip()),
        )
        conn.commit()
        return True, f"Mahasiswa '{nama_mahasiswa}' (NIM {nim}) berhasil ditambahkan."
    except sqlite3.IntegrityError:
        return False, f"Gagal: NIM '{nim}' sudah terdaftar."
    finally:
        conn.close()


def ubah_mahasiswa(nim_lama, nama_baru, prodi_baru):
    conn = get_connection()
    try:
        cursor = conn.execute(
            "UPDATE mahasiswa SET nama_mahasiswa = ?, prodi = ? WHERE nim = ?",
            (nama_baru.strip(), prodi_baru.strip(), nim_lama.strip()),
        )
        conn.commit()
        if cursor.rowcount == 0:
            return False, "NIM mahasiswa tidak ditemukan."
        return True, "Data mahasiswa berhasil diperbarui."
    finally:
        conn.close()


def hapus_mahasiswa(nim):
    conn = get_connection()
    try:
        cursor = conn.execute("DELETE FROM mahasiswa WHERE nim = ?", (nim.strip(),))
        conn.commit()
        if cursor.rowcount == 0:
            return False, "NIM mahasiswa tidak ditemukan."
        return True, "Data mahasiswa berhasil dihapus."
    except sqlite3.IntegrityError:
        return False, "Gagal: Mahasiswa masih memiliki catatan jurnal (Foreign Key)."
    finally:
        conn.close()


# ============================================================
# CRUD TABEL 2: MATA KULIAH
# ============================================================
def get_all_matkul():
    conn = get_connection()
    try:
        rows = conn.execute(
            "SELECT id_matkul, kode_matkul, nama_matkul, nama_dosen, sks FROM mata_kuliah ORDER BY kode_matkul ASC"
        ).fetchall()
        return [dict(r) for r in rows]
    finally:
        conn.close()


def tambah_matkul(kode_matkul, nama_matkul, nama_dosen, sks):
    conn = get_connection()
    try:
        conn.execute(
            "INSERT INTO mata_kuliah (kode_matkul, nama_matkul, nama_dosen, sks) VALUES (?, ?, ?, ?)",
            (kode_matkul.strip().upper(), nama_matkul.strip(), nama_dosen.strip(), int(sks)),
        )
        conn.commit()
        return True, f"Mata kuliah '{nama_matkul}' ({kode_matkul.upper()}) berhasil ditambahkan."
    except sqlite3.IntegrityError:
        return False, f"Gagal: Kode matkul '{kode_matkul.upper()}' sudah terdaftar."
    finally:
        conn.close()


def ubah_matkul(kode_lama, nama_baru, dosen_baru, sks_baru):
    conn = get_connection()
    try:
        cursor = conn.execute(
            "UPDATE mata_kuliah SET nama_matkul = ?, nama_dosen = ?, sks = ? WHERE kode_matkul = ?",
            (nama_baru.strip(), dosen_baru.strip(), int(sks_baru), kode_lama.strip().upper()),
        )
        conn.commit()
        if cursor.rowcount == 0:
            return False, "Kode mata kuliah tidak ditemukan."
        return True, "Data mata kuliah berhasil diperbarui."
    finally:
        conn.close()


def hapus_matkul(kode_matkul):
    conn = get_connection()
    try:
        cursor = conn.execute(
            "DELETE FROM mata_kuliah WHERE kode_matkul = ?", (kode_matkul.strip().upper(),)
        )
        conn.commit()
        if cursor.rowcount == 0:
            return False, "Kode mata kuliah tidak ditemukan."
        return True, "Data mata kuliah berhasil dihapus."
    except sqlite3.IntegrityError:
        return False, "Gagal: Mata kuliah masih dipakai di jurnal kegiatan (Foreign Key)."
    finally:
        conn.close()


# ============================================================
# CRUD & SEARCH FLEKSIBEL TABEL 3: JURNAL KEGIATAN
# ============================================================
def get_all_jurnal():
    return cari_jurnal()


def cari_jurnal(nim="", kode_matkul="", nama_dosen="", nama_matkul="", tanggal=""):
    """Mencari jurnal berdasarkan kombinasi bebas (opsional) dari 5 parameter."""
    query = """
        SELECT
            j.id_jurnal,
            j.id_mahasiswa,
            j.id_matkul,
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
        WHERE 1=1
    """
    params = []

    if nim.strip():
        query += " AND mhs.nim LIKE ?"
        params.append(f"%{nim.strip()}%")
    if kode_matkul.strip():
        query += " AND mk.kode_matkul LIKE ?"
        params.append(f"%{kode_matkul.strip().upper()}%")
    if nama_dosen.strip():
        query += " AND mk.nama_dosen LIKE ?"
        params.append(f"%{nama_dosen.strip()}%")
    if nama_matkul.strip():
        query += " AND mk.nama_matkul LIKE ?"
        params.append(f"%{nama_matkul.strip()}%")
    if tanggal.strip():
        query += " AND j.tanggal LIKE ?"
        params.append(f"%{tanggal.strip()}%")

    query += " ORDER BY j.tanggal DESC, j.id_jurnal DESC"

    conn = get_connection()
    try:
        rows = conn.execute(query, tuple(params)).fetchall()
        return [dict(r) for r in rows]
    finally:
        conn.close()


def tambah_jurnal(id_mahasiswa, id_matkul, tanggal, kegiatan, durasi_menit, keterangan):
    conn = get_connection()
    try:
        conn.execute(
            """
            INSERT INTO jurnal_kegiatan (id_mahasiswa, id_matkul, tanggal, kegiatan, durasi_menit, keterangan)
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            (id_mahasiswa, id_matkul, tanggal.strip(), kegiatan.strip(), int(durasi_menit), keterangan.strip()),
        )
        conn.commit()
        return True, "Catatan jurnal kegiatan berhasil disimpan!"
    except sqlite3.IntegrityError:
        return False, "Gagal: Referensi mahasiswa atau mata kuliah tidak valid."
    finally:
        conn.close()


def ubah_jurnal(id_jurnal, id_mahasiswa, id_matkul, tanggal, kegiatan, durasi_menit, keterangan):
    conn = get_connection()
    try:
        cursor = conn.execute(
            """
            UPDATE jurnal_kegiatan
            SET id_mahasiswa = ?, id_matkul = ?, tanggal = ?, kegiatan = ?, durasi_menit = ?, keterangan = ?
            WHERE id_jurnal = ?
            """,
            (id_mahasiswa, id_matkul, tanggal.strip(), kegiatan.strip(), int(durasi_menit), keterangan.strip(), int(id_jurnal)),
        )
        conn.commit()
        if cursor.rowcount == 0:
            return False, "ID jurnal tidak ditemukan."
        return True, "Data jurnal berhasil diubah!"
    finally:
        conn.close()


def hapus_jurnal(id_jurnal):
    conn = get_connection()
    try:
        cursor = conn.execute("DELETE FROM jurnal_kegiatan WHERE id_jurnal = ?", (int(id_jurnal),))
        conn.commit()
        if cursor.rowcount == 0:
            return False, "ID jurnal tidak ditemukan."
        return True, "Data jurnal berhasil dihapus!"
    finally:
        conn.close()


# ============================================================
# LAPORAN AGREGASI (JOIN + GROUP BY)
# ============================================================
def get_laporan_per_matkul():
    conn = get_connection()
    try:
        rows = conn.execute(
            """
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
            ORDER BY total_menit DESC
            """
        ).fetchall()
        return [dict(r) for r in rows]
    finally:
        conn.close()


def get_laporan_per_mahasiswa():
    conn = get_connection()
    try:
        rows = conn.execute(
            """
            SELECT
                mhs.nim,
                mhs.nama_mahasiswa,
                COUNT(j.id_jurnal) AS total_kegiatan,
                COALESCE(SUM(j.durasi_menit), 0) AS total_menit
            FROM mahasiswa mhs
            LEFT JOIN jurnal_kegiatan j ON mhs.id_mahasiswa = j.id_mahasiswa
            GROUP BY mhs.id_mahasiswa, mhs.nim, mhs.nama_mahasiswa
            ORDER BY total_menit DESC
            """
        ).fetchall()
        return [dict(r) for r in rows]
    finally:
        conn.close()