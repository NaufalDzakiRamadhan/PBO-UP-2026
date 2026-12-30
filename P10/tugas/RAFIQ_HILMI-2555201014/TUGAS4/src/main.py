
"""Program utama untuk memperagakan penggunaan kelas Kios."""

from src.model.galat import KesalahanKiosError
from src.model.kios import Kios
from src.model.pesan_galat import terjemahkan_galat


def main() -> None:
    """Menjalankan contoh penggunaan dan penanganan galat Kios."""
    produk = Kios("P001", "Pupuk Organik", 10, 10000, 12000)

    print("=== PROGRAM KIOS ===")
    print("Daftar produk:")
    print(produk.format_daftar())

    print("\nMengurangi stok sebanyak 2:")
    produk.kurangi_stok(2)
    print("Stok sekarang:", produk.stok)

    print("\nMencoba mengurangi stok melebihi jumlah tersedia:")
    try:
        produk.kurangi_stok(100)
    except KesalahanKiosError as galat:
        print(terjemahkan_galat(galat))

    print("Stok setelah percobaan:", produk.stok)


if __name__ == "__main__":
    main()
