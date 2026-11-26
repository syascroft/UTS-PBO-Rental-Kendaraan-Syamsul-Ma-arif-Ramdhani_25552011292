from kendaraan import *
from mobil import *
from motor import *
from pelanggan import *
from penyewaan import *

daftar_kendaraan = []
daftar_pelanggan = []
daftar_penyewaan = []

daftar_kendaraan.append(Mobil("M01", "Toyota Avanza", 350000, 7, "Automatic", 150))
daftar_kendaraan.append(Mobil("M02", "Honda Brio", 300000, 5, "Manual", 120))
daftar_kendaraan.append(Motor("MT01", "Honda Vario", 100000, "Matic", 125, 2))
daftar_kendaraan.append(Motor("MT02", "Yamaha NMAX", 150000, "Matic", 155, 2))
daftar_pelanggan.append(Pelanggan("PL01", "Andi", "081234567890", "Bandung"))
daftar_pelanggan.append(Pelanggan("PL02", "Siti", "082345678901", "Cimahi"))
daftar_penyewaan.append(Penyewaan("S001", daftar_pelanggan[0], daftar_kendaraan[0], 3))

# Mencari data berdasarkan kode atau ID.
def cari_kendaraan(kode):
    for k in daftar_kendaraan:
        if k.get_kode_kendaraan() == kode:
            return k
    return None

def cari_pelanggan(id_pelanggan):
    for p in daftar_pelanggan:
        if p.get_id_pelanggan() == id_pelanggan:
            return p
    return None

def cari_penyewaan(kode):
    for s in daftar_penyewaan:
        if s.get_kode_penyewaan() == kode:
            return s
    return None

def tambah_data():
    print("\n1. Tambah Mobil\n2. Tambah Motor\n3. Tambah Pelanggan\n4. Tambah Penyewaan")
    pilih = input("Pilih: ")
    try:
        if pilih in ("1", "2"):
            kode = input("Kode Kendaraan: ")
            if cari_kendaraan(kode):
                print("Kode sudah dipakai!")
                return
            merk = input("Merk           : ")
            harga = int(input("Harga Sewa     : "))
            if pilih == "1":
                kursi = int(input("Jumlah Kursi   : "))
                transmisi = input("Transmisi      : ")
                bagasi = int(input("Kapasitas Bagasi: "))
                daftar_kendaraan.append(Mobil(kode, merk, harga, kursi, transmisi, bagasi))
            else:
                jenis = input("Jenis Motor    : ")
                cc = int(input("Kapasitas Mesin: "))
                helm = int(input("Jumlah Helm    : "))
                daftar_kendaraan.append(Motor(kode, merk, harga, jenis, cc, helm))
            print("Kendaraan berhasil ditambahkan.")
        elif pilih == "3":
            id_p = input("ID Pelanggan: ")
            if cari_pelanggan(id_p):
                print("ID sudah dipakai!")
                return
            nama = input("Nama        : ")
            telepon = input("No. Telepon : ")
            alamat = input("Alamat      : ")
            daftar_pelanggan.append(Pelanggan(id_p, nama, telepon, alamat))
            print("Pelanggan berhasil ditambahkan.")
        elif pilih == "4":
            kode = input("Kode Penyewaan: ")
            if cari_penyewaan(kode):
                print("Kode sudah dipakai!")
                return
            p = cari_pelanggan(input("ID Pelanggan : "))
            k = cari_kendaraan(input("Kode Kendaraan: "))
            if p is None or k is None:
                print("Pelanggan atau kendaraan tidak ditemukan.")
                return
            if k.get_status() != "Tersedia":
                print("Kendaraan sedang disewa.")
                return
            lama = int(input("Lama Sewa (hari): "))
            daftar_penyewaan.append(Penyewaan(kode, p, k, lama))
            print("Penyewaan berhasil ditambahkan.")
        else:
            print("Pilihan tidak valid.")
    except ValueError as e:
        print("Gagal:", e)
def tampilkan_data():
    print("\n=== DATA KENDARAAN ===")
    for k in daftar_kendaraan:
        k.tampilkan_info()
    print("\n=== DATA PELANGGAN ===")
    for p in daftar_pelanggan:
        p.tampilkan_info()
    print("\n=== DATA PENYEWAAN ===")
    for s in daftar_penyewaan:
        s.tampilkan_info()
