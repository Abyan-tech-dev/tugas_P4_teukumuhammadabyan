print("- Perhitungan Durasi Proyek -")

X = int(input("Masukkan jumlah hari : "))

Tahun = X // 365
SisaHari = X % 365

Bulan = SisaHari // 30
Hari = SisaHari % 30

print("\nHasil konversi :")
print("Tahun :", Tahun)
print("Bulan :", Bulan)
print("Hari  :", Hari)