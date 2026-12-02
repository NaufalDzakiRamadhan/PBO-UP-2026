
from src.model.alamat import Alamat
from src.model.alat_tani import AlatTani
from src.model.penyewa import Penyewa


def main() -> None:
    print("--- Percobaan menembus penjagaan ---")

    alat = AlatTani(
        "TR-01",
        "Traktor Roda Dua Kubota",
        150000,
    )

    for tarif in (0, -5000):
        try:
            alat.tarif_harian = tarif
        except ValueError as error:
            print(f"Ditolak (tarif {'nol' if tarif == 0 else 'minus'}): {error}")

    print(f"Tarif tetap utuh: {alat}")

    print("\n--- Data penyewa ---")
    alamat = Alamat("Suka Maju", "Padang Luas", "Bangkinang")
    penyewa = Penyewa(
        "Budi",
        "1234567890123456",
        "081234567890",
        alamat,
    )
    print(penyewa)


if __name__ == "__main__":
    main()
