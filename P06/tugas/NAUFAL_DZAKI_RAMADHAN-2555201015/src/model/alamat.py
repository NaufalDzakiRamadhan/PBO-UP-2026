
"""Model domain: alamat tempat tinggal penyewa."""


class Alamat:
    """Menyimpan informasi alamat seorang penyewa."""

    def __init__(
        self,
        desa: str,
        kecamatan: str,
        kabupaten: str,
    ) -> None:
        self._desa = desa
        self._kecamatan = kecamatan
        self._kabupaten = kabupaten

    def lengkap(self) -> str:
        """Mengembalikan alamat dalam bentuk lengkap."""
        return (
            f"Desa {self._desa}, "
            f"Kecamatan {self._kecamatan}, "
            f"Kabupaten {self._kabupaten}"
        )
