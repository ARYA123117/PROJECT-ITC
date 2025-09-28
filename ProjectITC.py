# Sistem Antrian Sederhana

antrian = []
def tambah_antrian():
    nama = input("Masukkan nama pelanggan: ").strip()
    if nama:  # Pastikan input tidak kosong
        antrian.append(nama)
        print(f"{nama} telah ditambahkan ke antrian.")
    else:
        print("Nama tidak boleh kosong!")
def hapus_antrian():
    if not antrian:
        print("Antrian kosong! Tidak ada yang bisa dihapus.")
    else:
        nama_dihapus = antrian.pop(0)  # Hapus elemen pertama (FIFO)
        print(f"{nama_dihapus} telah dilayani dan dihapus dari antrian.")

def tampilkan_antrian():
    """Fungsi untuk menampilkan daftar antrian saat ini"""
    if not antrian:
        print("Antrian saat ini kosong.")
    else:
        print("\nDaftar Antrian:")
        for i, nama in enumerate(antrian, start=1):
            print(f"{i}. {nama}")
        print()

print("Selamat Datang Di Antrian Pelanggan KFC by Arya")
while True:
    print("Menu:")
    print("1. Tambah Antrian")
    print("2. Hapus Antrian (Layani Pelanggan Pertama)")
    print("3. Tampilkan Antrian")
    print("4. Keluar")
    
    pilihan = input("Pilih menu (1-4): ").strip()
    
    if pilihan == '1':
        tambah_antrian()
    elif pilihan == '2':
        hapus_antrian()
    elif pilihan == '3':
        tampilkan_antrian()
    elif pilihan == '4':
        print("Terima kasih telah menggunakan Sistem Antrian!")
        break
    else:
        print("Pilihan tidak valid! Silakan pilih 1-4.")