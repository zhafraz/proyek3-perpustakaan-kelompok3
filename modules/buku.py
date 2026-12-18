class Buku:
    def __init__(self, kode_buku, judul, penulis, penerbit, tahun_terbit):
        self.__kode_buku = kode_buku
        self.__judul = judul
        self.__penulis = penulis
        self.__penerbit = penerbit
        self.__tahun_terbit = tahun_terbit

    def tampilkan_info(self):
        return (
            f"Kode Buku: {self.__kode_buku}\n" 
            f"Judul: {self.__judul}\n"
            f"Penulis: {self.__penulis}\n"
            f"Penerbit: {self.__penerbit}\n"
            f"Tahun Terbit: {self.__tahun_terbit}"
        )

    def ubah_data(self, judul, penulis, penerbit, tahun_terbit):
        self.__judul = judul
        self.__penulis = penulis
        self.__penerbit = penerbit
        self.__tahun_terbit = tahun_terbit

    def format_simpan(self):
        return ( 
            f"{self.__kode_buku} {self.__judul} {self.__penulis} {self.__penerbit} {self.__tahun_terbit}"
        )

    def get_kode_buku(self):
        return self.__kode_buku

    def to_tuple(self):
        return (
            self.__kode_buku,
            self.__judul,
            self.__penulis,
            self.__penerbit,
            self.__tahun_terbit
        )