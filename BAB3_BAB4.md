# BAB III
# IMPLEMENTASI DAN PENGUJIAN

## 3.1 Gambaran Umum Implementasi

Program **Simple Personal Finance Tracker** diimplementasikan sebagai aplikasi terminal menggunakan bahasa Python. Seluruh logika utama ditempatkan dalam satu berkas, yaitu `main.py`, agar struktur program mudah dipahami dan sesuai dengan materi perkuliahan. Program hanya menggunakan modul bawaan Python, yaitu `csv` untuk membaca dan menulis berkas CSV serta `os` untuk memeriksa dan membuat folder.

Data transaksi disimpan di `data/transaksi.csv`, sedangkan hasil ekspor disimpan di folder `ekspor/`. Program menggunakan path relatif sehingga harus dijalankan dari folder utama proyek.

Struktur data utama program adalah list berisi list dengan urutan:

```text
[tanggal, jenis, kategori, keterangan, nominal]
```

Contoh isi list di dalam program:

```python
transaksi = [
    ["2026-11-02", "pemasukan", "Uang saku", "Kiriman bulanan", 500000],
    ["2026-11-03", "pengeluaran", "Makanan", "Makan siang kampus", 20000],
    ["2026-11-05", "pengeluaran", "Transportasi", "Bensin motor", 15000],
]
```

Dengan struktur tersebut, `data[0]` adalah tanggal, `data[1]` adalah jenis transaksi, `data[2]` adalah kategori, `data[3]` adalah keterangan, dan `data[4]` adalah nominal.

![Flowchart alur program](my_flowchart_gua67_page-0001.jpg)

*Gambar 3.1 Flowchart alur program Simple Personal Finance Tracker.*

## 3.2 Pembagian Modul Program

Program dibagi menjadi beberapa bagian fungsi agar setiap tugas memiliki tanggung jawab yang jelas.

| No | Bagian | Fungsi | Tugas |
|---:|---|---|---|
| 1 | Utilitas | `format_rupiah`, `tanggal_valid`, `bulan_valid` | Memformat nominal rupiah dan memeriksa format tanggal/bulan. |
| 2 | Input | `input_nominal`, `input_bulan`, `input_nama_file` | Meminta dan memvalidasi input dari pengguna. |
| 3 | Penyimpanan | `baca_transaksi`, `simpan_transaksi` | Membaca data dari CSV dan menambahkan data baru ke CSV. |
| 4 | Transaksi | `tambah_transaksi`, `filter_data`, `hitung_total`, `cetak_tabel_transaksi`, `tampilkan_dan_filter` | Menambah, memfilter, dan menampilkan transaksi. |
| 5 | Laporan | `hitung_laporan_bulanan`, `tampilkan_laporan_bulanan` | Menghitung total, kategori terbesar, dan saving rate. |
| 6 | Ekspor | `ekspor_data`, `ekspor_laporan_bulanan`, `menu_ekspor` | Menulis data dan laporan ke berkas CSV. |
| 7 | Navigasi | `tampilkan_dashboard`, `tampilkan_menu`, `main` | Menampilkan dashboard, menu, dan menjalankan program. |

## 3.3 Penjelasan Kode Utama

### 3.3.1 Membaca Data dari CSV

Fungsi `baca_transaksi` membaca isi `data/transaksi.csv` dan mengubah setiap baris menjadi list. Jika berkas belum ada, program tidak berhenti karena `FileNotFoundError` ditangani.

```python
def baca_transaksi():
    transaksi = []
    try:
        with open(FILE_TRANSAKSI, "r", newline="") as file:
            reader = csv.reader(file)
            for baris in reader:
                if len(baris) != 5:
                    continue
                if baris[0] == "tanggal":
                    continue
                try:
                    nominal = int(baris[4])
                except ValueError:
                    continue
                transaksi.append([baris[0], baris[1], baris[2], baris[3], nominal])
    except FileNotFoundError:
        pass
    return transaksi
```

Penjelasan:

