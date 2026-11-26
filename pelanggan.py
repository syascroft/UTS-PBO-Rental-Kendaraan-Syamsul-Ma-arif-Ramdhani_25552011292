# Class Pelanggan untuk menyimpan data penyewa kendaraan.

class Pelanggan:
    def __init__(self, id_pelanggan, nama, no_telepon, alamat):
        # Semua data pelanggan disimpan sebagai atribut private.
        self.__id_pelanggan = id_pelanggan
        self.__nama = nama
        self.__no_telepon = no_telepon
        self.__alamat = alamat

    # Getter untuk membaca atribut private pelanggan.
    def get_id_pelanggan(self):
        return self.__id_pelanggan

    def get_nama(self):
        return self.__nama

    def get_no_telepon(self):
        return self.__no_telepon

    def get_alamat(self):
        return self.__alamat

    # Method untuk menampilkan informasi pelanggan.
    def tampilkan_info(self):
        print("ID Pelanggan :", self.__id_pelanggan)
        print("Nama         :", self.__nama)
        print("No. Telepon  :", self.__no_telepon)
        print("Alamat       :", self.__alamat)

    # Method untuk mengubah nomor telepon dengan validasi sederhana.
    def ubah_no_telepon(self, nomor_baru):
        if nomor_baru == "":
            return False
        self.__no_telepon = nomor_baru
        return True

    # Method untuk mengubah alamat pelanggan.
    def ubah_alamat(self, alamat_baru):
        if alamat_baru == "":
            return False
        self.__alamat = alamat_baru
        return True
