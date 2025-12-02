nama = input("Nama Siswa: ")

try:
    nilai = float(input("Nilai Angka (0-100): "))
except ValueError:
    nilai = 0.0

if nilai >= 80:
    nilai_huruf = "A"
elif nilai >= 70:
    nilai_huruf = "B"
elif nilai >= 60:
    nilai_huruf = "C"
elif nilai >= 50:
    nilai_huruf = "D"
else:
    # Semua nilai di bawah 50
    nilai_huruf = "E"

print("-" * 25)
print(f"Hasil untuk {nama}:")
print(f"Grade: *{nilai_huruf}*")
print("-" * 25)