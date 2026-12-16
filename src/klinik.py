from models import (
    Dokter,
    Obat,
    PasienBPJS,
    PasienUmum,
    RekamMedis,
    format_rupiah,
)


class SistemKlinik:
    """Class pengelola alur layanan, antrian, apotek, dan riwayat rekam medis."""

    def __init__(self, nama_klinik):
        self.__nama_klinik = nama_klinik
        self.__daftar_dokter = []
        self.__daftar_obat = []
        self.__antrian_pasien = []
        self.__riwayat_rekam_medis = []
        self.__nomor_urut_rm = 1001
        self.__nomor_urut_trx = 1
        self.__inisialisasi_data_awal()

    def get_nama_klinik(self):
        return self.__nama_klinik

    def __inisialisasi_data_awal(self):
        """Mengisi data awal dokter, stok obat, dan contoh antrian pasien."""
        self.__daftar_dokter = [
            Dokter("DR-01", "dr. Andi Wijaya", "Dokter Umum", 50000),
            Dokter("DR-02", "drg. Siti Rahmawati", "Dokter Gigi", 85000),
            Dokter("DR-03", "dr. Budi Santoso, Sp.PD", "Spesialis Penyakit Dalam", 150000),
        ]

        self.__daftar_obat = [
            Obat("OB-01", "Paracetamol 500mg", 15000, 50),
            Obat("OB-02", "Amoxicillin 500mg", 25000, 35),
            Obat("OB-03", "Antasida Doen", 12000, 40),
            Obat("OB-04", "Vitamin C 500mg", 18000, 60),
            Obat("OB-05", "Cetirizine 10mg", 20000, 30),
        ]

        # Menambahkan 2 pasien awal di antrian untuk memudahkan simulasi
        pasien_awal_1 = PasienUmum(
            self.__buat_no_rm(),
            "Budiono Siregar",
            "3578011205040001",
            "Demam dan sakit kepala sejak kemarin",
        )
        pasien_awal_2 = PasienBPJS(
            self.__buat_no_rm(),
            "Nabila Putri",
            "3578025408030002",
            "Nyeri lambung dan mual",
            "0001234567890",
            "Kelas 1",
        )
        self.__antrian_pasien.extend([pasien_awal_1, pasien_awal_2])

    def __buat_no_rm(self):
        no_rm = f"RM-{self.__nomor_urut_rm}"
        self.__nomor_urut_rm += 1
        return no_rm

    def __buat_id_transaksi(self):
        id_trx = f"TRX-{self.__nomor_urut_trx:04d}"
        self.__nomor_urut_trx += 1
        return id_trx

    def tampilkan_dokter_dan_obat(self):
        print("\n--- DAFTAR DOKTER KLINIK ---")
        print(f"{'ID':<8} | {'Nama Dokter':<26} | {'Spesialisasi':<26} | {'Tarif Konsultasi'}")
        print("-" * 82)
        for d in self.__daftar_dokter:
            print(
                f"{d.get_id_dokter():<8} | {d.get_nama():<26} | "
                f"{d.get_spesialisasi():<26} | {format_rupiah(d.get_tarif_konsultasi())}"
            )

        print("\n--- DAFTAR STOK OBAT APOTEK ---")
        print(f"{'Kode':<8} | {'Nama Obat':<24} | {'Harga Satuan':<16} | {'Stok'}")
        print("-" * 64)
        for o in self.__daftar_obat:
            print(
                f"{o.get_kode_obat():<8} | {o.get_nama_obat():<24} | "
                f"{format_rupiah(o.get_harga()):<16} | {o.get_stok()} unit"
            )

    def tambah_pasien_baru(self, jenis_pasien, nama, nik, keluhan, no_bpjs="", kelas_bpjs="Kelas 2"):
        no_rm = self.__buat_no_rm()
        if jenis_pasien == "1":
            pasien = PasienUmum(no_rm, nama, nik, keluhan)
        elif jenis_pasien == "2":
            pasien = PasienBPJS(no_rm, nama, nik, keluhan, no_bpjs, kelas_bpjs)
        else:
            raise ValueError("Pilihan jenis pasien tidak valid.")

        self.__antrian_pasien.append(pasien)
        return pasien

    def tampilkan_antrian(self):
        print("\n--- ANTRIAN PASIEN SAAT INI ---")
        if not self.__antrian_pasien:
            print("Belum ada pasien dalam antrian.")
            return

        print(f"{'No':<4} | {'No. RM':<9} | {'Nama Pasien':<20} | {'Kategori':<22} | {'Keluhan'}")
        print("-" * 88)
        for idx, p in enumerate(self.__antrian_pasien, start=1):
            print(
                f"{idx:<4} | {p.get_no_rm():<9} | {p.get_nama():<20} | "
                f"{p.get_kategori():<22} | {p.get_keluhan()}"
            )

    def ada_antrian(self):
        return len(self.__antrian_pasien) > 0

    def intip_pasien_berikutnya(self):
        if not self.__antrian_pasien:
            return None
        return self.__antrian_pasien[0]

    def cari_dokter_by_id(self, id_dokter):
        for d in self.__daftar_dokter:
            if d.get_id_dokter().upper() == id_dokter.strip().upper():
                return d
        return None

    def cari_obat_by_kode(self, kode_obat):
        for o in self.__daftar_obat:
            if o.get_kode_obat().upper() == kode_obat.strip().upper():
                return o
        return None

    def proses_pemeriksaan(self, dokter, diagnosa, daftar_resep):
        if not self.__antrian_pasien:
            raise ValueError("Tidak ada pasien dalam antrian.")

        pasien = self.__antrian_pasien.pop(0)
        id_trx = self.__buat_id_transaksi()
        rekam_medis = RekamMedis(id_trx, pasien, dokter, diagnosa, daftar_resep)
        self.__riwayat_rekam_medis.append(rekam_medis)
        return rekam_medis

    def tampilkan_laporan_rekam_medis(self):
        print("\n--- RIWAYAT REKAM MEDIS & PENDAPATAN KLINIK ---")
        if not self.__riwayat_rekam_medis:
            print("Belum ada riwayat pemeriksaan yang selesai.")
            return

        total_pendapatan_tunai = 0
        total_klaim_bpjs = 0

        for rm in self.__riwayat_rekam_medis:
            rincian = rm.hitung_rincian_biaya()
            total_pendapatan_tunai += rincian["total_bayar"]
            total_klaim_bpjs += rincian["subsidi_bpjs"]
            pasien = rm.get_pasien()
            print(
                f"[{rm.get_id_transaksi()}] {rm.get_waktu_periksa()} | "
                f"{pasien.get_nama()} ({pasien.get_kategori()}) | "
                f"Diagnosa: {rm.get_diagnosa()} | "
                f"Bayar: {format_rupiah(rincian['total_bayar'])}"
            )

        print("-" * 82)
        print(f"Total Pasien Diperiksa       : {len(self.__riwayat_rekam_medis)} pasien")
        print(f"Total Pendapatan Tunai Klinik: {format_rupiah(total_pendapatan_tunai)}")
        print(f"Total Klaim Subsidi BPJS     : {format_rupiah(total_klaim_bpjs)}")