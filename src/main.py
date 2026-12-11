import os
from datetime import datetime
import db


def clear_screen():
    os.system("cls" if os.name == "nt" else "clear")


def tampilkan_header(judul):
    print("=" * 95)
    print(f"{judul.center(95)}")
    print("=" * 95)


def jeda():
    input("\nTekan [Enter] untuk kembali...")


def cetak_daftar_jurnal(daftar):
    if not daftar:
        print("Tidak ada data jurnal yang sesuai.")
        return

    for item in daftar:
        print(f"ID          : {item['id_jurnal']}")
        print(f"Nama / NIM  : {item['nama_mahasiswa']} | NIM: {item['nim']}")
        print(
            f"Mata Kuliah : {item['nama_matkul']} ({item['kode_matkul']}) | "
            f"Dosen: {item['nama_dosen']} | SKS: {item['sks']}"
        )
        print(f"Tanggal     : {item['tanggal']} | Durasi: {item['durasi_menit']} menit")
        print(f"Kegiatan    : {item['kegiatan']}")
        print(f"Keterangan  : {item['keterangan']}")
        print("-" * 95)


def validasi_tanggal(tgl):
    try:
        datetime.strptime(tgl, "%Y-%m-%d")
        return True
    except ValueError:
        return False


# ============================================================
# MENU 1-5: CRUD & SEARCH JURNAL KEGIATAN
# ============================================================
def lihat_jurnal():
    tampilkan_header("DAFTAR JURNAL KEGIATAN MAHASISWA")
    daftar = db.get_all_jurnal()
    cetak_daftar_jurnal(daftar)


def cari_jurnal_fleksibel():
    tampilkan_header("PENCARIAN JURNAL (ISI YANG INGIN DICARI SAJA, KOSONGKAN SISANYA)")
    nim = input("Cari NIM                  : ").strip()
    kode_matkul = input("Cari Kode Matkul          : ").strip()
    nama_dosen = input("Cari Nama Dosen           : ").strip()
    nama_matkul = input("Cari Nama Mata Kuliah     : ").strip()
    tanggal = input("Cari Tanggal (YYYY-MM-DD) : ").strip()

    hasil = db.cari_jurnal(
        nim=nim,
        kode_matkul=kode_matkul,
        nama_dosen=nama_dosen,
        nama_matkul=nama_matkul,
        tanggal=tanggal,
    )
    print("\n" + "=" * 95)
    print(f"Ditemukan {len(hasil)} data jurnal:".center(95))
    print("=" * 95)
    cetak_daftar_jurnal(hasil)


def tambah_jurnal():
    tampilkan_header("TAMBAH DATA JURNAL BARU (AUTO-LOOKUP NIM & KODE MATKUL)")

    # Tampilkan referensi singkat agar user mudah melihat NIM & Kode Matkul terdaftar
    daftar_mhs = db.get_all_mahasiswa()
    daftar_mk = db.get_all_matkul()
    print("NIM Terdaftar   :", ", ".join([f"{m['nim']} ({m['nama_mahasiswa']})" for m in daftar_mhs[:5]]), "...")
    print("Kode Matkul     :", ", ".join([f"{k['kode_matkul']} ({k['nama_matkul']})" for k in daftar_mk[:5]]), "...")
    print("-" * 95)

    # 1. Input NIM -> otomatis ambil Nama Mahasiswa
    nim = input("Masukkan NIM Mahasiswa : ").strip()
    mhs = db.get_mahasiswa_by_nim(nim)
    if not mhs:
        print(f"\n[!] NIM '{nim}' belum terdaftar. Tambahkan dulu di menu 'Kelola Data Mahasiswa'.")
        return
    print(f"  -> Mahasiswa : {mhs['nama_mahasiswa']} (Prodi: {mhs['prodi']})")

    # 2. Input Kode Matkul -> otomatis ambil Nama Matkul, Dosen, dan SKS
    kode_matkul = input("\nMasukkan Kode Matkul   : ").strip().upper()
    mk = db.get_matkul_by_kode(kode_matkul)
    if not mk:
        print(f"\n[!] Kode matkul '{kode_matkul}' belum terdaftar. Tambahkan dulu di menu 'Kelola Mata Kuliah'.")
        return
    print(f"  -> Matkul    : {mk['nama_matkul']} | Dosen: {mk['nama_dosen']} | SKS: {mk['sks']}")
    print("-" * 95)

    # 3. Input detail kegiatan jurnal
    hari_ini = datetime.now().strftime("%Y-%m-%d")
    tanggal = input(f"Tanggal (YYYY-MM-DD) [Enter = {hari_ini}] : ").strip() or hari_ini
    if not validasi_tanggal(tanggal):
        print("\n[!] Format tanggal salah. Wajib YYYY-MM-DD (contoh: 2026-12-11).")
        return

    kegiatan = input("Kegiatan Belajar       : ").strip()
    durasi_input = input("Durasi Menit (angka)   : ").strip()
    keterangan = input("Keterangan             : ").strip() or "-"

    if not kegiatan or not durasi_input.isdigit() or int(durasi_input) <= 0:
        print("\n[!] Kegiatan wajib diisi dan durasi harus angka lebih dari 0.")
        return

    sukses, pesan = db.tambah_jurnal(
        id_mahasiswa=mhs["id_mahasiswa"],
        id_matkul=mk["id_matkul"],
        tanggal=tanggal,
        kegiatan=kegiatan,
        durasi_menit=int(durasi_input),
        keterangan=keterangan,
    )
    print(f"\n[{'OK' if sukses else '!'}] {pesan}")


