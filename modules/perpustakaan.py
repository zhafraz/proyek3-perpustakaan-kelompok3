
def hapus_buku(koneksi, kode_buku, catat_log=None):
    """
    Menghapus buku berdasarkan kode buku.
    """

    cursor = None

    try:
        cursor = koneksi.cursor()

        # 1. Memeriksa apakah buku tersedia
        query_cek = "SELECT judul FROM buku WHERE kode_buku = %s"
        cursor.execute(query_cek, (kode_buku,))
        buku = cursor.fetchone()

        if buku is None:
            print("Buku tidak ditemukan.")
            return False

        # 2. Menampilkan judul dan meminta konfirmasi
        print(f"Buku yang akan dihapus: {buku[0]}")
        konfirmasi = input("Yakin ingin menghapus buku? (y/n): ")

        if konfirmasi.lower() != "y":
            print("Penghapusan dibatalkan.")
            return False

        # 3. Menghapus buku
        query_hapus = "DELETE FROM buku WHERE kode_buku = %s"
        cursor.execute(query_hapus, (kode_buku,))

        # 4. Menyimpan perubahan
        koneksi.commit()

        # 5. Mencatat aktivitas penghapusan
        if catat_log is not None:
            catat_log("delete")

        print("Buku berhasil dihapus!")
        return True

    except Exception as e:
        koneksi.rollback()
        print(f"Gagal menghapus buku: {e}")
        return False

    finally:
        if cursor is not None:
            cursor.close()

def cari_buku(koneksi, kode_buku, catat_log=None):
    """
    Mencari buku berdasarkan kode buku.

    Parameter:
    koneksi   : Koneksi database MySQL
    kode_buku : Kode buku yang ingin dicari
    catat_log : Fungsi untuk mencatat aktivitas pencarian
    """

    cursor = None

    try:
        cursor = koneksi.cursor()

        # 1. Mencari buku berdasarkan kode_buku
        query_cari = "SELECT * FROM buku WHERE kode_buku = %s"
        cursor.execute(query_cari, (kode_buku,))
        buku = cursor.fetchone()

        # 2. Mencatat aktivitas pencarian
        if catat_log is not None:
            catat_log("find")

        if buku is None:
            print("Buku tidak ditemukan.")
            return None

        return buku

    except Exception as e:
        print(f"Gagal mencari buku: {e}")
        return None

    finally:
        if cursor is not None:
            cursor.close()


def update_buku(koneksi, kode_buku, judul, penulis, penerbit, tahun_terbit, catat_log=None):
    """
    Memperbarui data buku berdasarkan kode buku (kode buku tidak diubah).

    Parameter:
    koneksi      : Koneksi database MySQL
    kode_buku    : Kode buku yang ingin diperbarui
    judul        : Judul buku baru
    penulis      : Penulis baru
    penerbit     : Penerbit baru
    tahun_terbit : Tahun terbit baru (int)
    catat_log    : Fungsi untuk mencatat aktivitas pembaruan
    """

    cursor = None

    try:
        cursor = koneksi.cursor()

        # 1. Memeriksa apakah buku tersedia
        query_cek = "SELECT * FROM buku WHERE kode_buku = %s"
        cursor.execute(query_cek, (kode_buku,))
        buku = cursor.fetchone()

        if buku is None:
            print("Buku tidak ditemukan.")
            return False

        # 2. Memperbarui data buku
        query_update = """
            UPDATE buku
            SET judul = %s, penulis = %s, penerbit = %s, tahun_terbit = %s
            WHERE kode_buku = %s
        """
        cursor.execute(query_update, (judul, penulis, penerbit, tahun_terbit, kode_buku))

        # 3. Memastikan perubahan tersimpan
        koneksi.commit()

        # 4. Mencatat aktivitas pembaruan
        if catat_log is not None:
            catat_log("update")

        print("Buku berhasil diperbarui!")
        return True

    except Exception as e:
        koneksi.rollback()
        print(f"Gagal memperbarui buku: {e}")
        return False

    finally:
        if cursor is not None:
            cursor.close()