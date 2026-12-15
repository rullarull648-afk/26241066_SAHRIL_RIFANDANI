nama = input("Masukkan nama: ").strip()
nim = input("Masukkan NIM: ").strip()
print("======= MANIPULASI STRING =======")
print("Nama Kapital:", nama.upper())
print("Nama Title :", nama.title())
print("Panjang Nama:", len(nama))
print("Huruf Awal :", nama[0])
print("Huruf Akhir :", nama[-1])
print("Awal NIM    :", nim[:2])
print("Akhir NIM   :", nim[-2:])

print("NIM Diulang :", nim * 2)

print("=================================")