1. `csv.reader` membaca berkas CSV baris demi baris.
2. Baris yang jumlah kolomnya bukan lima dilewati agar data rusak tidak menyebabkan error.
3. Baris header dengan nilai `tanggal` dilewati.
4. Nominal dikonversi menjadi bilangan bulat. Jika gagal, baris tersebut dilewati.
5. Jika berkas belum ada, fungsi mengembalikan list kosong sehingga program tetap dapat berjalan.

### 3.3.2 Menyimpan Transaksi Baru

Fungsi `simpan_transaksi` menambahkan satu transaksi ke bagian akhir berkas.

```python
def simpan_transaksi(data):
    os.makedirs("data", exist_ok=True)
    file_baru = not os.path.exists(FILE_TRANSAKSI) or os.path.getsize(FILE_TRANSAKSI) == 0
    with open(FILE_TRANSAKSI, "a", newline="") as file:
        writer = csv.writer(file)
        if file_baru:
            writer.writerow(["tanggal", "jenis", "kategori", "keterangan", "nominal"])
        writer.writerow(data)
```

Penjelasan:

1. `os.makedirs("data", exist_ok=True)` memastikan folder `data` tersedia.
2. Mode `"a"` digunakan agar data lama tidak terhapus.
3. Header hanya ditulis jika berkas belum ada atau masih kosong.
4. Data baru langsung ditambahkan sebagai baris terakhir.

### 3.3.3 Validasi Nominal

Nominal harus berupa bilangan bulat positif. Validasi dilakukan menggunakan perulangan dan penanganan `ValueError`.

```python
def input_nominal():
    while True:
        teks = input("Nominal: ").strip()
        try:
            nominal = int(teks)
            if nominal <= 0:
                print("Nominal harus lebih besar dari 0.")
            else:
                return nominal
        except ValueError:
            print("Nominal harus berupa angka bulat.")
```

Jika pengguna memasukkan teks yang bukan angka, program menampilkan pesan kesalahan dan meminta input ulang. Jika angka yang dimasukkan nol atau negatif, program juga menolak input tersebut.

### 3.3.4 Dashboard dan Lima Transaksi Terakhir

Dashboard menampilkan total pemasukan, total pengeluaran, saldo, dan lima transaksi terakhir.

```python
def tampilkan_dashboard(transaksi):
    total = hitung_total(transaksi)
    saldo = total[0] - total[1]
    print("\n===== DASHBOARD =====")
    print("Total Pemasukan   :", format_rupiah(total[0]))
    print("Total Pengeluaran :", format_rupiah(total[1]))
    print("Saldo             :", format_rupiah(saldo))
    print("\n5 Transaksi Terakhir:")
    if len(transaksi) == 0:
        print("Belum ada transaksi.")
        return
    mulai = len(transaksi) - 5
    if mulai < 0:
        mulai = 0
    for i in range(len(transaksi) - 1, mulai - 1, -1):
        data = transaksi[i]
        print(f"{data[0]} | {data[1]} | {data[2]} | {format_rupiah(data[4])}")
```

Perulangan dimulai dari indeks terakhir agar transaksi terbaru tampil lebih dahulu. Nilai `mulai` dibatasi minimal nol agar program tetap aman ketika jumlah transaksi kurang dari lima.

### 3.3.5 Laporan Bulanan dan Saving Rate

Laporan bulanan menghitung total pemasukan, total pengeluaran, saldo, kategori pengeluaran terbesar, serta saving rate.