def ubah_jurnal():
    lihat_jurnal()
    id_input = input("\nMasukkan ID jurnal yang akan diubah: ").strip()
    if not id_input.isdigit():
        print("\n[!] ID harus berupa angka.")
        return

    target_id = int(id_input)
    semua = db.get_all_jurnal()
    target = next((item for item in semua if item["id_jurnal"] == target_id), None)
    if not target:
        print("\n[!] ID jurnal tidak ditemukan.")
        return

    print(f"\nMengubah ID #{target_id} (kosongkan jika tidak ingin diubah)")
    nim_baru = input(f"NIM [{target['nim']} - {target['nama_mahasiswa']}] : ").strip()
    id_mahasiswa = target["id_mahasiswa"]
    if nim_baru:
        mhs = db.get_mahasiswa_by_nim(nim_baru)
        if not mhs:
            print(f"[!] NIM '{nim_baru}' tidak ditemukan. Perubahan dibatalkan.")
            return
        id_mahasiswa = mhs["id_mahasiswa"]
        print(f"  -> Mahasiswa baru: {mhs['nama_mahasiswa']}")

    kode_baru = input(f"Kode Matkul [{target['kode_matkul']} - {target['nama_matkul']}] : ").strip().upper()
    id_matkul = target["id_matkul"]
    if kode_baru:
        mk = db.get_matkul_by_kode(kode_baru)
        if not mk:
            print(f"[!] Kode matkul '{kode_baru}' tidak ditemukan. Perubahan dibatalkan.")
            return
        id_matkul = mk["id_matkul"]
        print(f"  -> Matkul baru: {mk['nama_matkul']} | Dosen: {mk['nama_dosen']} | SKS: {mk['sks']}")

    tanggal_baru = input(f"Tanggal [{target['tanggal']}]       : ").strip() or target["tanggal"]
    if not validasi_tanggal(tanggal_baru):
        print("[!] Format tanggal tidak valid (wajib YYYY-MM-DD).")
        return

    kegiatan_baru = input(f"Kegiatan [{target['kegiatan']}]    : ").strip() or target["kegiatan"]
    durasi_input = input(f"Durasi [{target['durasi_menit']}]     : ").strip()
    durasi_baru = int(durasi_input) if durasi_input.isdigit() and int(durasi_input) > 0 else target["durasi_menit"]
    ket_baru = input(f"Keterangan [{target['keterangan']}]  : ").strip() or target["keterangan"]

    sukses, pesan = db.ubah_jurnal(
        id_jurnal=target_id,
        id_mahasiswa=id_mahasiswa,
        id_matkul=id_matkul,
        tanggal=tanggal_baru,
        kegiatan=kegiatan_baru,
        durasi_menit=durasi_baru,
        keterangan=ket_baru,
    )
    print(f"\n[{'OK' if sukses else '!'}] {pesan}")


def hapus_jurnal():
    lihat_jurnal()
    id_input = input("\nMasukkan ID jurnal yang akan dihapus: ").strip()
    if not id_input.isdigit():
        print("\n[!] ID harus berupa angka.")
        return

    target_id = int(id_input)
    konfirmasi = input(f"Yakin hapus jurnal ID #{target_id}? (y/n): ").strip().lower()
    if konfirmasi != "y":
        print("\n[i] Penghapusan dibatalkan.")
        return

    sukses, pesan = db.hapus_jurnal(target_id)
    print(f"\n[{'OK' if sukses else '!'}] {pesan}")


