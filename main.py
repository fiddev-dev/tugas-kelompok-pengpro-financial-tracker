import csv
import os

FILE_TRANSAKSI = "data/transaksi.csv"
FOLDER_EKSPOR = "ekspor"


def format_rupiah(angka):
    return "Rp " + f"{angka:,.0f}".replace(",", ".")


def tanggal_valid(tanggal):
    if len(tanggal) != 10:
        return False
    if tanggal[4] != "-" or tanggal[7] != "-":
        return False
    if not (tanggal[0:4].isdigit() and tanggal[5:7].isdigit() and tanggal[8:10].isdigit()):
        return False
    bulan = int(tanggal[5:7])
    hari = int(tanggal[8:10])
    if bulan < 1 or bulan > 12:
        return False
    if hari < 1 or hari > 31:
        return False
    return True


def bulan_valid(bulan):
    if len(bulan) != 7:
        return False
    if bulan[4] != "-":
        return False
    if not (bulan[0:4].isdigit() and bulan[5:7].isdigit()):
        return False
    angka_bulan = int(bulan[5:7])
    if angka_bulan < 1 or angka_bulan > 12:
        return False
    return True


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


def simpan_transaksi(data):
    os.makedirs("data", exist_ok=True)
    file_baru = not os.path.exists(FILE_TRANSAKSI) or os.path.getsize(FILE_TRANSAKSI) == 0
    with open(FILE_TRANSAKSI, "a", newline="") as file:
        writer = csv.writer(file)
        if file_baru:
            writer.writerow(["tanggal", "jenis", "kategori", "keterangan", "nominal"])
        writer.writerow(data)


def tambah_transaksi(transaksi, jenis):
    print(f"\n--- Tambah {jenis.title()} ---")
    tanggal = input("Tanggal (YYYY-MM-DD): ").strip()
    while not tanggal_valid(tanggal):
        print("Format tanggal salah. Gunakan YYYY-MM-DD.")
        tanggal = input("Tanggal (YYYY-MM-DD): ").strip()
    kategori = input("Kategori: ").strip()
    while kategori == "":
        print("Kategori tidak boleh kosong.")
        kategori = input("Kategori: ").strip()
    keterangan = input("Keterangan: ").strip()
    while keterangan == "":
        print("Keterangan tidak boleh kosong.")
        keterangan = input("Keterangan: ").strip()
    nominal = input_nominal()
    data = [tanggal, jenis, kategori, keterangan, nominal]
    transaksi.append(data)
    simpan_transaksi(data)
    print("Transaksi berhasil ditambahkan.")


def filter_data(transaksi, jenis):
    hasil = []
    for data in transaksi:
        if data[1] == jenis:
            hasil.append(data)
    return hasil


def hitung_total(transaksi):
    total_pemasukan = 0
    total_pengeluaran = 0
    for data in transaksi:
        if data[1] == "pemasukan":
            total_pemasukan += data[4]
        elif data[1] == "pengeluaran":
            total_pengeluaran += data[4]
    return [total_pemasukan, total_pengeluaran]


def cetak_tabel_transaksi(data):
    if len(data) == 0:
        print("Tidak ada transaksi.")
        return
    print("Tanggal    | Jenis       | Kategori        | Keterangan           | Nominal")
    print("-" * 80)
    total_pemasukan = 0
    total_pengeluaran = 0
    for item in data:
        print(f"{item[0]} | {item[1]:<11} | {item[2]:<15} | {item[3]:<20} | {format_rupiah(item[4])}")
        if item[1] == "pemasukan":
            total_pemasukan += item[4]
        else:
            total_pengeluaran += item[4]
    print("-" * 80)
    print("Total Pemasukan   :", format_rupiah(total_pemasukan))
    print("Total Pengeluaran :", format_rupiah(total_pengeluaran))
    print("Saldo             :", format_rupiah(total_pemasukan - total_pengeluaran))


def tampilkan_dan_filter(transaksi):
    print("\n--- Tampilkan Transaksi ---")
    print("1. Semua Transaksi")
    print("2. Hanya Pemasukan")
    print("3. Hanya Pengeluaran")
    pilihan = input("Pilih (1/2/3): ").strip()
    if pilihan == "1":
        data = transaksi
    elif pilihan == "2":
        data = filter_data(transaksi, "pemasukan")
    elif pilihan == "3":
        data = filter_data(transaksi, "pengeluaran")
    else:
        print("Pilihan tidak valid.")
        return
    cetak_tabel_transaksi(data)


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


