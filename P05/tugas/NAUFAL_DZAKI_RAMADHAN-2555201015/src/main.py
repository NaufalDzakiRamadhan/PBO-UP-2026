
"""Program utama praktikum PBO P04."""

from src.alat_tani import AlatTani
from src.pengelola_alat import PengelolaAlat


def main() -> None:
    """Menjalankan program pendataan alat tani."""
    pengelola = PengelolaAlat()

    print("Sebelum pendataan, alat terdaftar:", AlatTani.jumlah_terdaftar())

    data_alat = [
        "TR-01|Traktor Roda Dua Kubota|150000",
        "PA-01|Pompa Air 3 Inci|75000",
        "SP-01|Sprayer Elektrik|125000",
        "C-01|Cangkul Besi|25000",
    ]

    for baris in data_alat:
        alat = AlatTani.dari_baris_csv(baris)
        pengelola.tambah_alat(alat)
        print(" ", alat)

    print("Sesudah pendataan, alat terdaftar:", AlatTani.jumlah_terdaftar())

    print("\n--- Memeriksa tarif tanpa membuat objek ---")

    daftar_tarif = [5000, 150000, 6000000]

    for tarif in daftar_tarif:
        status = "wajar" if AlatTani.tarif_wajar(tarif) else "ditolak"
        nominal = AlatTani.format_rupiah(tarif)
        print(f"{nominal:>15}  →  {status}")


if __name__ == "__main__":
    main()
