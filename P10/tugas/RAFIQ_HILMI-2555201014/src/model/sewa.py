
"""Model untuk mengatur transaksi penyewaan."""

from collections.abc import Iterator
from contextlib import contextmanager

from src.model.galat import (
    AlatSudahAdaDalamSewa,
    BatasAlatTerlampaui,
    TransaksiTerkunci,
)
from src.model.sewaan import Sewaan
from src.model.status_sewa import StatusSewa


class Sewa:
    """Mengelola alat yang masuk dalam suatu transaksi penyewaan."""

    BATAS_ALAT = 10

    def __init__(
        self,
        kode: str,
        status: StatusSewa = StatusSewa.DIPESAN,
    ) -> None:
        self._kode = kode
        self._status = status
        self._alat: list[Sewaan] = []

    @property
    def status(self) -> StatusSewa:
        """Mengembalikan status penyewaan."""
        return self._status

    def ubah_status(self, status: StatusSewa) -> None:
        """Mengubah status jika transaksi belum terkunci."""
        if not self._status.boleh_diubah():
            raise TransaksiTerkunci(
                "Status transaksi yang sudah selesai atau batal tidak dapat diubah."
            )

        self._status = status

    def tambah_alat(self, alat: Sewaan) -> None:
        """Menambahkan alat sesuai aturan transaksi."""
        if not self._status.boleh_diubah():
            raise TransaksiTerkunci(
                "Penyewaan yang sudah selesai atau batal tidak dapat diubah."
            )

        if any(item.kode == alat.kode for item in self._alat):
            raise AlatSudahAdaDalamSewa(
                f"Alat dengan kode {alat.kode} sudah ada dalam transaksi ini."
            )

        if len(self._alat) >= self.BATAS_ALAT:
            raise BatasAlatTerlampaui(
                f"Satu transaksi paling banyak {self.BATAS_ALAT} alat."
            )

        self._alat.append(alat)

    def jumlah_alat(self) -> int:
        """Mengembalikan jumlah alat dalam transaksi."""
        return len(self._alat)

    @contextmanager
    def transaksi(self) -> Iterator[Sewa]:
        """Mengembalikan kondisi transaksi jika terjadi kesalahan."""
        alat_sebelum = self._alat.copy()
        status_sebelum = self._status

        try:
            yield self
        except Exception:
            self._alat = alat_sebelum
            self._status = status_sebelum
            raise
