def cetak_struk(nama_pelanggan, pesanan):
    print("\n========== STRUK PEMESANAN COFFEESHOP Skena ==========")
    print(f"Nama Pelanggan : {nama_pelanggan}")
    print("-----------------------------------------------")
    print("Pesanan Anda:")
    total_harga = 0
    for item, detail in pesanan.items():
        jumlah = detail['jumlah']
        harga = detail['harga']
        total = jumlah * harga
        total_harga += total
        print(f"- {item} x{jumlah} Rp{harga:,.2f} = Rp{total:,.2f}")
    print("-----------------------------------------------")
    print(f"Total Harga    : Rp{total_harga:,.2f}")
    print("===============================================")
    print("Terima kasih telah memesan di Coffee Shop Skena kami!\n")

def main():
    menu = {
        "Americano": 20000,
        "Cappuccino": 25000,
        "Latte": 30000,
        "Espresso": 15000,
        "Macha": 28000,
        "Tea": 10000,
        "Lemon Tea": 13000
    }

    print("Selamat datang di Coffee Shop! Skena")
    nama_pelanggan = input("Masukkan nama Anda: ")

    print("\nMenu:")
    for i, (item, harga) in enumerate(menu.items(), start=1):
        print(f"{i}. {item} - Rp{harga:,.2f}")

    pesanan = {}
    while True:
        pilihan = int(input("\nPilih menu: "))
        if 1 <= pilihan <= len(menu):
            nama_menu = list(menu.keys())[pilihan - 1]
            harga_menu = menu[nama_menu]
            jumlah = int(input(f"Masukkan jumlah {nama_menu}: "))

            if nama_menu in pesanan:
                pesanan[nama_menu]['jumlah'] += jumlah
            else:
                pesanan[nama_menu] = {'jumlah': jumlah, 'harga': harga_menu}
        else:
            print("Pilihan tidak valid!")

        lanjut = input("Apakah ingin memesan lagi? (y/n): ").lower()
        if lanjut != 'y':
            break

    cetak_struk(nama_pelanggan, pesanan)

if __name__ == "__main__":
    main()
