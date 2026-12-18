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

    def hapus_buku(self, kode_buku):
        koneksi = self.__db.get_koneksi()
        if koneksi is None:
            print("Gagal: Tidak ada koneksi ke database.")
            return False

        kode_buku = str(kode_buku).strip()
        if kode_buku == "":
            print("Gagal: Kode buku tidak boleh kosong.")
            return False

        cursor = None
        try:
            cursor = koneksi.cursor()

            # 1. Cek apakah buku ada dan ambil judulnya (tanpa mencatat log 'find')
            query_cek = "SELECT judul FROM buku WHERE kode_buku = %s"
            cursor.execute(query_cek, (kode_buku,))
            buku = cursor.fetchone()

            if buku is None:
                print("Buku tidak ditemukan.")
                return False

            # 2. Tampilkan judul dan minta konfirmasi
            print(f"Buku yang akan dihapus: {buku[0]}")
            konfirmasi = input("Yakin ingin menghapus buku? (y/n): ").strip().lower()

            if konfirmasi != "y":
                print("Penghapusan dibatalkan.")
                return False

            # 3. Hapus buku dan simpan perubahan ke database
            query_hapus = "DELETE FROM buku WHERE kode_buku = %s"
            cursor.execute(query_hapus, (kode_buku,))
            koneksi.commit()

            # 4. Catat log 'delete' hanya jika penghapusan benar-benar dilakukan
            self.__log.catat_log("delete")
            print("Buku berhasil dihapus!")
            return True

        except Exception as e:
            if koneksi.is_connected():
                koneksi.rollback()
            print(f"Gagal menghapus buku: {e}")
            return False

        finally:
            if cursor is not None:
                cursor.close()

    def cek_kode_buku(self, kode_buku):
        # Dipakai secara internal oleh main.py sebelum input data update
        # Sengaja TIDAK mencatat log 'find' agar tidak ada log palsu
        koneksi = self.__db.get_koneksi()
        if koneksi is None:
            return False

        cursor = None
        try:
            kode_buku = str(kode_buku).strip()
            cursor = koneksi.cursor()
            query = "SELECT kode_buku FROM buku WHERE kode_buku = %s"
            cursor.execute(query, (kode_buku,))
            hasil = cursor.fetchone()
            return hasil is not None
        except Exception as e:
            print(f"Gagal mengecek kode buku: {e}")
            return False
        finally:
            if cursor is not None:
                cursor.close()

    def cari_buku(self, kode_buku):
        koneksi = self.__db.get_koneksi()
        if koneksi is None:
            print("Gagal: Tidak ada koneksi ke database.")
            return None

        kode_buku = str(kode_buku).strip()
        if kode_buku == "":
            print("Gagal: Kode buku tidak boleh kosong.")
            return None

        cursor = None
        try:
            cursor = koneksi.cursor()
            query_cari = """
                SELECT kode_buku, judul, penulis, penerbit, tahun_terbit
                FROM buku
                WHERE kode_buku = %s
            """
            cursor.execute(query_cari, (kode_buku,))
            row = cursor.fetchone()

            # Catat log 'find' karena ini pencarian resmi dari menu Cari
            self.__log.catat_log("find")

            if row is None:
                print("Buku tidak ditemukan.")
                return None

            return Buku(row[0], row[1], row[2], row[3], row[4])

        except Exception as e:
            print(f"Gagal mencari buku: {e}")
            return None

        finally:
            if cursor is not None:
                cursor.close()

    def update_buku(self, kode_buku, judul, penulis, penerbit, tahun_terbit):
        koneksi = self.__db.get_koneksi()
        if koneksi is None:
            print("Gagal: Tidak ada koneksi ke database.")
            return False

        # Rapikan spasi di awal/akhir teks
        kode_buku = str(kode_buku).strip()
        judul = str(judul).strip()
        penulis = str(penulis).strip()
        penerbit = str(penerbit).strip()

        # Validasi sederhana: tidak boleh ada yang kosong
        if kode_buku == "" or judul == "" or penulis == "" or penerbit == "":
            print("Gagal: Kode buku, judul, penulis, dan penerbit wajib diisi.")
            return False

        # Validasi sederhana: tahun terbit harus angka bulat dan > 0
        try:
            tahun_terbit = int(tahun_terbit)
        except (ValueError, TypeError):
            print("Gagal: Tahun terbit harus berupa angka.")
            return False

        if tahun_terbit <= 0:
            print("Gagal: Tahun terbit harus lebih dari 0.")
            return False

        cursor = None
        try:
            cursor = koneksi.cursor()

            # 1. Cek apakah buku ada (tanpa memanggil cari_buku agar tidak jadi log 'find')
            query_cek = "SELECT kode_buku FROM buku WHERE kode_buku = %s"
            cursor.execute(query_cek, (kode_buku,))
            if cursor.fetchone() is None:
                print("Buku tidak ditemukan.")
                return False

            # 2. Update 4 kolom (kode_buku tidak diubah, hanya jadi patokan WHERE)
            query_update = """
                UPDATE buku
                SET judul = %s, penulis = %s, penerbit = %s, tahun_terbit = %s
                WHERE kode_buku = %s
            """
            cursor.execute(query_update, (judul, penulis, penerbit, tahun_terbit, kode_buku))
            koneksi.commit()

            # 3. Catat log 'update' setelah commit berhasil
            self.__log.catat_log("update")
            print("Buku berhasil diperbarui!")
            return True

        except Exception as e:
            if koneksi.is_connected():
                koneksi.rollback()
            print(f"Gagal memperbarui buku: {e}")
            return False

        finally:
            if cursor is not None:
                cursor.close()