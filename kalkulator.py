# kalkulator.py - Kalkulator interaktif


def tampilkan_menu():
    print("=== KALKULATOR INTERAKTIF ===")
    print("1. Tambah dan kurang")
    print("2. Kali dan bagi")
    print("0. Keluar")


def main():
    while True:
        tampilkan_menu()
        pilihan = input("Pilih menu: ").strip()
        if pilihan == "0":
            print("Sampai jumpa!")
            break
        elif pilihan in ("1", "2"):
            print("Fitur belum tersedia.")
        else:
            print("Pilihan tidak dikenal.")


if __name__ == "__main__":
    main()