```python
def hitung_laporan_bulanan(transaksi, bulan):
    total_pemasukan = 0
    total_pengeluaran = 0
    kategori_list = []
    for data in transaksi:
        if data[0][:7] == bulan:
            if data[1] == "pemasukan":
                total_pemasukan += data[4]
            elif data[1] == "pengeluaran":
                total_pengeluaran += data[4]
                ketemu = False
                for item in kategori_list:
                    if item[0] == data[2]:
                        item[1] += data[4]
                        ketemu = True
                        break
                if not ketemu:
                    kategori_list.append([data[2], data[4]])
    saldo = total_pemasukan - total_pengeluaran
    if total_pemasukan > 0:
        saving_rate = (total_pemasukan - total_pengeluaran) / total_pemasukan * 100
    else:
        saving_rate = 0.0
    nama_terbesar = "-"
    nominal_terbesar = 0
    for item in kategori_list:
        if item[1] > nominal_terbesar:
            nama_terbesar = item[0]
            nominal_terbesar = item[1]
    return [
        total_pemasukan,
        total_pengeluaran,
        saldo,
        kategori_list,
        nama_terbesar,
        nominal_terbesar,
        saving_rate,
    ]
```

Penjelasan:

1. `data[0][:7]` mengambil bagian `YYYY-MM` dari tanggal sehingga transaksi dapat difilter berdasarkan bulan.
2. Total pemasukan dan pengeluaran dihitung secara terpisah.
3. Kategori pengeluaran dijumlahkan menggunakan list `kategori_list`.
4. Saving rate dihitung dengan rumus `(pemasukan - pengeluaran) / pemasukan * 100`.
5. Jika total pemasukan bernilai nol, saving rate diisi `0.0` agar tidak terjadi pembagian dengan nol.

### 3.3.6 Ekspor Laporan Bulanan

Fungsi `ekspor_laporan_bulanan` menulis hasil laporan bulanan ke berkas CSV dengan format dua kolom, yaitu `metrik` dan `nilai`.

```python
def ekspor_laporan_bulanan(transaksi, bulan, nama_file):
    hasil = hitung_laporan_bulanan(transaksi, bulan)
    os.makedirs(FOLDER_EKSPOR, exist_ok=True)
    path = FOLDER_EKSPOR + "/" + nama_file
    with open(path, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["metrik", "nilai"])
        writer.writerow(["periode", bulan])
        writer.writerow(["total_pemasukan", hasil[0]])
        writer.writerow(["total_pengeluaran", hasil[1]])
        writer.writerow(["saldo", hasil[2]])
        writer.writerow(["kategori_terbesar", f"{hasil[4]} ({hasil[5]})"])
        writer.writerow(["saving_rate_persen", f"{hasil[6]:.1f}"])
    print("Ekspor berhasil:", path)
```

Saving rate pada berkas CSV ditulis dengan satu angka desimal, sedangkan tampilan terminal menggunakan dua angka desimal. Perbedaan ini hanya pada format tampilan, bukan pada nilai perhitungan.

## 3.4 Hasil Implementasi

Bagian ini menampilkan hasil program menggunakan tiga data contoh pada `data/transaksi.csv`.

### 3.4.1 Tampilan Dashboard Awal

```text
===== DASHBOARD =====
Total Pemasukan   : Rp 500.000
Total Pengeluaran : Rp 35.000
Saldo             : Rp 465.000

5 Transaksi Terakhir:
2026-11-05 | pengeluaran | Transportasi | Rp 15.000
2026-11-03 | pengeluaran | Makanan | Rp 20.000
2026-11-02 | pemasukan | Uang saku | Rp 500.000
```

Karena data contoh hanya berisi tiga transaksi, seluruh transaksi ditampilkan meskipun judul bagian menyebut lima transaksi terakhir.

### 3.4.2 Tambah Pemasukan

Pengujian penambahan pemasukan dilakukan dengan data tanggal `2026-11-10`, kategori `Uang saku`, keterangan `Makan malam`, dan nominal `25000`.

```text
--- Tambah Pemasukan ---
Tanggal (YYYY-MM-DD): 2026-11-10
Kategori: Uang saku
Keterangan: Makan malam
Nominal: 25000
Transaksi berhasil ditambahkan.
```

Setelah data ditambahkan, dashboard berubah menjadi:

