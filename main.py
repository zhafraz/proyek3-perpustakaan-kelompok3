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