def cari_data():
    print("\n1. Cari Kendaraan (Kode)\n2. Cari Pelanggan (ID)\n3. Cari Penyewaan (Kode)")
    pilih = input("Pilih: ")
    if pilih == "1":
        k = cari_kendaraan(input("Kode Kendaraan: "))
        k.tampilkan_info() if k else print("Data tidak ditemukan.")
    elif pilih == "2":
        p = cari_pelanggan(input("ID Pelanggan: "))
        p.tampilkan_info() if p else print("Data tidak ditemukan.")
    elif pilih == "3":
        s = cari_penyewaan(input("Kode Penyewaan: "))
        s.tampilkan_info() if s else print("Data tidak ditemukan.")
    else:
        print("Pilihan tidak valid.")
def ubah_data():
    print("\n1. Ubah Harga Sewa\n2. Ubah No. Telepon Pelanggan"
          "\n3. Ubah Lama Sewa\n4. Selesaikan Penyewaan")
    pilih = input("Pilih: ")
    if pilih == "1":
        k = cari_kendaraan(input("Kode Kendaraan: "))
        if k is None:
            print("Kendaraan tidak ditemukan.")
            return
        try:
            harga = int(input("Harga baru: "))
            print("Berhasil." if k.ubah_harga_sewa(harga) else "Harga tidak valid.")
            for s in daftar_penyewaan:
                if s.get_kendaraan() is k and s.get_status_penyewaan() == "Berlangsung":
                    s.hitung_total_biaya()
        except ValueError:
            print("Harga harus berupa angka.")
    elif pilih == "2":
        p = cari_pelanggan(input("ID Pelanggan: "))
        if p is None:
            print("Pelanggan tidak ditemukan.")
            return
        print("Berhasil." if p.ubah_no_telepon(input("No. Telepon baru: "))
              else "Nomor telepon tidak boleh kosong.")
    elif pilih == "3":
        s = cari_penyewaan(input("Kode Penyewaan: "))
        if s is None:
            print("Penyewaan tidak ditemukan.")
            return
        try:
            lama = int(input("Lama sewa baru: "))
            print("Berhasil." if s.ubah_lama_sewa(lama) else "Lama sewa tidak valid.")
        except ValueError:
            print("Lama sewa harus berupa angka.")
    elif pilih == "4":
        s = cari_penyewaan(input("Kode Penyewaan: "))
        if s is None:
            print("Penyewaan tidak ditemukan.")
            return
        print("Penyewaan selesai." if s.selesaikan_penyewaan()
              else "Penyewaan sudah selesai.")
    else:
        print("Pilihan tidak valid.")
def cek_status():
    print("\n1. Status Kendaraan\n2. Status Penyewaan\n3. Jumlah Penyewaan Berlangsung")
    pilih = input("Pilih: ")
    if pilih == "1":
        k = cari_kendaraan(input("Kode Kendaraan: "))
        print(f"Status {k.get_merk()}: {k.get_status()}" if k else "Data tidak ditemukan.")
    elif pilih == "2":
        s = cari_penyewaan(input("Kode Penyewaan: "))
        print(f"Status penyewaan: {s.get_status_penyewaan()}" if s else "Data tidak ditemukan.")
    elif pilih == "3":
        jumlah = 0
        for s in daftar_penyewaan:
            if s.get_status_penyewaan() == "Berlangsung":
                jumlah += 1
        print("Jumlah penyewaan berlangsung:", jumlah)
    else:
        print("Pilihan tidak valid.")
def main():
    while True:
        print("\n===== APLIKASI RENTAL KENDARAAN =====")
        print("1. Tambah data\n2. Tampilkan data\n3. Cari data\n4. Ubah data\n5. Cek status data\n6. Keluar")
        pilih = input("Pilih menu: ")
        if pilih == "1":
            tambah_data()
        elif pilih == "2":
            tampilkan_data()
        elif pilih == "3":
            cari_data()
        elif pilih == "4":
            ubah_data()
        elif pilih == "5":
            cek_status()
        elif pilih == "6":
            print("Terima kasih.")
            break
        else:
            print("Menu tidak valid.")

main()
