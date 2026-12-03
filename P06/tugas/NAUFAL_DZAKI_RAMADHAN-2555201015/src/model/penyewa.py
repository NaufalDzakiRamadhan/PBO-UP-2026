
"""Model domain: petani yang menyewa alat dari UPJA."""

from src.model.alamat import Alamat


class Penyewa:
    """Identitas seorang petani yang menyewa alat dari UPJA."""

    def __init__(
        self,
        nik: str,
        nama: str,
        desa: str,
        telepon: str = "-",
        alamat: Alamat | None = None,
    ) -> None:
        self._nik = nik
        self._nama = nama
        self._desa = desa
        self._telepon = telepon
        self._alamat = alamat or Alamat(
            desa=desa,
            kecamatan="-",
            kabupaten="-",
        )

    @property
    def alamat(self) -> Alamat:
        """Mengembalikan objek alamat milik penyewa."""
        return self._alamat

    def identitas(self) -> str:
        """Mengembalikan baris identitas singkat untuk nota sewa."""
        return f"{self._nama} ({self._nik}) — Desa {self._desa}"

    def kontak(self) -> str:
        """Mengembalikan keterangan cara menghubungi penyewa."""
        if self._telepon == "-":
            return f"{self._nama} belum mencantumkan nomor telepon"
        return f"{self._nama} dapat dihubungi di {self._telepon}"
