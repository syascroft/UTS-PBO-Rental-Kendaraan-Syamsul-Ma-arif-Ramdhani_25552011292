# Class Penyewaan menjadi penghubung antara satu Pelanggan dan satu Kendaraan.

class Penyewaan:
    def __init__(self, kode_penyewaan, pelanggan, kendaraan, lama_sewa):
        # Atribut private untuk data penyewaan dan relasi antarobject.
        self.__kode_penyewaan = kode_penyewaan
        self.__pelanggan = pelanggan
        self.__kendaraan = kendaraan
        self.__lama_sewa = lama_sewa
        self.__status_penyewaan = "Berlangsung"
        self.__total_biaya = 0

        # Menghitung biaya dan mengubah status kendaraan saat disewa.
        self.hitung_total_biaya()
        self.__kendaraan.ubah_status("Disewa")

    # Getter untuk membaca data penyewaan.
    def get_kode_penyewaan(self):
        return self.__kode_penyewaan

    def get_pelanggan(self):
        return self.__pelanggan

    def get_kendaraan(self):
        return self.__kendaraan

    def get_lama_sewa(self):
        return self.__lama_sewa

    def get_status_penyewaan(self):
        return self.__status_penyewaan

    def get_total_biaya(self):
        return self.__total_biaya

    # Method untuk menghitung total biaya berdasarkan harga per hari.
    def hitung_total_biaya(self):
        self.__total_biaya = self.__kendaraan.get_harga_sewa() * self.__lama_sewa
        return self.__total_biaya

    # Method untuk mengubah lama sewa dengan validasi.
    def ubah_lama_sewa(self, lama_baru):
        if lama_baru <= 0 or self.__status_penyewaan == "Selesai":
            return False
        self.__lama_sewa = lama_baru
        self.hitung_total_biaya()
        return True

    # Method untuk menyelesaikan penyewaan dan mengembalikan status kendaraan.
    def selesaikan_penyewaan(self):
        if self.__status_penyewaan == "Selesai":
            return False
        self.__status_penyewaan = "Selesai"
        self.__kendaraan.ubah_status("Tersedia")
        return True

    # Method untuk menampilkan rincian penyewaan.
    def tampilkan_info(self):
        print("Kode Penyewaan :", self.__kode_penyewaan)
        print("Pelanggan      :", self.__pelanggan.get_nama())
        print("Kendaraan      :", self.__kendaraan.get_merk())
        print("Lama Sewa      :", self.__lama_sewa, "hari")
        print("Harga per Hari : Rp", format(self.__kendaraan.get_harga_sewa(), ",").replace(",", "."))
        print("Total Biaya    : Rp", format(self.__total_biaya, ",").replace(",", "."))
        print("Status Sewa    :", self.__status_penyewaan)
        print("Status Mobil   :", self.__kendaraan.get_status())
