
"""Modul pengelolaan transaksi penyewaan."""

from collections.abc import Iterator
from contextlib import contextmanager

from src.model.galat import (
    AlatSudahAdaDalamSewa,
    DataTidakValid,
    HariTidakValid,
    TransaksiTerkunci,
)
from src.model.sewaan import Sewaan
from src.model.status_sewa import StatusSewa


class Sewa:
    """Merepresentasikan transaksi penyewaan."""

    def __init__(self, kode_sewa: str) -> None:
        if not kode_sewa.strip():
            raise DataTidakValid("Kode sewa tidak boleh kosong")

        self._kode_sewa = kode_sewa
        self._status = StatusSewa.DIPESAN
        self._daftar_alat: list[tuple[Sewaan, int]] = []

    @property
    def kode_sewa(self) -> str:
        return self._kode_sewa

    @property
    def status(self) -> StatusSewa:
        return self._status

    @property
    def daftar_alat(self) -> list[tuple[Sewaan, int]]:
        return list(self._daftar_alat)

    def ubah_status(self, status: StatusSewa) -> None:
        """Mengubah status transaksi penyewaan."""
        if not isinstance(status, StatusSewa):
            raise TypeError("Status sewa tidak valid")

        if not self._status.boleh_diubah():
            raise TransaksiTerkunci(
                "Transaksi tidak dapat diubah lagi"
            )

        self._status = status

    def tambah_alat(
        self,
        alat: Sewaan,
        jumlah_hari: int,
    ) -> None:
        """Menambahkan objek sewaan ke transaksi."""
        if not self._status.boleh_diubah():
            raise TransaksiTerkunci(
                "Alat tidak dapat ditambahkan pada transaksi ini"
            )

        if not isinstance(alat, Sewaan):
            raise TypeError("Objek tidak memenuhi kontrak Sewaan")

        if jumlah_hari < 1:
            raise HariTidakValid("Jumlah hari minimal 1 hari")

        for alat_tersimpan, _ in self._daftar_alat:
            if alat_tersimpan.kode == alat.kode:
                raise AlatSudahAdaDalamSewa(
                    f"Alat dengan kode {alat.kode} sudah ada dalam sewa"
                )

        self._daftar_alat.append((alat, jumlah_hari))

    @contextmanager
    def transaksi(self) -> Iterator[None]:
        """Mengembalikan daftar alat ke kondisi awal jika terjadi galat."""
        daftar_awal = list(self._daftar_alat)

        try:
            yield
        except Exception:
            self._daftar_alat = daftar_awal
            raise

    def total_biaya(self) -> int:
        """Menghitung total biaya seluruh objek sewaan."""
        return sum(
            alat.biaya_sewa(jumlah_hari)
            for alat, jumlah_hari in self._daftar_alat
        )
