"""
Program Aplikasi Kasir & Antrean Laundry Kiloan (Topik 7)
Kelompok 7 - Dibuat dengan Python 3
"""

# Daftar paket layanan: [nama_paket, tarif_per_kg]
daftar_paket = [
    ["Reguler", 7000],
    ["Kilat", 12000]
]

# Menyimpan daftar pesanan yang masuk (list di dalam list / data transaksi)
antrean_pesanan = []
biaya_antar_jemput = 5000

jumlah_pelanggan = int(input("Masukkan jumlah maksimal pelanggan dalam antrean: "))

for urutan in range(1, jumlah_pelanggan + 1):
    print("\n--- Antrean ke-", urutan, "---", sep="")
    nama_pelanggan = input("Nama pelanggan (atau ketik 'selesai' untuk berhenti): ")

    # Menggunakan operator keanggotaan ('in') dan break
    if nama_pelanggan.lower() in ["selesai", "stop"]:
        print("Input pesanan dihentikan lebih awal.")
        break

    berat_kg = float(input("Masukkan berat cucian (kg, contoh 3.5): "))

    # Menampilkan daftar layanan dengan for dan enumerate()
    print("Pilih layanan:")
    for idx, paket in enumerate(daftar_paket, start=1):
        print(f"{idx}. {paket[0]} - Rp{paket[1]}/kg")

    pilihan_layanan = int(input("Masukkan nomor layanan (1/2): "))

    status_member_input = input("Apakah member aktif? (ya/tidak): ").lower()
    is_member = True if status_member_input == "ya" else False

    opsi_antar_jemput = input("Pakai layanan antar-jemput? (ya/tidak): ").lower()
    pakai_antar_jemput = True if opsi_antar_jemput == "ya" else False

    if pilihan_layanan == 1:
        nama_layanan = daftar_paket[0][0]
        tarif = daftar_paket[0][1]
        estimasi_hari = 3
    elif pilihan_layanan == 2:
        nama_layanan = daftar_paket[1][0]
        tarif = daftar_paket[1][1]
        estimasi_hari = 1
    else:
        print("Pilihan layanan tidak valid, otomatis dipilih Reguler.")
        nama_layanan = daftar_paket[0][0]
        tarif = daftar_paket[0][1]
        estimasi_hari = 3

    subtotal = berat_kg * tarif

    potongan = 0.0
    if berat_kg >= 10 or is_member:
        potongan = subtotal * 0.10

    total_bayar = subtotal - potongan

    biaya_kirim = 0
    if pakai_antar_jemput:
        biaya_kirim = biaya_antar_jemput
        total_bayar += biaya_kirim

    data_pesanan = [nama_pelanggan, berat_kg, nama_layanan, total_bayar, estimasi_hari]
    antrean_pesanan.append(data_pesanan)

    print("STRUK PESANAN", nama_pelanggan, sep=" - ", end="\n")
    print("Layanan: {} ({} kg) | Estimasi: {} hari | Total: Rp{:.0f}".format(
        nama_layanan, berat_kg, estimasi_hari, total_bayar
    ))
print("\n=== REKAP ANTREAN LAUNDY ===")
antrean_pesanan.sort()

for no, item in enumerate(antrean_pesanan, start=1):
    print("{}. {} | {} kg | {} | Rp{:.0f} | {} hari".format(
        no, item[0], item[1], item[2], item[3], item[4]
    ))