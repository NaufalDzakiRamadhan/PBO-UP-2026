"""Modul pengelolaan kios produk UMKM."""
from __future__ import annotations

from typing import Final


class Kios:
    """Merepresentasikan produk yang dijual oleh kios UMKM."""

    MARGIN_MINIMUM: Final[float] = 0.10
    HARGA_MAKSIMUM: Final[int] = 100_000_000
    STOK_MINIMUM: Final[int] = 0
    PEMISAH_DATA: Final[str] = "|"
    JUMLAH_KOLOM_DATA: Final[int] = 4

    _jumlah_produk: int = 0

    def __init__(
        self,
        nama_produk: str,
        harga_modal: int,
        harga_jual: int,
        stok: int,
    ) -> None:
        if not nama_produk.strip():
            raise ValueError("Nama produk tidak boleh kosong")
        if harga_modal <= 0:
            raise ValueError("Harga modal harus lebih dari nol")
        if stok < self.STOK_MINIMUM:
            raise ValueError("Stok tidak boleh negatif")
        if not self.harga_jual_wajar(harga_modal, harga_jual):
            raise ValueError("Harga jual tidak memenuhi batas kewajaran")

        self._nama_produk = nama_produk.strip()
        self._harga_modal = harga_modal
        self._harga_jual = harga_jual
        self._stok = stok

        Kios._jumlah_produk += 1

    @classmethod
    def dari_baris(cls, baris: str) -> Kios:
        """Membuat produk dari baris data yang dipisahkan tanda |."""
        bagian = baris.strip().split(cls.PEMISAH_DATA)
        if len(bagian) != cls.JUMLAH_KOLOM_DATA:
            raise ValueError("Data harus berisi empat kolom")

        nama, modal, jual, stok = bagian
        return cls(
            nama_produk=nama.strip(),
            harga_modal=int(modal.strip()),
            harga_jual=int(jual.strip()),
            stok=int(stok.strip()),
        )

    @classmethod
    def jumlah_produk(cls) -> int:
        """Mengembalikan jumlah produk yang berhasil didaftarkan."""
        return cls._jumlah_produk

    @staticmethod
    def harga_jual_wajar(harga_modal: int, harga_jual: int) -> bool:
        """Memeriksa harga jual berdasarkan margin minimum kios."""
        if harga_modal <= 0 or harga_jual <= 0:
            return False
        batas_minimum = harga_modal * (1 + Kios.MARGIN_MINIMUM)
        return (
            harga_jual >= batas_minimum
            and harga_jual <= Kios.HARGA_MAKSIMUM
        )

    @staticmethod
    def format_daftar(daftar: list[Kios]) -> str:
        """Menyajikan daftar produk dengan kolom yang sejajar."""
        kepala = f"{'PRODUK':<20} {'MODAL':>12} {'JUAL':>12} {'STOK':>8}"
        baris = [
            f"{item._nama_produk:<20} "
            f"{item._harga_modal:>12,} "
            f"{item._harga_jual:>12,} "
            f"{item._stok:>8}"
            for item in daftar
        ]
        return "\n".join([kepala, *baris])
