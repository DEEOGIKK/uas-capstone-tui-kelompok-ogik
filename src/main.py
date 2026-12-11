import os

# 10+ contoh data awal (bisa ditambah, diubah, dan dihapus siapa saja dengan nama & NIM berbeda)
data_jurnal = [
    {
        "id_jurnal": 1,
        "nama": "ogikaja",
        "nim": "279838",
        "kode_matkul": "DDP101",
        "nama_matkul": "DDP",
        "nama_dosen": "Pak Dik",
        "sks": 3,
        "tanggal": "2026-12-11",
        "kegiatan": "mengerjakan kuis",
        "durasi_menit": 60,
        "keterangan": "Kuis percabangan dan perulangan Python",
    },
    {
        "id_jurnal": 2,
        "nama": "unyilantara",
        "nim": "279801",
        "kode_matkul": "BD102",
        "nama_matkul": "Basis Data",
        "nama_dosen": "Pak Andi",
        "sks": 3,
        "tanggal": "2026-12-10",
        "kegiatan": "merancang tabel dan relasi",
        "durasi_menit": 90,
        "keterangan": "Menyusun struktur data dan skema awal",
    },
    {
        "id_jurnal": 3,
        "nama": "wiraguna",
        "nim": "279812",
        "kode_matkul": "BD102",
        "nama_matkul": "Basis Data",
        "nama_dosen": "Pak Andi",
        "sks": 3,
        "tanggal": "2026-12-10",
        "kegiatan": "menulis query SQL",
        "durasi_menit": 85,
        "keterangan": "Membuat CREATE TABLE dan INSERT data",
    },
    {
        "id_jurnal": 4,
        "nama": "ogikaja",
        "nim": "279838",
        "kode_matkul": "BD102",
        "nama_matkul": "Basis Data",
        "nama_dosen": "Pak Andi",
        "sks": 3,
        "tanggal": "2026-12-09",
        "kegiatan": "latihan JOIN dan GROUP BY",
        "durasi_menit": 75,
        "keterangan": "Menguji rekap data per mata kuliah",
    },
    {
        "id_jurnal": 5,
        "nama": "siti rahma",
        "nim": "279845",
        "kode_matkul": "DDP101",
        "nama_matkul": "DDP",
        "nama_dosen": "Pak Dik",
        "sks": 3,
        "tanggal": "2026-12-08",
        "kegiatan": "praktikum list dan dictionary",
        "durasi_menit": 95,
        "keterangan": "Menyimpan banyak data mahasiswa",
    },
    {
        "id_jurnal": 6,
        "nama": "budi santoso",
        "nim": "279850",
        "kode_matkul": "ALJ103",
        "nama_matkul": "Aljabar Linear",
        "nama_dosen": "Bu Sari",
        "sks": 3,
        "tanggal": "2026-12-07",
        "kegiatan": "mengerjakan latihan matriks",
        "durasi_menit": 70,
        "keterangan": "Latihan perkalian dan determinan matriks",
    },
    {
        "id_jurnal": 7,
        "nama": "rina putri",
        "nim": "279861",
        "kode_matkul": "KAL104",
        "nama_matkul": "Kalkulus",
        "nama_dosen": "Pak Hendra",
        "sks": 2,
        "tanggal": "2026-12-06",
        "kegiatan": "membahas soal turunan",
        "durasi_menit": 60,
        "keterangan": "Review aturan rantai dan turunan dasar",
    },
    {
        "id_jurnal": 8,
        "nama": "dimas pratama",
        "nim": "279872",
        "kode_matkul": "SO106",
        "nama_matkul": "Sistem Operasi",
        "nama_dosen": "Bu Rina",
        "sks": 3,
        "tanggal": "2026-12-05",
        "kegiatan": "ringkasan materi proses dan thread",
        "durasi_menit": 80,
        "keterangan": "Membandingkan proses dan thread di OS",
    },
    {
        "id_jurnal": 9,
        "nama": "nadia kusuma",
        "nim": "279883",
        "kode_matkul": "JAR107",
        "nama_matkul": "Jaringan Komputer",
        "nama_dosen": "Pak Bagus",
        "sks": 3,
        "tanggal": "2026-12-04",
        "kegiatan": "simulasi IP address dan subnetting",
        "durasi_menit": 90,
        "keterangan": "Menghitung host dan subnet mask",
    },
    {
        "id_jurnal": 10,
        "nama": "rizky maulana",
        "nim": "279894",
        "kode_matkul": "RPL108",
        "nama_matkul": "Rekayasa Perangkat Lunak",
        "nama_dosen": "Bu Dewi",
        "sks": 3,
        "tanggal": "2026-12-03",
        "kegiatan": "diskusi alur branch dan PR Git",
        "durasi_menit": 65,
        "keterangan": "Pembagian tugas dan alur kerja tim",
    },
    {
        "id_jurnal": 11,
        "nama": "ayu lestari",
        "nim": "279905",
        "kode_matkul": "WEB109",
        "nama_matkul": "Pemrograman Web",
        "nama_dosen": "Pak Eko",
        "sks": 2,
        "tanggal": "2026-12-02",
        "kegiatan": "latihan struktur HTML dasar",
        "durasi_menit": 75,
        "keterangan": "Membuat halaman profil sederhana",
    },
]


