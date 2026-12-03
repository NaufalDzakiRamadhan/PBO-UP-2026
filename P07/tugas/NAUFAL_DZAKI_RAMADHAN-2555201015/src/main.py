
from src.model.daftar_harga import DaftarHarga
from src.model.perontok import Perontok
from src.model.pompa_air import PompaAir
from src.model.traktor import Traktor
from src.ui.perintah_konsol import jalankan_menu


def main() -> None:
    """Menjalankan aplikasi penyewaan alat tani UD Barokah."""
    daftar_alat = [
        Traktor("TR-01", "Traktor Roda Dua Kubota", 150000, 8),
        PompaAir("PA-01", "Pompa Air 3 Inci", 75000, 600),
        Perontok("PR-01", "Mesin Perontok Padi", 200000),
    ]

    daftar = DaftarHarga(daftar_alat)
    jalankan_menu(daftar)


if __name__ == "__main__":
    main()
