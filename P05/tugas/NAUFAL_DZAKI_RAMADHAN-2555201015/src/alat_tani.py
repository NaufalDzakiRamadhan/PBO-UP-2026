
"""Modul pengelolaan data alat tani."""

from __future__ import annotations

from typing import Final


class AlatTani:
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
        tarif_harian: int,
    ) -> None:
        """Membuat objek alat tani setelah memvalidasi datanya."""
        if not isinstance(kode, str) or not kode.strip():
            raise ValueError("Kode alat tidak boleh kosong.")

        if not isinstance(nama, str) or not nama.strip():
            raise ValueError("Nama alat tidak boleh kosong.")

        if not self.tarif_wajar(tarif_harian):
            raise ValueError("Tarif alat tidak wajar.")

        self._kode = kode.strip()
        self._nama = nama.strip()
        self._tarif_per_hari = tarif_harian

        AlatTani._jumlah_terdaftar += 1

    @property
    def kode(self) -> str:
        """Mengembalikan kode alat."""
        return self._kode

    @property
    def nama(self) -> str:
        """Mengembalikan nama alat."""
        return self._nama

    @property
    def tarif_harian(self) -> int:
        """Mengembalikan tarif sewa harian."""
        return self._tarif_per_hari

    @tarif_harian.setter
    def tarif_harian(self, nilai: int) -> None:
        """Mengubah tarif setelah memvalidasi nilainya."""
        if not self.tarif_wajar(nilai):
            raise ValueError("Tarif alat tidak wajar.")

        self._tarif_per_hari = nilai

    @classmethod
    def dari_baris_csv(cls, baris: str) -> AlatTani:
        """Membuat objek dari satu baris data CSV."""
        bagian = baris.strip().split(cls.PEMISAH_BARIS)

        if len(bagian) != cls.JUMLAH_KOLOM_CSV:
            raise ValueError("Format data alat tidak sesuai.")

        kode, nama, tarif = bagian

        try:
            tarif_harian = int(tarif.strip())
        except ValueError as error:
            raise ValueError("Tarif harus berupa bilangan bulat.") from error

        return cls(kode.strip(), nama.strip(), tarif_harian)

    @classmethod
    def jumlah_terdaftar(cls) -> int:
        """Mengembalikan jumlah alat yang telah terdaftar."""
        return cls._jumlah_terdaftar

    @staticmethod
    def tarif_wajar(tarif: int) -> bool:
        """Memeriksa apakah tarif berada dalam batas yang ditentukan."""
        return (
            isinstance(tarif, int)
            and not isinstance(tarif, bool)
            and AlatTani.TARIF_MINIMUM
            <= tarif
            <= AlatTani.TARIF_MAKSIMUM
        )

    @staticmethod
    def format_rupiah(nominal: int) -> str:
        """Mengubah angka menjadi format mata uang rupiah."""
        return f"Rp{nominal:,}".replace(",", ".")

    def hitung_denda(self, hari_terlambat: int) -> int:
        """Menghitung denda berdasarkan jumlah hari keterlambatan."""
        if (
            not isinstance(hari_terlambat, int)
            or isinstance(hari_terlambat, bool)
            or hari_terlambat < 0
        ):
            raise ValueError("Hari keterlambatan tidak boleh negatif.")

        denda_per_hari = (
            self._tarif_per_hari * self.PERSEN_DENDA_HARIAN
        )

        return int(denda_per_hari * hari_terlambat)

    def __str__(self) -> str:
        """Menghasilkan informasi alat dalam bentuk teks."""
        return (
            f"[{self._kode}] {self._nama} — "
            f"{self.format_rupiah(self._tarif_per_hari)}/hari"
        )
