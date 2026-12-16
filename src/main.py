from klinik import SistemKlinik


def jalankan_aplikasi():
    klinik = SistemKlinik("Klinik Pratama Sehat Sentosa")

    while True:
        print("\n" + "=" * 54)
        print(f"     SISTEM MANAJEMEN {klinik.get_nama_klinik().upper()}")
        print("=" * 54)
        print("1. Lihat Daftar Dokter & Stok Obat")
        print("2. Pendaftaran Pasien Baru (Masuk Antrian)")
        print("3. Lihat Antrian Pasien Saat Ini")
        print("4. Pemeriksaan Dokter, Resep Obat & Pembayaran")
        print("5. Laporan Riwayat Rekam Medis & Pendapatan")
        print("6. Tambah Stok Obat Apotek")
        print("0. Keluar Program")
        print("-" * 54)

        pilihan = input("Pilih menu (0-6): ").strip()

        if pilihan == "1":
            klinik.tampilkan_dokter_dan_obat()

        elif pilihan == "2":
            print("\n--- PENDAFTARAN PASIEN BARU ---")
            print("Jenis Pasien: [1] Pasien Umum  |  [2] Pasien BPJS")
            jenis = input("Pilih jenis pasien (1/2): ").strip()
            if jenis not in ("1", "2"):
                print("[Gagal] Pilihan jenis pasien harus 1 atau 2.")
                continue

            try:
                nama = input("Nama Lengkap Pasien : ")
                nik = input("NIK (16 digit)      : ")
                keluhan = input("Keluhan Utama       : ")

                if jenis == "2":
                    no_bpjs = input("Nomor Kartu BPJS    : ")
                    kelas = input("Kelas BPJS (1/2/3)  : ").strip()
                    kelas_label = f"Kelas {kelas}" if kelas in ("1", "2", "3") else "Kelas 2"
                    pasien = klinik.tambah_pasien_baru(
                        jenis, nama, nik, keluhan, no_bpjs, kelas_label
                    )
                else:
                    pasien = klinik.tambah_pasien_baru(jenis, nama, nik, keluhan)

                print(
                    f"\n[Berhasil] Pasien {pasien.get_nama()} terdaftar dengan "
                    f"No. RM {pasien.get_no_rm()} ({pasien.get_kategori()})."
                )
            except ValueError as err:
                print(f"\n[Validasi Gagal] {err}")

        elif pilihan == "3":
            klinik.tampilkan_antrian()

        elif pilihan == "4":
            if not klinik.ada_antrian():
                print("\n[Info] Tidak ada pasien dalam antrian untuk diperiksa.")
                continue

            pasien_berikutnya = klinik.intip_pasien_berikutnya()
            print("\n--- PEMERIKSAAN DOKTER ---")
            print(
                f"Pasien Antrian Terdepan: {pasien_berikutnya.get_nama()} "
                f"[{pasien_berikutnya.get_no_rm()} - {pasien_berikutnya.get_kategori()}]"
            )
            print(f"Keluhan                : {pasien_berikutnya.get_keluhan()}")

            klinik.tampilkan_dokter_dan_obat()

            id_dokter = input("\nMasukkan ID Dokter Pemeriksa (contoh: DR-01): ")
            dokter = klinik.cari_dokter_by_id(id_dokter)
            if not dokter:
                print("[Gagal] ID Dokter tidak ditemukan.")
                continue

            diagnosa = input("Masukkan Diagnosa Dokter: ").strip()
            if not diagnosa:
                print("[Gagal] Diagnosa tidak boleh kosong.")
                continue

            daftar_resep = []
            while True:
                tambah_obat = input("Tambahkan resep obat? (y/n): ").strip().lower()
                if tambah_obat == "n":
                    break
                if tambah_obat != "y":
                    print("Ketik 'y' untuk ya atau 'n' untuk selesai.")
                    continue

                kode_obat = input("Masukkan Kode Obat (contoh: OB-01): ")
                obat = klinik.cari_obat_by_kode(kode_obat)
                if not obat:
                    print("[Gagal] Kode obat tidak ditemukan.")
                    continue

                try:
                    qty = int(input(f"Jumlah {obat.get_nama_obat()} yang diresepkan: "))
                    obat.kurangi_stok(qty)
                    daftar_resep.append((obat, qty))
                    print(f"[OK] {obat.get_nama_obat()} ({qty} unit) ditambahkan ke resep.")
                except ValueError as err:
                    print(f"[Gagal] {err}")

            rekam_medis = klinik.proses_pemeriksaan(dokter, diagnosa, daftar_resep)
            rekam_medis.cetak_struk()

        elif pilihan == "5":
            klinik.tampilkan_laporan_rekam_medis()

        elif pilihan == "6":
            klinik.tampilkan_dokter_dan_obat()
            kode_obat = input("\nMasukkan Kode Obat yang akan ditambah stoknya: ")
            obat = klinik.cari_obat_by_kode(kode_obat)
            if not obat:
                print("[Gagal] Kode obat tidak ditemukan.")
                continue

            try:
                tambahan = int(input(f"Jumlah penambahan stok untuk {obat.get_nama_obat()}: "))
                obat.tambah_stok(tambahan)
                print(
                    f"[Berhasil] Stok {obat.get_nama_obat()} sekarang menjadi "
                    f"{obat.get_stok()} unit."
                )
            except ValueError as err:
                print(f"[Gagal] {err}")

        elif pilihan == "0":
            print("\nTerima kasih telah menggunakan Sistem Manajemen Klinik Medis.")
            break

        else:
            print("\n[Peringatan] Menu tidak tersedia. Silakan pilih angka 0 sampai 6.")


if __name__ == "__main__":
    jalankan_aplikasi()