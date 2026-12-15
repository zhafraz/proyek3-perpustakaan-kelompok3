
def hapus_buku(koneksi, id_buku, catat_log=None):
    """
    Menghapus buku berdasarkan ID buku.

    Parameter:
    koneksi   : Koneksi database MySQL
    id_buku   : ID buku yang ingin dihapus
    catat_log : Fungsi untuk mencatat aktivitas penghapusan
    """

    cursor = None

    try:
        cursor = koneksi.cursor()

        # 1. Memeriksa apakah buku tersedia
        query_cek = "SELECT * FROM buku WHERE id_buku = %s"
        cursor.execute(query_cek, (id_buku,))

        buku = cursor.fetchone()

        if buku is None:
            print("Buku tidak ditemukan.")
            return False

        # 2. Menghapus buku
        query_hapus = "DELETE FROM buku WHERE id_buku = %s"
        cursor.execute(query_hapus, (id_buku,))

        # 3. Memastikan perubahan tersimpan
        koneksi.commit()

        # 4. Mencatat aktivitas penghapusan
        if catat_log is not None:
            catat_log("delete", id_buku)

        print("Buku berhasil dihapus!")
        return True

    except Exception as e:
        koneksi.rollback()
        print(f"Gagal menghapus buku: {e}")
        return False

    finally:
        if cursor is not None:
            cursor.close()
