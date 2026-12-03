
"""Program utama praktikum PBO P06."""

from src.alat_tani import AlatTani
from src.pengelola_alat import PengelolaAlat
from src.traktor import Traktor
from src.pompa_air import PompaAir
from src.perontok import Perontok


def main() -> None:
    """Menjalankan program pewarisan alat tani."""
    pengelola = PengelolaAlat()

    print("=== SISTEM PENYEWAAN ALAT TANI ===")
    print(
        "Sebelum pendataan, alat terdaftar:",
        AlatTani.jumlah_terdaftar(),
    )

    data_alat: list[AlatTani] = [
        Traktor("TR-01", "Traktor Roda Dua Kubota", 150000, 8),
        PompaAir("PA-01", "Pompa Air 3 Inci", 75000, 600),
        Perontok("PR-01", "Mesin Perontok Padi", 200000),
    ]

    for alat in data_alat:
        pengelola.tambah_alat(alat)
        print(alat)

    print(
        "\nSesudah pendataan, alat terdaftar:",
        AlatTani.jumlah_terdaftar(),
    )

    print("\n=== PERHITUNGAN BIAYA SEWA ===")

    for alat in data_alat:
        biaya = alat.biaya_sewa(3)
        print(f"{alat.nama}: Rp{biaya:,} untuk 3 hari")

    print("\n=== PENGUJIAN MINIMUM SEWA PERONTOK ===")

    perontok = data_alat[2]
    print("Biaya sewa perontok selama 1 hari:")
    print(f"Rp{perontok.biaya_sewa(1):,}")

    print("\n=== PEMERIKSAAN TARIF ===")

    daftar_tarif = [5000, 150000, 6000000]

    for tarif in daftar_tarif:
        status = "wajar" if AlatTani.tarif_wajar(tarif) else "ditolak"
        nominal = AlatTani.format_rupiah(tarif)
        print(f"{nominal:>15} -> {status}")


if __name__ == "__main__":
    main()
