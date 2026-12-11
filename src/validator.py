from datetime import datetime


def validasi_teks(teks, nama_field, min_panjang=2):
    """Memastikan input teks tidak kosong dan memenuhi panjang minimal."""
    bersih = teks.strip()
    if not bersih:
        return False, f"{nama_field} tidak boleh kosong."
    if len(bersih) < min_panjang:
        return False, f"{nama_field} minimal {min_panjang} karakter."
    return True, bersih


def validasi_angka_positif(nilai_str, nama_field):
    """Memastikan input berupa bilangan bulat lebih dari 0."""
    try:
        angka = int(nilai_str.strip())
        if angka <= 0:
            return False, f"{nama_field} harus lebih besar dari 0."
        return True, angka
    except ValueError:
        return False, f"{nama_field} harus berupa angka bulat."


def validasi_tanggal(tanggal_str):
    """Memastikan format tanggal sesuai YYYY-MM-DD (misal 2026-12-11)."""
    teks = tanggal_str.strip()
    try:
        datetime.strptime(teks, "%Y-%m-%d")
        return True, teks
    except ValueError:
        return False, "Format tanggal salah. Gunakan format YYYY-MM-DD (contoh: 2026-12-11)."


def validasi_periode(periode_str):
    """Memastikan format filter laporan sesuai YYYY-MM (misal 2026-12)."""
    teks = periode_str.strip()
    try:
        datetime.strptime(teks, "%Y-%m")
        return True, teks
    except ValueError:
        return False, "Format periode salah. Gunakan format YYYY-MM (contoh: 2026-12)."