"""Modul status transaksi penyewaan."""

from enum import Enum


class StatusSewa(Enum):
    """Status yang dimiliki oleh transaksi penyewaan."""

    DIPESAN = "dipesan"
    BERJALAN = "berjalan"
    SELESAI = "selesai"
    BATAL = "batal"

    def boleh_diubah(self) -> bool:
        """Memeriksa apakah transaksi masih boleh diubah."""
        return self in (
            StatusSewa.DIPESAN,
            StatusSewa.BERJALAN,
        )
