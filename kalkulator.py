# kalkulator.py - Kalkulator interaktif


def tambah(a, b):
    return a + b


def kurang(a, b):
    return a - b


def tampilkan_menu():
    print("=== KALKULATOR INTERAKTIF ===")
    print("1. Tambah dan kurang")
    print("2. Kali dan bagi")
    print("0. Keluar")


def operasi_tambah_kurang():
    a = float(input("Angka pertama: "))
    b = float(input("Angka kedua: "))
    print(f"{a} + {b} = {tambah(a, b)}")
    print(f"{a} - {b} = {kurang(a, b)}")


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
            print("Fitur belum tersedia.")
        else:
            print("Pilihan tidak dikenal.")


if __name__ == "__main__":
    main()
