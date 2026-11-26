# Class Kendaraan sebagai superclass untuk Mobil dan Motor.

class Kendaraan:
    def __init__(self, kode_kendaraan, merk, harga_sewa):
        # Atribut private untuk menyimpan data umum kendaraan.
        self.__kode_kendaraan = kode_kendaraan
        self.__merk = merk
        self.__harga_sewa = harga_sewa
        self.__status = "Tersedia"

    # Getter digunakan untuk membaca atribut private.
    def get_kode_kendaraan(self):
        return self.__kode_kendaraan

    def get_merk(self):
        return self.__merk

    def get_harga_sewa(self):
        return self.__harga_sewa

    def get_status(self):
        return self.__status

    # Method untuk menampilkan informasi kendaraan.
    def tampilkan_info(self):
        print("Kode Kendaraan :", self.__kode_kendaraan)
        print("Merk           :", self.__merk)
        print("Harga Sewa     : Rp", format(self.__harga_sewa, ",").replace(",", "."))
        print("Status         :", self.__status)

    # Method untuk mengubah harga sewa dengan validasi.
    def ubah_harga_sewa(self, harga_baru):
        if harga_baru <= 0:
            return False
        self.__harga_sewa = harga_baru
        return True

    # Status kendaraan hanya dapat diubah melalui method ini.
    def ubah_status(self, status_baru):
        if status_baru not in ("Tersedia", "Disewa"):
            return False
        self.__status = status_baru
        return True
