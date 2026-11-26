# Class Motor merupakan subclass dari Kendaraan.
from kendaraan import Kendaraan


class Motor(Kendaraan):
    def __init__(self, kode_kendaraan, merk, harga_sewa,
                 jenis_motor, kapasitas_mesin, jumlah_helm):
        # Memanggil constructor superclass untuk mengisi data umum.
        super().__init__(kode_kendaraan, merk, harga_sewa)

        # Atribut private khusus untuk motor.
        self.__jenis_motor = jenis_motor
        self.__kapasitas_mesin = kapasitas_mesin
        self.__jumlah_helm = jumlah_helm

    # Getter untuk membaca data khusus motor.
    def get_jenis_motor(self):
        return self.__jenis_motor

    def get_kapasitas_mesin(self):
        return self.__kapasitas_mesin

    def get_jumlah_helm(self):
        return self.__jumlah_helm

    # Method khusus untuk mengubah jumlah helm.
    def ubah_jumlah_helm(self, jumlah_baru):
        if jumlah_baru < 0:
            return False
        self.__jumlah_helm = jumlah_baru
        return True

    # Menampilkan data umum dari superclass dan data khusus motor.
    def tampilkan_info(self):
        print("Jenis Kendaraan: Motor")
        super().tampilkan_info()
        print("Jenis Motor    :", self.__jenis_motor)
        print("Kapasitas Mesin:", self.__kapasitas_mesin, "cc")
        print("Jumlah Helm    :", self.__jumlah_helm)