def input_bulan():
    bulan = input("Masukkan bulan (YYYY-MM): ").strip()
    while not bulan_valid(bulan):
        print("Format bulan salah. Contoh: 2026-11")
        bulan = input("Masukkan bulan (YYYY-MM): ").strip()
    return bulan


def tampilkan_laporan_bulanan(transaksi):
    bulan = input_bulan()
    hasil = hitung_laporan_bulanan(transaksi, bulan)
    print(f"\n===== LAPORAN BULANAN {bulan} =====")
    print("Total Pemasukan   :", format_rupiah(hasil[0]))
    print("Total Pengeluaran :", format_rupiah(hasil[1]))
    print("Saldo             :", format_rupiah(hasil[2]))
    if hasil[4] == "-":
        print("Kategori Terbesar : -")
    else:
        print("Kategori Terbesar :", f"{hasil[4]} ({format_rupiah(hasil[5])})")
    print("Saving Rate       :", f"{hasil[6]:.2f}%")
    if hasil[0] == 0:
        print("Catatan: total pemasukan 0, saving rate dianggap 0%.")
    print("\nRincian Pengeluaran per Kategori:")
    if len(hasil[3]) == 0:
        print("- Tidak ada pengeluaran pada bulan ini.")
    else:
        for item in hasil[3]:
            print("-", item[0] + ":", format_rupiah(item[1]))


def input_nama_file(nama_default):
    nama = input(f"Nama file (tanpa folder, Enter untuk {nama_default}): ").strip()
    if nama == "":
        nama = nama_default
    return nama


def ekspor_data(data, nama_file):
    os.makedirs(FOLDER_EKSPOR, exist_ok=True)
    path = FOLDER_EKSPOR + "/" + nama_file
    with open(path, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["tanggal", "jenis", "kategori", "keterangan", "nominal"])
        writer.writerows(data)
    print("Ekspor berhasil:", path)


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


def menu_ekspor(transaksi):
    print("\n--- Ekspor CSV ---")
    print("1. Semua Transaksi")
    print("2. Hanya Pemasukan")
    print("3. Hanya Pengeluaran")
    print("4. Laporan Bulanan")
    print("0. Kembali")
    pilihan = input("Pilih (0-4): ").strip()
    if pilihan == "1":
        if len(transaksi) == 0:
            print("Tidak ada data untuk diekspor.")
            return
        nama = input_nama_file("transaksi_ekspor.csv")
        ekspor_data(transaksi, nama)
    elif pilihan == "2":
        data = filter_data(transaksi, "pemasukan")
        if len(data) == 0:
            print("Tidak ada data pemasukan untuk diekspor.")
            return
        nama = input_nama_file("pemasukan_ekspor.csv")
        ekspor_data(data, nama)
    elif pilihan == "3":
        data = filter_data(transaksi, "pengeluaran")
        if len(data) == 0:
            print("Tidak ada data pengeluaran untuk diekspor.")
            return
        nama = input_nama_file("pengeluaran_ekspor.csv")
        ekspor_data(data, nama)
    elif pilihan == "4":
        bulan = input_bulan()
        nama = input_nama_file("laporan_bulanan_" + bulan + ".csv")
        ekspor_laporan_bulanan(transaksi, bulan, nama)
    elif pilihan == "0":
        return
    else:
        print("Pilihan tidak valid.")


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


def tampilkan_menu():
    print("\n===== MENU =====")
    print("0. Keluar")
    print("1. Tambah Pemasukan")
    print("2. Tambah Pengeluaran")
    print("3. Tampilkan & Filter Transaksi")
    print("4. Laporan Bulanan")
    print("5. Ekspor CSV")


def main():
    transaksi = baca_transaksi()
    while True:
        tampilkan_dashboard(transaksi)
        tampilkan_menu()
        pilihan = input("Pilih menu (0-5): ").strip()
        if pilihan == "1":
            tambah_transaksi(transaksi, "pemasukan")
        elif pilihan == "2":
            tambah_transaksi(transaksi, "pengeluaran")
        elif pilihan == "3":
            tampilkan_dan_filter(transaksi)
        elif pilihan == "4":
            tampilkan_laporan_bulanan(transaksi)
        elif pilihan == "5":
            menu_ekspor(transaksi)
        elif pilihan == "0":
            print("Terima kasih. Program selesai.")
            break
        else:
            print("Pilihan tidak valid.")


if __name__ == "__main__":
    main()