```text
Total Pemasukan   : Rp 525.000
Total Pengeluaran : Rp 35.000
Saldo             : Rp 490.000

5 Transaksi Terakhir:
2026-11-10 | pemasukan | Uang saku | Rp 25.000
2026-11-05 | pengeluaran | Transportasi | Rp 15.000
2026-11-03 | pengeluaran | Makanan | Rp 20.000
2026-11-02 | pemasukan | Uang saku | Rp 500.000
```

Data tersebut juga masih tampil ketika program dijalankan ulang. Hal ini menunjukkan bahwa proses penyimpanan ke CSV berjalan dengan baik.

### 3.4.3 Tampilkan dan Filter Transaksi

Menu tampilkan transaksi menyediakan tiga pilihan, yaitu semua transaksi, hanya pemasukan, dan hanya pengeluaran.

```text
Tanggal    | Jenis       | Kategori        | Keterangan           | Nominal
--------------------------------------------------------------------------------
2026-11-02 | pemasukan   | Uang saku       | Kiriman bulanan      | Rp 500.000
2026-11-03 | pengeluaran | Makanan         | Makan siang kampus   | Rp 20.000
2026-11-05 | pengeluaran | Transportasi    | Bensin motor         | Rp 15.000
--------------------------------------------------------------------------------
Total Pemasukan   : Rp 500.000
Total Pengeluaran : Rp 35.000
Saldo             : Rp 465.000
```

Hasil pengujian filter:

| Pilihan filter | Jumlah baris | Total Pemasukan | Total Pengeluaran | Saldo |
|---|---:|---:|---:|---:|
| Semua transaksi | 3 | Rp 500.000 | Rp 35.000 | Rp 465.000 |
| Hanya pemasukan | 1 | Rp 500.000 | Rp 0 | Rp 500.000 |
| Hanya pengeluaran | 2 | Rp 0 | Rp 35.000 | Rp -35.000 |

Total pada bagian bawah tabel mengikuti data yang sedang ditampilkan. Oleh karena itu, ketika hanya pengeluaran yang ditampilkan, saldo menjadi `Rp -35.000`.

### 3.4.4 Laporan Bulanan

Pengujian laporan bulanan dilakukan untuk periode `2026-11`.

```text
===== LAPORAN BULANAN 2026-11 =====
Total Pemasukan   : Rp 500.000
Total Pengeluaran : Rp 35.000
Saldo             : Rp 465.000
Kategori Terbesar : Makanan (Rp 20.000)
Saving Rate       : 93.00%

Rincian Pengeluaran per Kategori:
- Makanan: Rp 20.000
- Transportasi: Rp 15.000
```

Nilai saving rate dihitung sebagai berikut:

```text
(500000 - 35000) / 500000 x 100% = 93%
```

Program menampilkan `93.00%` karena menggunakan format dua angka desimal. Pada berkas CSV, nilai tersebut ditulis sebagai `93.0`.

Pengujian juga dilakukan pada bulan `2026-12` yang tidak memiliki transaksi. Hasilnya:

```text
===== LAPORAN BULANAN 2026-12 =====
Total Pemasukan   : Rp 0
Total Pengeluaran : Rp 0
Saldo             : Rp 0
Kategori Terbesar : -
Saving Rate       : 0.00%
Catatan: total pemasukan 0, saving rate dianggap 0%.

Rincian Pengeluaran per Kategori:
- Tidak ada pengeluaran pada bulan ini.
```

### 3.4.5 Ekspor CSV

Menu ekspor menghasilkan empat jenis berkas sesuai pilihan pengguna.

| Berkas | Isi | Jumlah baris |
|---|---|---:|
| `ekspor/transaksi_ekspor.csv` | Semua transaksi | 4 baris (header + 3 data) |
| `ekspor/pemasukan_ekspor.csv` | Hanya pemasukan | 2 baris (header + 1 data) |
| `ekspor/pengeluaran_ekspor.csv` | Hanya pengeluaran | 3 baris (header + 2 data) |
| `ekspor/laporan_bulanan_2026-11.csv` | Laporan bulanan | 7 baris (header + 6 metrik) |

