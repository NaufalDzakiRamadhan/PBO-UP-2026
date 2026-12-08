
"""Modul pengelolaan data alat tani."""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Final

from src.model.galat import (
    BarisPendataanRusak,
    DataTidakValid,
    HariTidakValid,
    TarifTidakValid,
)


class AlatTani(ABC):
    """Merepresentasikan alat pertanian yang dapat disewakan."""

    TARIF_MINIMUM: Final[int] = 10_000
    TARIF_MAKSIMUM: Final[int] = 5_000_000
    PERSEN_DENDA_HARIAN: Final[float] = 0.05
    PEMISAH_BARIS: Final[str] = "|"
    JUMLAH_KOLOM_CSV: Final[int] = 3

    _jumlah_terdaftar: int = 0

    def __init__(
        self,
        kode: str,
        nama: str,
        tarif_per_hari: int,
    ) -> None:
        if not kode.strip():
            raise DataTidakValid("Kode alat tidak boleh kosong")
        if not nama.strip():
            raise DataTidakValid("Nama alat tidak boleh kosong")
        if not self.tarif_wajar(tarif_per_hari):
            raise TarifTidakValid("Tarif alat tidak wajar")

        self._kode = kode
        self._nama = nama
        self._tarif_per_hari = tarif_per_hari
        AlatTani._jumlah_terdaftar += 1

    @property
    def kode(self) -> str:
        return self._kode

    @property
    def nama(self) -> str:
        return self._nama

    @property
    def tarif_harian(self) -> int:
        return self._tarif_per_hari

    @classmethod
    def dari_baris_csv(cls, baris: str) -> AlatTani:
        bagian = baris.strip().split(cls.PEMISAH_BARIS)

        if len(bagian) != cls.JUMLAH_KOLOM_CSV:
            raise BarisPendataanRusak("Format CSV tidak sesuai")

        kode, nama, tarif = bagian

        try:
            nilai_tarif = int(tarif)
        except ValueError as penyebab:
            raise BarisPendataanRusak(
                "Tarif pada baris CSV bukan angka"
            ) from penyebab

        return cls(kode, nama, nilai_tarif)

    @classmethod
    def jumlah_terdaftar(cls) -> int:
        return AlatTani._jumlah_terdaftar

    @staticmethod
    def tarif_wajar(tarif: int) -> bool:
        return (
            AlatTani.TARIF_MINIMUM
            <= tarif
            <= AlatTani.TARIF_MAKSIMUM
        )

    @staticmethod
    def format_rupiah(nominal: int) -> str:
        return f"Rp{nominal:,.0f}".replace(",", ".")

    @staticmethod
    def baca_rupiah(teks: str) -> int:
        """Mengubah tulisan rupiah menjadi bilangan bulat."""
        bersih = (
            teks.strip()
            .replace("Rp", "")
            .replace(".", "")
            .replace(" ", "")
        )

        try:
            nominal = int(bersih)
        except ValueError as penyebab:
            raise TarifTidakValid(
                f"Format nominal rupiah tidak valid: {teks}"
            ) from penyebab

        return nominal

    def hari_ditagih(self, jumlah_hari: int) -> int:
        if jumlah_hari < 1:
            raise HariTidakValid(
                "Jumlah hari sewa minimal 1 hari"
            )
        return jumlah_hari

    @abstractmethod
    def biaya_tambahan(self, jumlah_hari: int) -> int:
        raise NotImplementedError

    @abstractmethod
    def syarat_pemakaian(self) -> str:
        raise NotImplementedError

    def biaya_sewa(self, jumlah_hari: int) -> int:
        hari = self.hari_ditagih(jumlah_hari)
        return (
            self._tarif_per_hari * hari
            + self.biaya_tambahan(hari)
        )

    def hitung_denda(self, hari_terlambat: int) -> int:
        if hari_terlambat < 0:
            raise HariTidakValid(
                "Hari terlambat tidak boleh negatif"
            )

        denda_per_hari = (
            self._tarif_per_hari * self.PERSEN_DENDA_HARIAN
        )
        return int(denda_per_hari * hari_terlambat)

    def keterangan(self) -> str:
        """Mengembalikan keterangan alat tani."""
        return str(self)

    def __str__(self) -> str:
        return (
            f"[{self._kode}] {self._nama} - "
            f"{self.format_rupiah(self._tarif_per_hari)}/hari"
        )