def clear_screen():
    os.system("cls" if os.name == "nt" else "clear")


def tampilkan_header(judul):
    print("=" * 95)
    print(f"{judul.center(95)}")
    print("=" * 95)


def jeda():
    input("\nTekan [Enter] untuk kembali...")


def lihat_jurnal():
    tampilkan_header("DAFTAR JURNAL MAHASISWA")
    if not data_jurnal:
        print("Belum ada data jurnal.")
        return

    for item in data_jurnal:
        print(f"ID          : {item['id_jurnal']}")
        print(f"Nama / NIM  : {item['nama']} | NIM: {item['nim']}")
        print(
            f"Mata Kuliah : {item['nama_matkul']} ({item['kode_matkul']}) | "
            f"Dosen: {item['nama_dosen']} | SKS: {item['sks']}"
        )
        print(f"Tanggal     : {item['tanggal']} | Durasi: {item['durasi_menit']} menit")
        print(f"Kegiatan    : {item['kegiatan']}")
        print(f"Keterangan  : {item['keterangan']}")
        print("-" * 95)


def tambah_jurnal():
    tampilkan_header("TAMBAH DATA JURNAL BARU")
    nama = input("Nama Mahasiswa        : ").strip()
    nim = input("NIM                   : ").strip()
    nama_matkul = input("Mata Kuliah           : ").strip()
    kode_matkul = input("Kode Matkul (opsional): ").strip().upper()
    nama_dosen = input("Nama Dosen            : ").strip()
    sks_input = input("SKS (angka)           : ").strip()
    kegiatan = input("Kegiatan              : ").strip()
    tanggal = input("Tanggal (YYYY-MM-DD)  : ").strip()
    durasi_input = input("Durasi menit (angka)  : ").strip()
    keterangan = input("Keterangan            : ").strip()

    if (
        not nama
        or not nim
        or not nama_matkul
        or not nama_dosen
        or not kegiatan
        or not sks_input.isdigit()
        or not durasi_input.isdigit()
    ):
        print("\n[!] Input belum valid. Pastikan Nama, NIM, Mata Kuliah, Dosen, dan Kegiatan terisi, serta SKS & durasi berupa angka.")
        return

    if not tanggal:
        tanggal = "2026-12-11"
    if not kode_matkul:
        kode_matkul = nama_matkul[:3].upper()
    if not keterangan:
        keterangan = "-"

    id_baru = max([item["id_jurnal"] for item in data_jurnal], default=0) + 1
    jurnal_baru = {
        "id_jurnal": id_baru,
        "nama": nama,
        "nim": nim,
        "kode_matkul": kode_matkul,
        "nama_matkul": nama_matkul,
        "nama_dosen": nama_dosen,
        "sks": int(sks_input),
        "tanggal": tanggal,
        "kegiatan": kegiatan,
        "durasi_menit": int(durasi_input),
        "keterangan": keterangan,
    }
    data_jurnal.append(jurnal_baru)
    print(f"\n[OK] Data jurnal milik '{nama}' (NIM {nim}) berhasil ditambahkan!")