Isi `ekspor/laporan_bulanan_2026-11.csv`:

```text
metrik,nilai
periode,2026-11
total_pemasukan,500000
total_pengeluaran,35000
saldo,465000
kategori_terbesar,Makanan (20000)
saving_rate_persen,93.0
```

## 3.5 Pengujian Fungsional

Pengujian dilakukan dengan menjalankan program langsung dari terminal. Setelah pengujian tambah transaksi, data contoh dikembalikan ke tiga baris semula agar isi laporan tetap konsisten.

| No | Skenario | Input | Hasil yang Diharapkan | Hasil Pengujian | Status |
|---:|---|---|---|---|---|
| 1 | Menjalankan program tanpa berkas data | Menu `0` | Dashboard nol dan pesan `Belum ada transaksi.` | Sesuai | Lulus |
| 2 | Menambah pemasukan valid | `2026-11-10`, `Uang saku`, `Makan malam`, `25000` | Data bertambah dan dashboard berubah | Pemasukan menjadi Rp 525.000, saldo Rp 490.000 | Lulus |
| 3 | Membuka ulang program | Menu `0` | Data sebelumnya tetap ada | Transaksi baru masih tampil | Lulus |
| 4 | Tanggal tidak valid | `2026-13-01` | Ditolak dan diminta ulang | Muncul pesan format tanggal salah | Lulus |
| 5 | Tanggal valid | `2026-11-10` | Diterima | Data diproses | Lulus |
| 6 | Kategori kosong | Enter langsung | Ditolak dan diminta ulang | Muncul pesan kategori kosong | Lulus |
| 7 | Nominal bukan angka | `abc` | Ditolak dan diminta ulang | Muncul pesan nominal harus angka | Lulus |
| 8 | Nominal negatif | `-5` | Ditolak dan diminta ulang | Muncul pesan nominal harus lebih dari 0 | Lulus |
| 9 | Nominal valid | `25000` | Diterima | Transaksi berhasil ditambahkan | Lulus |
| 10 | Filter semua transaksi | Pilihan `1` | Tiga transaksi tampil | Tiga transaksi tampil | Lulus |
| 11 | Filter pemasukan | Pilihan `2` | Satu transaksi tampil | Satu transaksi tampil | Lulus |
| 12 | Filter pengeluaran | Pilihan `3` | Dua transaksi tampil | Dua transaksi tampil | Lulus |
| 13 | Laporan bulan berisi data | `2026-11` | Total dan saving rate sesuai | Rp 500.000, Rp 35.000, Rp 465.000, 93.00% | Lulus |
| 14 | Laporan bulan tanpa data | `2026-12` | Total nol dan saving rate 0% | Sesuai | Lulus |
| 15 | Bulan tidak valid | `2026-13` | Ditolak dan diminta ulang | Muncul pesan format bulan salah | Lulus |
| 16 | Ekspor semua transaksi | Pilihan `1` | Berkas berisi tiga transaksi | Sesuai | Lulus |
| 17 | Ekspor pemasukan | Pilihan `2` | Berkas berisi satu transaksi | Sesuai | Lulus |
| 18 | Ekspor pengeluaran | Pilihan `3` | Berkas berisi dua transaksi | Sesuai | Lulus |
| 19 | Ekspor laporan bulanan | Pilihan `4`, `2026-11` | Berkas laporan tujuh baris | Sesuai | Lulus |

## 3.6 Pembahasan

Berdasarkan hasil pengujian, program telah memenuhi kebutuhan utama proyek, yaitu:

1. Menyimpan transaksi ke berkas CSV dan membacanya kembali saat program dijalankan.
2. Menampilkan dashboard berisi total pemasukan, total pengeluaran, saldo, dan lima transaksi terakhir.
3. Menambahkan pemasukan dan pengeluaran dengan validasi tanggal, kategori, keterangan, dan nominal.
4. Menampilkan seluruh transaksi atau memfilter berdasarkan jenis transaksi.
5. Menghitung laporan bulanan, kategori pengeluaran terbesar, dan saving rate.
6. Menangani kondisi total pemasukan nol agar tidak terjadi pembagian dengan nol.
7. Mengekspor data transaksi dan laporan bulanan ke berkas CSV.

