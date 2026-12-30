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
        tarif_per_hari: int,
    ) -> None:
        if not kode.strip():
            raise ValueError("Kode alat tidak boleh kosong")

        if not nama.strip():
            raise ValueError("Nama alat tidak boleh kosong")

        if not self.tarif_wajar(tarif_per_hari):
            raise ValueError("Tarif alat tidak wajar")

        self._kode = kode
        self._nama = nama
        self._tarif_per_hari = tarif_per_hari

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

    @classmethod
    def dari_baris_csv(cls, baris: str) -> AlatTani:
        """Membuat objek dari satu baris data CSV sederhana."""
        bagian = baris.strip().split(cls.PEMISAH_BARIS)

        if len(bagian) != cls.JUMLAH_KOLOM_CSV:
            raise ValueError("Format data alat tidak sesuai")

        kode, nama, tarif = bagian

        return cls(
            kode=kode.strip(),
            nama=nama.strip(),
            tarif_per_hari=int(tarif.strip()),
        )

    @classmethod
    def jumlah_terdaftar(cls) -> int:
        """Mengembalikan jumlah alat yang telah terdaftar."""
        return cls._jumlah_terdaftar

    @staticmethod
    def tarif_wajar(tarif: int) -> bool:
        """Memeriksa apakah tarif berada dalam batas yang ditentukan."""
        return (
            AlatTani.TARIF_MINIMUM
            <= tarif
            <= AlatTani.TARIF_MAKSIMUM
        )

    @staticmethod
    def format_rupiah(nominal: int) -> str:
        """Mengubah angka menjadi format mata uang rupiah."""
        return f"Rp{nominal:,.0f}".replace(",", ".")

    def biaya_sewa(self, jumlah_hari: int) -> int:
        """Menghitung biaya sewa dasar berdasarkan jumlah hari."""
        if jumlah_hari < 1:
            raise ValueError("Jumlah hari sewa minimal 1 hari")

        return self._tarif_per_hari * jumlah_hari

    def hitung_denda(self, hari_terlambat: int) -> int:
        """Menghitung denda berdasarkan jumlah hari keterlambatan."""
        if hari_terlambat < 0:
            raise ValueError("Hari keterlambatan tidak boleh negatif")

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

    def __repr__(self) -> str:
        """Menghasilkan representasi objek yang jelas."""
        nama_kelas = type(self).__name__

        return (
            f"{nama_kelas}("
            f"kode={self._kode!r}, "
            f"nama={self._nama!r}, "
            f"tarif_per_hari={self._tarif_per_hari!r}"
            f")"
        )

    def __eq__(self, other: object) -> bool:
        """Membandingkan alat berdasarkan kode uniknya."""
        if not isinstance(other, AlatTani):
            return NotImplemented

        return self._kode == other._kode

    def __hash__(self) -> int:
        """Menghasilkan hash berdasarkan kode unik alat."""
        return hash(self._kode)