def ubah_jurnal():
    lihat_jurnal()
    id_input = input("\nMasukkan ID jurnal yang akan diubah: ").strip()
    if not id_input.isdigit():
        print("\n[!] ID harus berupa angka.")
        return

    target_id = int(id_input)
    for item in data_jurnal:
        if item["id_jurnal"] == target_id:
            print(f"\nMengubah ID #{target_id} (kosongkan jika tidak ingin diubah)")
            nama_baru = input(f"Nama [{item['nama']}]               : ").strip()
            nim_baru = input(f"NIM [{item['nim']}]                 : ").strip()
            matkul_baru = input(f"Mata Kuliah [{item['nama_matkul']}] : ").strip()
            kode_baru = input(f"Kode Matkul [{item['kode_matkul']}] : ").strip().upper()
            dosen_baru = input(f"Nama Dosen [{item['nama_dosen']}]  : ").strip()
            sks_baru = input(f"SKS [{item['sks']}]                 : ").strip()
            kegiatan_baru = input(f"Kegiatan [{item['kegiatan']}]    : ").strip()
            tanggal_baru = input(f"Tanggal [{item['tanggal']}]       : ").strip()
            durasi_baru = input(f"Durasi [{item['durasi_menit']}]     : ").strip()
            ket_baru = input(f"Keterangan [{item['keterangan']}]  : ").strip()

            if nama_baru:
                item["nama"] = nama_baru
            if nim_baru:
                item["nim"] = nim_baru
            if matkul_baru:
                item["nama_matkul"] = matkul_baru
            if kode_baru:
                item["kode_matkul"] = kode_baru
            if dosen_baru:
                item["nama_dosen"] = dosen_baru
            if sks_baru.isdigit():
                item["sks"] = int(sks_baru)
            if kegiatan_baru:
                item["kegiatan"] = kegiatan_baru
            if tanggal_baru:
                item["tanggal"] = tanggal_baru
            if durasi_baru.isdigit():
                item["durasi_menit"] = int(durasi_baru)
            if ket_baru:
                item["keterangan"] = ket_baru

            print("\n[OK] Data jurnal berhasil diubah!")
            return

    print("\n[!] ID jurnal tidak ditemukan.")


def hapus_jurnal():
    lihat_jurnal()
    id_input = input("\nMasukkan ID jurnal yang akan dihapus: ").strip()
    if not id_input.isdigit():
        print("\n[!] ID harus berupa angka.")
        return

    target_id = int(id_input)
    for idx, item in enumerate(data_jurnal):
        if item["id_jurnal"] == target_id:
            konfirmasi = input(
                f"Yakin hapus jurnal '{item['kegiatan']}' milik {item['nama']}? (y/n): "
            ).strip().lower()
            if konfirmasi == "y":
                data_jurnal.pop(idx)
                print("\n[OK] Data jurnal berhasil dihapus!")
            else:
                print("\n[i] Penghapusan dibatalkan.")
            return

    print("\n[!] ID jurnal tidak ditemukan.")


def main():
    while True:
        clear_screen()
        tampilkan_header("APLIKASI TUI JURNAL KEGIATAN MAHASISWA")
        print(f"Total data jurnal tersimpan: {len(data_jurnal)}\n")
        print("1. Lihat Semua Jurnal")
        print("2. Tambah Jurnal (Nama, NIM, Matkul, Dosen, SKS, Kegiatan)")
        print("3. Ubah Jurnal")
        print("4. Hapus Jurnal")
        print("0. Keluar")

        pilihan = input("\nPilih menu (0-4): ").strip()
        clear_screen()

        if pilihan == "1":
            lihat_jurnal()
            jeda()
        elif pilihan == "2":
            tambah_jurnal()
            jeda()
        elif pilihan == "3":
            ubah_jurnal()
            jeda()
        elif pilihan == "4":
            hapus_jurnal()
            jeda()
        elif pilihan == "0":
            print("Program selesai. Sampai jumpa!")
            break
        else:
            print("[!] Pilihan tidak tersedia, masukkan angka 0-4.")
            jeda()


if __name__ == "__main__":
    main()