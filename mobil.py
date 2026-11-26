# Class Mobil merupakan subclass dari Kendaraan.
from kendaraan import Kendaraan


class Mobil(Kendaraan):
    def __init__(self, kode_kendaraan, merk, harga_sewa,
                 jumlah_kursi, jenis_transmisi, kapasitas_bagasi):
        # Memanggil constructor superclass untuk mengisi data umum.
        super().__init__(kode_kendaraan, merk, harga_sewa)

        # Atribut private khusus untuk mobil.
        self.__jumlah_kursi = jumlah_kursi
        self.__jenis_transmisi = jenis_transmisi
        self.__kapasitas_bagasi = kapasitas_bagasi

    # Getter untuk membaca data khusus mobil.
    def get_jumlah_kursi(self):
        return self.__jumlah_kursi

    def get_jenis_transmisi(self):
        return self.__jenis_transmisi

    def get_kapasitas_bagasi(self):
        return self.__kapasitas_bagasi

    # Method khusus untuk mengubah jumlah kursi.
    def ubah_jumlah_kursi(self, jumlah_baru):
        if jumlah_baru <= 0:
            return False
        self.__jumlah_kursi = jumlah_baru
        return True

    # Menampilkan data umum dari superclass dan data khusus mobil.
    def tampilkan_info(self):
        print("Jenis Kendaraan: Mobil")
        super().tampilkan_info()
        print("Jumlah Kursi   :", self.__jumlah_kursi)
        print("Transmisi      :", self.__jenis_transmisi)
        print("Kapasitas Bagasi:", self.__kapasitas_bagasi, "liter")
