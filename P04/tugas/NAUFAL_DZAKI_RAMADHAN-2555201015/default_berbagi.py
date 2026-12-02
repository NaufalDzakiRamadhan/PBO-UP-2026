
"""Contoh perbaikan mutable default argument.

Setiap objek Penyewa memiliki riwayat sewa masing-masing.
"""


class Penyewa:
    """Menyimpan nama dan riwayat penyewaan alat."""

    def __init__(
        self,
        nama: str,
        riwayat: list[str] | None = None,
    ) -> None:
        self._nama = nama
        self._riwayat = riwayat if riwayat is not None else []

    def sewa(self, kode_alat: str) -> None:
        """Menambahkan kode alat ke riwayat penyewaan."""
        self._riwayat.append(kode_alat)

    def laporan(self) -> str:
        """Menampilkan laporan riwayat penyewaan."""
        return f"{self._nama}: {self._riwayat}"


def main() -> None:
    """Menjalankan contoh perbaikan."""
    budi = Penyewa("Budi")
    siti = Penyewa("Siti")

    budi.sewa("TR-01")
    budi.sewa("PA-01")

    print(budi.laporan())
    print(siti.laporan())
    print("Daftar yang sama?", budi._riwayat is siti._riwayat)


if __name__ == "__main__":
    main()
