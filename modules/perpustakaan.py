from modules.buku import Buku

class Perpustakaan:
    def __init__(self, db, log):
        self.__db = db
        self.__log = log

        def tutup_koneksi(self):
        self.__db.tutup_koneksi()

    def tambah_buku(self, buku_baru):
        koneksi = self.__db.get_koneksi()
        if koneksi is None:
            print("Gagal: Tidak ada koneksi ke database.")
            return False

        cursor = None
        try:
            if isinstance(buku_baru, Buku):
                data = buku_baru.to_tuple()
            else:
                data = tuple(buku_baru)

            kode_buku, judul, penulis, penerbit, tahun_terbit = data

            if not all([str(kode_buku).strip(), str(judul).strip(), str(penulis).strip(), str(penerbit).strip()]):
                print("Gagal: Semua kolom buku wajib diisi.")
                return False

            try:
                tahun_terbit = int(tahun_terbit)
            except (ValueError, TypeError):
                print("Gagal: Tahun terbit harus berupa angka.")
                return False

            if tahun_terbit <= 0:
                print("Gagal: Tahun terbit harus lebih dari 0.")
                return False

            data_valid = (
                str(kode_buku).strip(),
                str(judul).strip(),
                str(penulis).strip(),
                str(penerbit).strip(),
                tahun_terbit,
            )

            cursor = koneksi.cursor()

            query_cek = "SELECT kode_buku FROM buku WHERE kode_buku = %s"
            cursor.execute(query_cek, (data_valid[0],))
            if cursor.fetchone() is not None:
                print(f"Gagal: Kode buku '{data_valid[0]}' sudah digunakan.")
                return False

            query_insert = """
                INSERT INTO buku (kode_buku, judul, penulis, penerbit, tahun_terbit)
                VALUES (%s, %s, %s, %s, %s)
            """
            cursor.execute(query_insert, data_valid)
            koneksi.commit()

            self.__log.catat_log("add")
            print(f"Buku '{data_valid[0]}' berhasil ditambahkan!")
            return True

        except Exception as e:
            if koneksi.is_connected():
                koneksi.rollback()
            print(f"Gagal menambahkan buku: {e}")
            return False

        finally:
            if cursor is not None:
                cursor.close()

    def tampilkan_semua(self):
        koneksi = self.__db.get_koneksi()
        if koneksi is None:
            print("Gagal: Tidak ada koneksi ke database.")
            return []

        cursor = None
        try:
            cursor = koneksi.cursor()
            query = """
                SELECT kode_buku, judul, penulis, penerbit, tahun_terbit
                FROM buku
                ORDER BY kode_buku ASC
            """
            cursor.execute(query)
            rows = cursor.fetchall()

            if not rows:
                print("Belum ada data buku yang tersimpan.")
                return []

            print("\n=== DAFTAR SEMUA BUKU ===")
            daftar_buku = []
            for i, row in enumerate(rows, start=1):
                buku = Buku(row[0], row[1], row[2], row[3], row[4])
                daftar_buku.append(buku)
                print(f"\n[{i}]")
                print(buku.tampilkan_info())
                print("-" * 35)

            return daftar_buku

        except Exception as e:
            print(f"Gagal menampilkan buku: {e}")
            return []

        finally:
            if cursor is not None:
                cursor.close()

                
def tambah_buku(koneksi, buku_baru, catat_log=None):
    cursor = None

    try:
        if isinstance(buku_baru, Buku):
            data = buku_baru.to_tuple()
        else:
            data = tuple(buku_baru)

        kode_buku, judul, penulis, penerbit, tahun_terbit = data

        if not all([str(kode_buku).strip(), str(judul).strip(), str(penulis).strip(), str(penerbit).strip()]):
            print("Gagal: Semua kolom buku wajib diisi.")
            return False

        try:
            tahun_terbit = int(tahun_terbit)
        except (ValueError, TypeError):
            print("Gagal: Tahun terbit harus berupa angka.")
            return False

        data_valid = (
            str(kode_buku).strip(),
            str(judul).strip(),
            str(penulis).strip(),
            str(penerbit).strip(),
            tahun_terbit,
        )

        cursor = koneksi.cursor()

        query_cek = "SELECT kode_buku FROM buku WHERE kode_buku = %s"
        cursor.execute(query_cek, (data_valid[0],))
        if cursor.fetchone() is not None:
            print(f"Gagal: Kode buku '{data_valid[0]}' sudah digunakan.")
            return False

        query_insert = """
            INSERT INTO buku (kode_buku, judul, penulis, penerbit, tahun_terbit)
            VALUES (%s, %s, %s, %s, %s)
        """
        cursor.execute(query_insert, data_valid)
        koneksi.commit()

        if catat_log is not None:
            catat_log("add")

        print(f"Buku '{data_valid[0]}' berhasil ditambahkan!")
        return True

    except Exception as e:
        koneksi.rollback()
        print(f"Gagal menambahkan buku: {e}")
        return False

    finally:
        if cursor is not None:
            cursor.close()


def tampilkan_semua(koneksi):
    cursor = None

    try:
        cursor = koneksi.cursor()

        query = """
            SELECT kode_buku, judul, penulis, penerbit, tahun_terbit
            FROM buku
            ORDER BY kode_buku ASC
        """
        cursor.execute(query)
        daftar_buku = cursor.fetchall()

        if not daftar_buku:
            print("Belum ada data buku yang tersimpan.")
            return []

        print("\n=== DAFTAR SEMUA BUKU ===")
        for i, row in enumerate(daftar_buku, start=1):
            buku = Buku(row[0], row[1], row[2], row[3], row[4])
            print(f"{i}. {buku.tampilkan_info()}")

        return daftar_buku

    except Exception as e:
        print(f"Gagal menampilkan buku: {e}")
        return []

    finally:
        if cursor is not None:
            cursor.close()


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