# ============================================================
# SUBMENU MASTER: CRUD MAHASISWA & MATA KULIAH
# ============================================================
def menu_mahasiswa():
    while True:
        clear_screen()
        tampilkan_header("KELOLA DATA MASTER MAHASISWA")
        print("1. Lihat Daftar Mahasiswa")
        print("2. Tambah Mahasiswa Baru")
        print("3. Ubah Data Mahasiswa")
        print("4. Hapus Mahasiswa")
        print("0. Kembali")
        pilih = input("\nPilih menu (0-4): ").strip()
        clear_screen()

        if pilih == "1":
            tampilkan_header("DAFTAR MAHASISWA TERDAFTAR")
            for m in db.get_all_mahasiswa():
                print(f"NIM: {m['nim']:<10} | Nama: {m['nama_mahasiswa']:<22} | Prodi: {m['prodi']}")
            jeda()
        elif pilih == "2":
            tampilkan_header("TAMBAH MAHASISWA BARU")
            nim = input("NIM            : ").strip()
            nama = input("Nama Mahasiswa : ").strip()
            prodi = input("Program Studi  : ").strip() or "Sistem Informasi"
            if not nim or not nama:
                print("\n[!] NIM dan Nama wajib diisi.")
            else:
                sukses, pesan = db.tambah_mahasiswa(nim, nama, prodi)
                print(f"\n[{'OK' if sukses else '!'}] {pesan}")
            jeda()
        elif pilih == "3":
            tampilkan_header("UBAH DATA MAHASISWA")
            nim = input("Masukkan NIM yang akan diubah : ").strip()
            mhs = db.get_mahasiswa_by_nim(nim)
            if not mhs:
                print("\n[!] NIM tidak ditemukan.")
            else:
                nama_baru = input(f"Nama [{mhs['nama_mahasiswa']}] : ").strip() or mhs["nama_mahasiswa"]
                prodi_baru = input(f"Prodi [{mhs['prodi']}]       : ").strip() or mhs["prodi"]
                sukses, pesan = db.ubah_mahasiswa(nim, nama_baru, prodi_baru)
                print(f"\n[{'OK' if sukses else '!'}] {pesan}")
            jeda()
        elif pilih == "4":
            tampilkan_header("HAPUS DATA MAHASISWA")
            nim = input("Masukkan NIM yang akan dihapus : ").strip()
            sukses, pesan = db.hapus_mahasiswa(nim)
            print(f"\n[{'OK' if sukses else '!'}] {pesan}")
            jeda()
        elif pilih == "0":
            break
        else:
            print("[!] Pilihan tidak tersedia.")
            jeda()


def menu_matkul():
    while True:
        clear_screen()
        tampilkan_header("KELOLA DATA MASTER MATA KULIAH")
        print("1. Lihat Daftar Mata Kuliah")
        print("2. Tambah Mata Kuliah Baru")
        print("3. Ubah Data Mata Kuliah")
        print("4. Hapus Mata Kuliah")
        print("0. Kembali")
        pilih = input("\nPilih menu (0-4): ").strip()
        clear_screen()

        if pilih == "1":
            tampilkan_header("DAFTAR MATA KULIAH TERDAFTAR")
            for k in db.get_all_matkul():
                print(
                    f"Kode: {k['kode_matkul']:<8} | Matkul: {k['nama_matkul']:<28} | "
                    f"Dosen: {k['nama_dosen']:<15} | SKS: {k['sks']}"
                )
            jeda()
        elif pilih == "2":
            tampilkan_header("TAMBAH MATA KULIAH BARU")
            kode = input("Kode Matkul (misal BD102) : ").strip().upper()
            nama = input("Nama Mata Kuliah          : ").strip()
            dosen = input("Nama Dosen                : ").strip()
            sks = input("Jumlah SKS (angka)        : ").strip()
            if not kode or not nama or not dosen or not sks.isdigit() or int(sks) <= 0:
                print("\n[!] Semua kolom wajib diisi dan SKS harus angka > 0.")
            else:
                sukses, pesan = db.tambah_matkul(kode, nama, dosen, int(sks))
                print(f"\n[{'OK' if sukses else '!'}] {pesan}")
            jeda()
        elif pilih == "3":
            tampilkan_header("UBAH DATA MATA KULIAH")
            kode = input("Masukkan Kode Matkul yang diubah : ").strip().upper()
            mk = db.get_matkul_by_kode(kode)
            if not mk:
                print("\n[!] Kode matkul tidak ditemukan.")
            else:
                nama_baru = input(f"Nama Matkul [{mk['nama_matkul']}] : ").strip() or mk["nama_matkul"]
                dosen_baru = input(f"Nama Dosen [{mk['nama_dosen']}]   : ").strip() or mk["nama_dosen"]
                sks_in = input(f"SKS [{mk['sks']}]                 : ").strip()
                sks_baru = int(sks_in) if sks_in.isdigit() and int(sks_in) > 0 else mk["sks"]
                sukses, pesan = db.ubah_matkul(kode, nama_baru, dosen_baru, sks_baru)
                print(f"\n[{'OK' if sukses else '!'}] {pesan}")
            jeda()
        elif pilih == "4":
            tampilkan_header("HAPUS DATA MATA KULIAH")
            kode = input("Masukkan Kode Matkul yang dihapus : ").strip().upper()
            sukses, pesan = db.hapus_matkul(kode)
            print(f"\n[{'OK' if sukses else '!'}] {pesan}")
            jeda()
        elif pilih == "0":
            break
        else:
            print("[!] Pilihan tidak tersedia.")
            jeda()


