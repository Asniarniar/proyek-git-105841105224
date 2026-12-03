# kalkulator.py - Kalkulator interaktif


def tambah(a, b):
    return a + b


def kurang(a, b):
    return a - b


def kali(a, b):
    return a * b


def bagi(a, b):
    if b == 0:
        return "Error: pembagian dengan nol"
    return round(a / b, 2)


def baca_angka(pesan):
    while True:
        try:
            return float(input(pesan))
        except ValueError:
            print("Input harus berupa angka, coba lagi.")


def tampilkan_menu():
    print("=== KALKULATOR INTERAKTIF ===")
    print("1. Tambah dan kurang")
    print("2. Kali dan bagi")
    print("0. Keluar")


def operasi_tambah_kurang():
    a = baca_angka("Angka pertama: ")
    b = baca_angka("Angka kedua: ")
    print(f"{a} + {b} = {tambah(a, b)}")
    print(f"{a} - {b} = {kurang(a, b)}")


def operasi_kali_bagi():
    a = baca_angka("Angka pertama: ")
    b = baca_angka("Angka kedua: ")
    print(f"{a} x {b} = {kali(a, b)}")
    print(f"{a} : {b} = {bagi(a, b)}")


def main():
    while True:
        tampilkan_menu()
        pilihan = input("Pilih menu: ").strip()
        if pilihan == "0":
            print("Sampai jumpa!")
            break
        elif pilihan == "1":
            operasi_tambah_kurang()
        elif pilihan == "2":
            operasi_kali_bagi()
        else:
            print("Pilihan tidak dikenal.")


if __name__ == "__main__":
    main()
