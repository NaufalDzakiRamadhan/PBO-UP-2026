
"""Program utama praktikum PBO P05."""

from src.alat_tani import AlatTani
from src.model.alamat import Alamat
from src.model.penyewa import Penyewa
from src.model.sewa import Sewa


def main() -> None:
    """Menjalankan demonstrasi relasi antar kelas P05."""

    print("=== PRAKTIKUM PBO P05 ===")

    # Membuat data penyewa dan alamat.
    alamat = Alamat(
        "Padang Laweh",
        "Koto Baru",
        "Dharmasraya",
    )
    penyewa = Penyewa(
        "123456789",
        "Budi",
        "Padang Laweh",
        alamat=alamat,
    )

    print("\n1. Data penyewa")
    print(penyewa.identitas())
    print(penyewa.alamat.lengkap())

    # Membuat alat tani.
    traktor = AlatTani(
        "TR-01",
        "Traktor Roda Dua Kubota",
        150_000,
    )

    print("\n2. Data alat tani")
    print(traktor)

    # Membuat transaksi penyewaan.
    sewa = Sewa("SW-001", penyewa)
    sewa.tambah_alat(traktor, 3)

    print("\n3. Nota sebelum perubahan tarif")
    print(sewa.nota())

    # Mengubah tarif alat setelah transaksi dibuat.
    traktor.tarif_harian = 200_000

    print("\n4. Nota setelah perubahan tarif alat")
    print(sewa.nota())

    print("\n5. Perbandingan tarif")
    print(
        "Tarif alat sekarang:",
        AlatTani.format_rupiah(traktor.tarif_harian),
    )
    print(
        "Total nota tetap:",
        AlatTani.format_rupiah(sewa.total()),
    )


if __name__ == "__main__":
    main()
