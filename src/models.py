from abc import ABC, abstractmethod
from datetime import datetime


def format_rupiah(nominal):
    """Mengubah angka menjadi format mata uang Rupiah yang rapi."""
    return f"Rp {nominal:,.0f}".replace(",", ".")


class Pasien(ABC):
    """Abstract Base Class untuk merepresentasikan entitas Pasien."""

    def __init__(self, no_rm, nama, nik, keluhan):
        self.__no_rm = no_rm
        self.__nama = ""
        self.__nik = ""
        self.__keluhan = ""

        # Menggunakan setter agar validasi langsung berjalan saat objek dibuat
        self.set_nama(nama)
        self.set_nik(nik)
        self.set_keluhan(keluhan)

    # --- Getter & Setter (Encapsulation) ---
    def get_no_rm(self):
        return self.__no_rm

    def get_nama(self):
        return self.__nama

    def set_nama(self, nama):
        if not nama or not nama.strip():
            raise ValueError("Nama pasien tidak boleh kosong.")
        self.__nama = nama.strip()

    def get_nik(self):
        return self.__nik

    def set_nik(self, nik):
        nik_bersih = str(nik).strip()
        if not nik_bersih.isdigit() or len(nik_bersih) != 16:
            raise ValueError("NIK harus berupa 16 digit angka.")
        self.__nik = nik_bersih

    def get_keluhan(self):
        return self.__keluhan

    def set_keluhan(self, keluhan):
        if not keluhan or not keluhan.strip():
            raise ValueError("Keluhan pasien tidak boleh kosong.")
        self.__keluhan = keluhan.strip()

    # --- Abstract Methods (Abstraction & Polymorphism) ---
    @abstractmethod
    def get_kategori(self):
        pass

    @abstractmethod
    def hitung_biaya_berobat(self, tarif_dokter, total_harga_obat):
        pass


class PasienUmum(Pasien):
    """Subclass untuk pasien jalur mandiri / umum."""

    def __init__(self, no_rm, nama, nik, keluhan):
        super().__init__(no_rm, nama, nik, keluhan)

    def get_kategori(self):
        return "Pasien Umum"

    def hitung_biaya_berobat(self, tarif_dokter, total_harga_obat):
        # Pasien umum menanggung 100% biaya konsultasi dan 100% biaya obat
        total_bayar = tarif_dokter + total_harga_obat
        return {
            "biaya_konsultasi": tarif_dokter,
            "biaya_obat": total_harga_obat,
            "subsidi_bpjs": 0,
            "total_bayar": total_bayar,
        }


class PasienBPJS(Pasien):
    """Subclass untuk pasien peserta BPJS Kesehatan."""

    def __init__(self, no_rm, nama, nik, keluhan, no_bpjs, kelas_bpjs="Kelas 2"):
        super().__init__(no_rm, nama, nik, keluhan)
        self.__no_bpjs = ""
        self.__kelas_bpjs = kelas_bpjs
        self.set_no_bpjs(no_bpjs)

    def get_no_bpjs(self):
        return self.__no_bpjs

    def set_no_bpjs(self, no_bpjs):
        bpjs_bersih = str(no_bpjs).strip()
        if not bpjs_bersih.isdigit() or len(bpjs_bersih) < 8:
            raise ValueError("Nomor kartu BPJS harus berupa angka minimal 8 digit.")
        self.__no_bpjs = bpjs_bersih

    def get_kelas_bpjs(self):
        return self.__kelas_bpjs

    def get_kategori(self):
        return f"Pasien BPJS ({self.__kelas_bpjs})"

    def hitung_biaya_berobat(self, tarif_dokter, total_harga_obat):
        # Konsultasi dokter ditanggung 100% BPJS, obat mendapat subsidi 80%
        subsidi_obat = 0.80 * total_harga_obat
        biaya_obat_mandiri = total_harga_obat - subsidi_obat
        total_subsidi = tarif_dokter + subsidi_obat

        return {
            "biaya_konsultasi": 0,
            "biaya_obat": biaya_obat_mandiri,
            "subsidi_bpjs": total_subsidi,
            "total_bayar": biaya_obat_mandiri,
        }


class Dokter:
    """Class untuk merepresentasikan data dokter klinik."""

    def __init__(self, id_dokter, nama, spesialisasi, tarif_konsultasi):
        self.__id_dokter = id_dokter
        self.__nama = nama
        self.__spesialisasi = spesialisasi
        self.__tarif_konsultasi = 0
        self.set_tarif_konsultasi(tarif_konsultasi)

    def get_id_dokter(self):
        return self.__id_dokter

    def get_nama(self):
        return self.__nama

    def get_spesialisasi(self):
        return self.__spesialisasi

    def get_tarif_konsultasi(self):
        return self.__tarif_konsultasi

    def set_tarif_konsultasi(self, tarif):
        if tarif < 0:
            raise ValueError("Tarif konsultasi dokter tidak boleh negatif.")
        self.__tarif_konsultasi = tarif


