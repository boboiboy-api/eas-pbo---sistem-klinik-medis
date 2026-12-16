# Sistem Manajemen Klinik Medis (EAS Pemrograman Berorientasi Objek)

Aplikasi berbasis Python dengan paradigma **Object-Oriented Programming (OOP)** untuk mengelola alur operasional klinik medis, mulai dari pendaftaran pasien (Pasien Umum & Pasien BPJS), manajemen antrian, pemeriksaan dokter, pengelolaan stok obat apotek, hingga pencetakan struk biaya berobat dan laporan pendapatan klinik secara otomatis.

## Anggota Kelompok
1. **Ahmad Fikri Ramadhani Irawan (Rama)** — `1492500009`
2. **Haycal Reffi Arvansyah** — `1492500011`
3. **Defa Akbar Wijaya** — `1492500004`

## Struktur Repository
```text
eas-pbo-sistem-klinik-medis/
├── src/
│   ├── models.py        # Abstract class Pasien, subclass, Dokter, Obat, RekamMedis
│   ├── klinik.py        # Class SistemKlinik (pengelola antrian, stok, & laporan)
│   └── main.py          # Antarmuka menu interaktif berbasis CLI
├── screenshots/         # Bukti hasil pengujian seluruh fitur program
├── docs/                # Dokumen Laporan Akhir (PDF), Poster (PNG), & Slide PPT
└── README.md            # Dokumentasi proyek