# ============================================================
# MENU LAPORAN (JOIN + GROUP BY)
# ============================================================
def menu_laporan():
    while True:
        clear_screen()
        tampilkan_header("LAPORAN & REKAPITULASI (JOIN + GROUP BY)")
        print("1. Rekap Total Waktu Belajar per Mata Kuliah")
        print("2. Rekap Keaktifan Belajar per Mahasiswa")
        print("0. Kembali")
        pilih = input("\nPilih laporan (0-2): ").strip()
        clear_screen()

        if pilih == "1":
            tampilkan_header("REKAP WAKTU BELAJAR PER MATA KULIAH")
            print(f"{'Kode':<8} | {'Mata Kuliah':<28} | {'Dosen':<14} | {'Sesi':<5} | {'Menit':<7} | {'Jam'}")
            print("-" * 95)
            for row in db.get_laporan_per_matkul():
                print(
                    f"{row['kode_matkul']:<8} | {row['nama_matkul']:<28} | {row['nama_dosen']:<14} | "
                    f"{row['jumlah_sesi']:<5} | {row['total_menit']:<7} | {row['total_jam']} jam"
                )
            jeda()
        elif pilih == "2":
            tampilkan_header("REKAP KEAKTIFAN BELAJAR PER MAHASISWA")
            print(f"{'NIM':<10} | {'Nama Mahasiswa':<25} | {'Total Kegiatan':<16} | {'Total Durasi'}")
            print("-" * 95)
            for row in db.get_laporan_per_mahasiswa():
                print(
                    f"{row['nim']:<10} | {row['nama_mahasiswa']:<25} | "
                    f"{row['total_kegiatan']:<16} | {row['total_menit']} menit"
                )
            jeda()
        elif pilih == "0":
            break
        else:
            print("[!] Pilihan tidak tersedia.")
            jeda()


# ============================================================
# MENU UTAMA
# ============================================================
def main():
    db.init_db()
    while True:
        clear_screen()
        total = len(db.get_all_jurnal())
        tampilkan_header("APLIKASI TUI JURNAL KEGIATAN MAHASISWA")
        print(f"Total catatan jurnal tersimpan: {total}\n")
        print("1. Lihat Semua Jurnal")
        print("2. Cari Jurnal (NIM / Kode Matkul / Dosen / Matkul / Tanggal)")
        print("3. Tambah Jurnal (Auto-Lookup NIM & Kode Matkul)")
        print("4. Ubah Jurnal")
        print("5. Hapus Jurnal")
        print("6. Kelola Data Mahasiswa (CRUD)")
        print("7. Kelola Data Mata Kuliah (CRUD)")
        print("8. Laporan Rekap Belajar (JOIN & GROUP BY)")
        print("0. Keluar")

        pilihan = input("\nPilih menu (0-8): ").strip()
        clear_screen()

        if pilihan == "1":
            lihat_jurnal()
            jeda()
        elif pilihan == "2":
            cari_jurnal_fleksibel()
            jeda()
        elif pilihan == "3":
            tambah_jurnal()
            jeda()
        elif pilihan == "4":
            ubah_jurnal()
            jeda()
        elif pilihan == "5":
            hapus_jurnal()
            jeda()
        elif pilihan == "6":
            menu_mahasiswa()
        elif pilihan == "7":
            menu_matkul()
        elif pilihan == "8":
            menu_laporan()
        elif pilihan == "0":
            print("Program selesai. Sampai jumpa!")
            break
        else:
            print("[!] Pilihan tidak tersedia, masukkan angka 0-8.")
            jeda()


if __name__ == "__main__":
    main()