class Obat:
    """Class untuk mengelola data dan stok obat apotek klinik."""

    def __init__(self, kode_obat, nama_obat, harga, stok):
        self.__kode_obat = kode_obat
        self.__nama_obat = nama_obat
        self.__harga = 0
        self.__stok = 0
        self.set_harga(harga)
        self.tambah_stok(stok)

    def get_kode_obat(self):
        return self.__kode_obat

    def get_nama_obat(self):
        return self.__nama_obat

    def get_harga(self):
        return self.__harga

    def set_harga(self, harga):
        if harga < 0:
            raise ValueError("Harga obat tidak boleh negatif.")
        self.__harga = harga

    def get_stok(self):
        return self.__stok

    def tambah_stok(self, jumlah):
        if jumlah <= 0:
            raise ValueError("Jumlah penambahan stok harus lebih dari 0.")
        self.__stok += jumlah

    def kurangi_stok(self, jumlah):
        if jumlah <= 0:
            raise ValueError("Jumlah pengambilan obat harus lebih dari 0.")
        if jumlah > self.__stok:
            raise ValueError(
                f"Stok {self.__nama_obat} tidak mencukupi (tersisa {self.__stok})."
            )
        self.__stok -= jumlah


class RekamMedis:
    """Class hasil pemeriksaan yang menggabungkan Pasien, Dokter, dan Obat (Composition)."""

    def __init__(self, id_transaksi, pasien, dokter, diagnosa, daftar_resep):
        self.__id_transaksi = id_transaksi
        self.__pasien = pasien
        self.__dokter = dokter
        self.__diagnosa = diagnosa
        self.__daftar_resep = daftar_resep  # List berisi tuple (objek_obat, jumlah)
        self.__waktu_periksa = datetime.now().strftime("%d-%m-%Y %H:%M:%S")

    def get_id_transaksi(self):
        return self.__id_transaksi

    def get_pasien(self):
        return self.__pasien

    def get_dokter(self):
        return self.__dokter

    def get_diagnosa(self):
        return self.__diagnosa

    def get_waktu_periksa(self):
        return self.__waktu_periksa

    def hitung_total_obat(self):
        total = 0
        for obat, jumlah in self.__daftar_resep:
            total += obat.get_harga() * jumlah
        return total

    def hitung_rincian_biaya(self):
        # Memanggil method polymorphic sesuai jenis objek pasien (Umum / BPJS)
        return self.__pasien.hitung_biaya_berobat(
            self.__dokter.get_tarif_konsultasi(),
            self.hitung_total_obat(),
        )

    def cetak_struk(self):
        rincian = self.hitung_rincian_biaya()
        print("\n" + "=" * 54)
        print("           STRUK PEMERIKSAAN & PEMBAYARAN")
        print("=" * 54)
        print(f"ID Transaksi   : {self.__id_transaksi}")
        print(f"Waktu Periksa  : {self.__waktu_periksa}")
        print(f"No. Rekam Medis: {self.__pasien.get_no_rm()}")
        print(f"Nama Pasien    : {self.__pasien.get_nama()}")
        print(f"Kategori       : {self.__pasien.get_kategori()}")
        if isinstance(self.__pasien, PasienBPJS):
            print(f"No. Kartu BPJS : {self.__pasien.get_no_bpjs()}")
        print("-" * 54)
        print(f"Dokter         : {self.__dokter.get_nama()} ({self.__dokter.get_spesialisasi()})")
        print(f"Keluhan        : {self.__pasien.get_keluhan()}")
        print(f"Diagnosa       : {self.__diagnosa}")
        print("-" * 54)
        print("Resep Obat:")
        if not self.__daftar_resep:
            print("  - Tidak ada resep obat")
        else:
            for obat, jumlah in self.__daftar_resep:
                subtotal = obat.get_harga() * jumlah
                print(f"  - {obat.get_nama_obat()} ({jumlah}x) : {format_rupiah(subtotal)}")
        print("-" * 54)
        print(f"Biaya Konsultasi : {format_rupiah(rincian['biaya_konsultasi'])}")
        print(f"Biaya Obat       : {format_rupiah(rincian['biaya_obat'])}")
        print(f"Subsidi BPJS     : {format_rupiah(rincian['subsidi_bpjs'])}")
        print(f"TOTAL BAYAR      : {format_rupiah(rincian['total_bayar'])}")
        print("=" * 54)