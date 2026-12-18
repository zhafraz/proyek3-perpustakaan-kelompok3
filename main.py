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

    kode_asli, judul_lama, penulis_lama, penerbit_lama, tahun_lama = buku_lama.to_tuple()

    print("\nData Buku Saat Ini:")
    print(buku_lama.tampilkan_info())

    print("\nMasukkan Data Baru (tekan Enter jika tidak ingin mengubah):")
    judul_baru = input(f"Judul Baru [{judul_lama}]       : ").strip() or judul_lama
    penulis_baru = input(f"Penulis Baru [{penulis_lama}]     : ").strip() or penulis_lama
    penerbit_baru = input(f"Penerbit Baru [{penerbit_lama}]    : ").strip() or penerbit_lama
    tahun_input = input(f"Tahun Terbit Baru [{tahun_lama}]: ").strip()

    if tahun_input == "":
        tahun_baru = tahun_lama
    else:
        try:
            tahun_baru = int(tahun_input)
        except ValueError:
            print("Input tahun harus berupa angka!")
            return

    perpus.update_buku(kode_asli, judul_baru, penulis_baru, penerbit_baru, tahun_baru)
    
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

def tampilkan_pilihan():
    print("\n" + "=" * 42)
    print("   APLIKASI PERPUSTAKAAN KELOMPOK 3 (MySQL)")
    print("=" * 42)
    print("1. Tambah Data Buku")
    print("2. Cari Data Buku")
    print("3. Perbarui Data Buku")
    print("4. Hapus Data Buku")
    print("5. Tampilkan Semua Buku")
    print("6. Tampilkan Riwayat Log Aktivitas")
    print("0. Keluar")
    print("=" * 42)


def main():
    db = DatabaseHandler(DB_CONFIG)
    if db.get_koneksi() is None:
        print("Program dihentikan karena gagal terhubung ke MySQL.")
        return

    log = LogHandler(db)
    perpus = Perpustakaan(db, log)

    try:
        while True:
            tampilkan_pilihan()
            pilihan = input("Pilih menu (0-6): ").strip()

            if pilihan == "1":
                menu_tambah(perpus)
            elif pilihan == "2":
                menu_cari(perpus)
            elif pilihan == "3":
                menu_update(perpus)
            elif pilihan == "4":
                menu_hapus(perpus)
            elif pilihan == "5":
                menu_tampilkan(perpus)
            elif pilihan == "6":
                menu_log(perpus)
            elif pilihan == "0":
                print("\nMenutup koneksi dan keluar dari program. Terima kasih!")
                break
            else:
                print("\nPilihan tidak valid, silakan pilih angka 0-6!")
    except KeyboardInterrupt:
        print("\nProgram dihentikan oleh pengguna.")
    finally:
        perpus.tutup_koneksi()
        print("Koneksi MySQL ditutup.")


if __name__ == "__main__":
    main()