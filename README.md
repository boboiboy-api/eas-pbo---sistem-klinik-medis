# Sistem Manajemen Klinik Medis (EAS Pemrograman Berorientasi Objek)

Aplikasi berbasis Python dengan paradigma **Object-Oriented Programming (OOP)** untuk mengelola alur operasional klinik medis, mulai dari pendaftaran pasien (Pasien Umum & Pasien BPJS), manajemen antrian, pemeriksaan dokter, pengelolaan stok obat apotek, hingga pencetakan struk biaya berobat dan laporan pendapatan klinik secara otomatis.

## Anggota Kelompok
1. **Ahmad Fikri Ramadhani Irawan** — `1492500009`
2. **Haycal Reffi Arvansyah** — `1492500011`
3. **Defa Akbar Wijaya** — `1492500004`

## Struktur Repository
```text
eas-pbo---sistem-klinik-medis/
├── src/
│   ├── models.py        # Abstract class Pasien, subclass, Dokter, Obat, RekamMedis
│   ├── klinik.py        # Class SistemKlinik (pengelola antrian, stok, & laporan)
│   └── main.py          # Antarmuka menu interaktif berbasis CLI
├── screenshots/         # Bukti hasil pengujian seluruh fitur program
├── docs/                # Dokumen Laporan Akhir (PDF), Poster (PNG), & Slide PPT
└── README.md            # Dokumentasi proyek
```

## Penerapan Konsep Pemrograman Berorientasi Objek (PBO)
* **Abstraction:** Menggunakan *Abstract Base Class* `Pasien` (modul `abc`) dengan *abstract method* `hitung_biaya_berobat()` dan `get_kategori()`.
* **Encapsulation:** Melindungi atribut sensitif (`__nik`, `__no_bpjs`, `__tarif_konsultasi`, `__stok`) menggunakan *access modifier private* serta validasi ketat melalui *getter* dan *setter*.
* **Inheritance:** *Subclass* `PasienUmum` dan `PasienBPJS` mewarisi atribut dan perilaku dasar dari *parent class* `Pasien`.
* **Polymorphism:** Method `hitung_biaya_berobat()` memberikan perilaku kalkulasi biaya yang berbeda secara dinamis:
  * **Pasien Umum:** Menanggung 100% tarif konsultasi dokter dan 100% biaya obat.
  * **Pasien BPJS:** Mendapatkan gratis biaya konsultasi dokter (Rp 0) serta subsidi obat sebesar 80%.
* **Composition:** `class RekamMedis` mengintegrasikan objek `Pasien`, `Dokter`, dan daftar `Obat` menjadi satu kesatuan transaksi pemeriksaan medis.

## Cara Menjalankan Program
1. Pastikan **Python 3** sudah terpasang di perangkat.
2. Unduh atau *clone* repository ini:
   ```bash
   git clone [https://github.com/boboiboy-api/eas-pbo---sistem-klinik-medis.git](https://github.com/boboiboy-api/eas-pbo---sistem-klinik-medis.git)
   ```
3. Masuk ke folder proyek dan jalankan file utama melalui terminal:
   ```bash
   python src/main.py
   ```
