from config import DB_CONFIG
from modules.buku import Buku
from modules.db_handler import DatabaseHandler
from modules.log_handler import LogHandler
from modules.perpustakaan import Perpustakaan


def menu_tambah(perpus):
    print("\n--- [1] Tambah Data Buku ---")
    kode = input("Masukkan Kode Buku   : ").strip()
    if kode == "":
        print("Kode buku tidak boleh kosong!")
        return

    # Pakai cek tanpa log agar tidak mencatat log 'find' palsu
    if perpus.ambil_buku_tanpa_log(kode) is not None:
        print(f"Gagal: Buku dengan kode '{kode}' sudah terdaftar!")
        return

    judul = input("Masukkan Judul Buku  : ").strip()
    penulis = input("Masukkan Nama Penulis: ").strip()
    penerbit = input("Masukkan Penerbit    : ").strip()

    if judul == "" or penulis == "" or penerbit == "":
        print("Judul, penulis, dan penerbit tidak boleh kosong!")
        return

    try:
        tahun = int(input("Masukkan Tahun Terbit: ").strip())
    except ValueError:
        print("Input tahun harus berupa angka!")
        return

    buku_baru = Buku(kode, judul, penulis, penerbit, tahun)
    perpus.tambah_buku(buku_baru)


def menu_cari(perpus):
    print("\n--- [2] Cari Data Buku ---")
    kode = input("Masukkan Kode Buku yang dicari: ").strip()
    if kode == "":
        print("Kode buku tidak boleh kosong!")
        return
    buku = perpus.cari_buku(kode)
    if buku is not None:
        print("\n[Data Buku Ditemukan]")
        print(buku.tampilkan_info())


def menu_update(perpus):
    print("\n--- [3] Perbarui Data Buku ---")
    kode = input("Masukkan Kode Buku yang ingin diubah: ").strip()
    if kode == "":
        print("Kode buku tidak boleh kosong!")
        return

    # Cek keberadaan & ambil data lama tanpa mencatat log 'find'
    buku_lama = perpus.ambil_buku_tanpa_log(kode)
    if buku_lama is None:
        print(f"Buku dengan kode '{kode}' tidak ditemukan!")
        return

    print("\nData Buku Saat Ini:")
    print(buku_lama.tampilkan_info())

    print("\nMasukkan Data Baru:")
    judul_baru = input("Judul Baru       : ").strip()
    penulis_baru = input("Penulis Baru     : ").strip()
    penerbit_baru = input("Penerbit Baru    : ").strip()

    if judul_baru == "" or penulis_baru == "" or penerbit_baru == "":
        print("Judul, penulis, dan penerbit tidak boleh kosong!")
        return

    try:
        tahun_baru = int(input("Tahun Terbit Baru: ").strip())
    except ValueError:
        print("Input tahun harus berupa angka!")
        return

    perpus.update_buku(kode, judul_baru, penulis_baru, penerbit_baru, tahun_baru)


def menu_hapus(perpus):
    print("\n--- [4] Hapus Data Buku ---")
    kode = input("Masukkan Kode Buku yang akan dihapus: ").strip()
    if kode == "":
        print("Kode buku tidak boleh kosong!")
        return

    # Konfirmasi y/n sudah ditangani di dalam hapus_buku()
    perpus.hapus_buku(kode)


def menu_tampilkan(perpus):
    perpus.tampilkan_semua()


def menu_log(perpus):
    perpus.tampilkan_log()