Program juga menerapkan materi yang dipelajari, antara lain variabel dan tipe data, percabangan, perulangan, fungsi, list, file I/O, serta pencarian data secara berurutan. Library eksternal tidak digunakan sehingga program cukup dijalankan dengan Python yang sudah terpasang.

## 3.7 Pembagian Tugas (Draf)

Tabel berikut adalah **draf awal** pembagian tugas. Bagian ini perlu disesuaikan dengan kontribusi nyata setiap anggota sebelum laporan dikumpulkan.

| No | Nama | Draf Peran |
|---:|---|---|
| 1 | Muhammad Dzaki Fadhlurrazak | Perancangan alur program, integrasi fitur, dan presentasi. |
| 2 | M. Hafidh Zakwan | Implementasi transaksi dan dashboard, serta pengujian input. |
| 3 | Ahmad Habil | Implementasi laporan bulanan, saving rate, dan validasi data. |
| 4 | Raditya Ramadhan | Implementasi ekspor CSV, dokumentasi, dan pengujian akhir. |

---

# BAB IV
# PENUTUP

## 4.1 Kesimpulan

Berdasarkan implementasi dan pengujian yang telah dilakukan, dapat disimpulkan bahwa program **Simple Personal Finance Tracker** berhasil dibuat menggunakan bahasa Python dalam bentuk aplikasi terminal. Program mampu mencatat pemasukan dan pengeluaran, menyimpan data ke berkas CSV, menampilkan dashboard, memfilter transaksi, menghitung laporan bulanan, serta mengekspor data dan laporan ke CSV.

Program juga telah menerapkan validasi dasar untuk tanggal, bulan, kategori, keterangan, dan nominal. Kondisi khusus seperti berkas data yang belum ada dan total pemasukan nol juga telah ditangani sehingga program tidak berhenti karena error. Perhitungan saving rate berjalan sesuai rumus yang ditentukan dan hasilnya konsisten antara tampilan terminal dan berkas ekspor.

Dari sisi pembelajaran, proyek ini menunjukkan penerapan konsep dasar pemrograman secara terpadu, meliputi variabel, tipe data, operator, percabangan, perulangan, fungsi, list, file I/O, dan pencarian data.

## 4.2 Keterbatasan

Program yang dibuat masih memiliki beberapa keterbatasan, yaitu:

1. Data hanya dapat ditambah dan dibaca; belum tersedia fitur mengubah atau menghapus transaksi.
2. Validasi tanggal belum memeriksa jumlah hari dalam setiap bulan dan tahun kabisat.
3. Data disimpan dalam satu berkas CSV sehingga belum mendukung banyak pengguna secara bersamaan.
4. Program belum memiliki fitur pencarian berdasarkan kata kunci, pengurutan, atau backup otomatis.
5. Tampilan masih berbasis terminal sehingga belum memiliki antarmuka grafis.
6. Program belum menyediakan ringkasan tahunan atau grafik perkembangan keuangan.

## 4.3 Saran Pengembangan

Beberapa pengembangan yang dapat dilakukan pada versi berikutnya adalah:

1. Menambahkan fitur edit dan hapus transaksi.
2. Menyempurnakan validasi tanggal sesuai jumlah hari dalam bulan dan tahun kabisat.
3. Menambahkan pencarian dan pengurutan transaksi berdasarkan tanggal, kategori, atau nominal.
4. Menambahkan fitur backup data dan konfirmasi sebelum menimpa berkas ekspor.
5. Mengembangkan antarmuka grafis atau aplikasi web sederhana agar lebih mudah digunakan.
6. Menambahkan grafik pemasukan dan pengeluaran untuk mempermudah analisis keuangan.
7. Memisahkan kode ke beberapa modul agar program lebih mudah dikembangkan.
