# Simple Personal Finance Tracker

Proyek Akhir Pengenalan Pemrograman  
Kelompok 1 - Kelas R-003  
Program Studi Informatika, Fakultas Sains dan Teknologi, Universitas Jambi, 2026

## Anggota Kelompok

1. Muhammad Dzaki Fadhlurrazak (F1E326025)
2. M.Hafidh Zakwan (F1E326038)
3. Ahmad Habil (F1E326080)
4. Raditya Ramadhan (F1E326073)

## Cara Menjalankan

1. Pastikan Python sudah terpasang.
2. Buka terminal di folder proyek.
3. Jalankan perintah berikut.

```text
python main.py
```

## Menu Program

```text
0. Keluar
1. Tambah Pemasukan
2. Tambah Pengeluaran
3. Tampilkan & Filter Transaksi
4. Laporan Bulanan
5. Ekspor CSV
```

Program menampilkan dashboard berisi total pemasukan, total pengeluaran, saldo, dan 5 transaksi terakhir sebelum pengguna memilih menu.

## Struktur Berkas

```text
.
├── main.py
├── README.md
├── data/
│   └── transaksi.csv
└── ekspor/
    ├── transaksi_ekspor.csv
    ├── pemasukan_ekspor.csv
    ├── pengeluaran_ekspor.csv
    └── laporan_bulanan_2026-11.csv
```

## Format Data Transaksi

File `data/transaksi.csv` menggunakan format berikut.

```text
tanggal,jenis,kategori,keterangan,nominal
2026-11-02,pemasukan,Uang saku,Kiriman bulanan,500000
2026-11-03,pengeluaran,Makanan,Makan siang kampus,20000
2026-11-05,pengeluaran,Transportasi,Bensin motor,15000
```

Keterangan:

- `tanggal` menggunakan format `YYYY-MM-DD`.
- `jenis` berisi `pemasukan` atau `pengeluaran`.
- `nominal` berupa bilangan bulat positif.
- Data baru ditambahkan ke bagian akhir file dengan mode `a`.

## Format Ekspor Laporan

File laporan bulanan menggunakan format berikut.

```text
metrik,nilai
periode,2026-11
total_pemasukan,500000
total_pengeluaran,35000
saldo,465000
kategori_terbesar,Makanan (20000)
saving_rate_persen,93.0
```

## Rumus Saving Rate

```text
saving rate = (total pemasukan - total pengeluaran) / total pemasukan x 100%
```

Jika total pemasukan bernilai 0, saving rate dianggap 0% agar program tidak melakukan pembagian dengan nol.

## Catatan

- Data transaksi disimpan di `data/transaksi.csv`.
- Hasil ekspor disimpan di folder `ekspor/`.
- Jika file data belum ada, program tetap berjalan dengan daftar transaksi kosong.
- Program dijalankan dari folder utama proyek agar path relatif dapat ditemukan.
