
"""Model produk untuk kios hasil pertanian."""

from __future__ import annotations

from collections.abc import Iterator
from contextlib import contextmanager
from typing import Final

from src.model.galat_kios import (
    BarisPendataanKiosTidakValid,
    DataKiosTidakValid,
    HargaProdukTidakValid,
    KodeProdukTidakValid,
    StokProdukTidakValid,
)


class Kios:
    """Mewakili satu produk yang dijual oleh kios."""

    PEMISAH_BARIS: Final[str] = ";"
    JUMLAH_BAGIAN_CSV: Final[int] = 5
    MARGIN_MINIMUM: Final[int] = 10
    STOK_MINIMUM: Final[int] = 0

    _jumlah_terdaftar: int = 0

    def __init__(
        self,
        kode: str,
        nama: str,
        harga_modal: int,
        harga_jual: int,
        stok: int,
    ) -> None:
        kode_bersih, nama_bersih = self._validasi_identitas(kode, nama)
        self._validasi_angka(harga_modal, harga_jual, stok)

        self._kode = kode_bersih
        self._nama = nama_bersih
        self._harga_modal = harga_modal
        self._harga_jual = harga_jual
        self._stok = stok

        Kios._jumlah_terdaftar += 1

    @staticmethod
    def _validasi_identitas(kode: str, nama: str) -> tuple[str, str]:
        """Memvalidasi dan membersihkan kode serta nama produk."""
        if not isinstance(kode, str):
            raise KodeProdukTidakValid("Kode produk harus berupa teks.")
        if not isinstance(nama, str):
            raise KodeProdukTidakValid("Nama produk harus berupa teks.")

        kode_bersih = kode.strip()
        nama_bersih = nama.strip()

        if not kode_bersih:
            raise KodeProdukTidakValid("Kode produk tidak boleh kosong.")
        if not nama_bersih:
            raise KodeProdukTidakValid("Nama produk tidak boleh kosong.")

        return kode_bersih, nama_bersih

    @staticmethod
    def _validasi_angka(
        harga_modal: int,
        harga_jual: int,
        stok: int,
    ) -> None:
        """Memvalidasi tipe dan aturan nilai angka produk."""
        if not isinstance(harga_modal, int) or isinstance(harga_modal, bool):
            raise HargaProdukTidakValid("Harga modal harus berupa angka bulat.")
        if not isinstance(harga_jual, int) or isinstance(harga_jual, bool):
            raise HargaProdukTidakValid("Harga jual harus berupa angka bulat.")
        if not isinstance(stok, int) or isinstance(stok, bool):
            raise StokProdukTidakValid("Stok harus berupa angka bulat.")

        if harga_modal <= 0:
            raise HargaProdukTidakValid("Harga modal harus lebih dari 0.")
        if not Kios.harga_jual_wajar(harga_modal, harga_jual):
            raise HargaProdukTidakValid(
                f"Harga jual harus minimal memiliki margin "
                f"{Kios.MARGIN_MINIMUM}% dari harga modal."
            )
        if stok < Kios.STOK_MINIMUM:
            raise StokProdukTidakValid("Stok tidak boleh kurang dari 0.")

    @property
    def kode(self) -> str:
        return self._kode

    @property
    def nama(self) -> str:
        return self._nama

    @property
    def harga_modal(self) -> int:
        return self._harga_modal

    @property
    def harga_jual(self) -> int:
        return self._harga_jual

    @property
    def stok(self) -> int:
        return self._stok

    def tambah_stok(self, jumlah: int) -> None:
        """Menambahkan stok produk."""
        if not isinstance(jumlah, int) or isinstance(jumlah, bool):
            raise StokProdukTidakValid(
                "Jumlah penambahan stok harus berupa angka bulat."
            )
        if jumlah <= 0:
            raise StokProdukTidakValid(
                "Jumlah penambahan stok harus lebih dari 0."
            )

        self._stok += jumlah

    @contextmanager
    def transaksi(self) -> Iterator[Kios]:
        """Mengembalikan stok ke kondisi awal jika transaksi gagal."""
        stok_awal = self._stok

        try:
            yield self
        except Exception:
            self._stok = stok_awal
            raise

    def nilai_persediaan(self) -> int:
        """Menghitung nilai persediaan berdasarkan harga modal."""
        return self._harga_modal * self._stok

    def keterangan(self) -> str:
        """Menghasilkan keterangan produk."""
        return (
            f"[{self._kode}] {self._nama} | "
            f"Modal: {self.format_rupiah(self._harga_modal)} | "
            f"Jual: {self.format_rupiah(self._harga_jual)} | "
            f"Stok: {self._stok}"
        )

    @classmethod
    def dari_baris_csv(cls, baris: str) -> Kios:
        """Membuat objek dari baris teks dengan pemisah titik koma."""
        if not isinstance(baris, str):
            raise BarisPendataanKiosTidakValid(
                "Baris data harus berupa teks."
            )

        bagian = baris.strip().split(cls.PEMISAH_BARIS)

        if len(bagian) != cls.JUMLAH_BAGIAN_CSV:
            raise BarisPendataanKiosTidakValid(
                "Baris data harus berisi 5 bagian: "
                "kode;nama;harga_modal;harga_jual;stok."
            )

        kode, nama, modal_teks, jual_teks, stok_teks = bagian

        try:
            harga_modal = int(modal_teks.strip())
            harga_jual = int(jual_teks.strip())
            stok = int(stok_teks.strip())
        except ValueError as exc:
            raise BarisPendataanKiosTidakValid(
                "Harga dan stok harus berupa angka bulat."
            ) from exc

        return cls(
            kode.strip(),
            nama.strip(),
            harga_modal,
            harga_jual,
            stok,
        )

    @staticmethod
    def harga_jual_wajar(harga_modal: int, harga_jual: int) -> bool:
        """Memeriksa apakah harga jual memenuhi margin minimum."""
        angka_valid = (
            isinstance(harga_modal, int)
            and not isinstance(harga_modal, bool)
            and isinstance(harga_jual, int)
            and not isinstance(harga_jual, bool)
        )

        if not angka_valid or harga_modal <= 0 or harga_jual <= 0:
            return False

        harga_minimum = (
            harga_modal * (100 + Kios.MARGIN_MINIMUM) // 100
        )
        return harga_jual >= harga_minimum

    @staticmethod
    def format_rupiah(nilai: int) -> str:
        """Mengubah angka menjadi format rupiah sederhana."""
        if not isinstance(nilai, int) or isinstance(nilai, bool):
            raise DataKiosTidakValid("Nilai rupiah harus berupa angka bulat.")

        return f"Rp{nilai:,}".replace(",", ".")

    @classmethod
    def jumlah_terdaftar(cls) -> int:
        """Mengembalikan jumlah produk yang berhasil dibuat."""
        return cls._jumlah_terdaftar

    @classmethod
    def daftar_rapi(cls, produk: list[Kios]) -> str:
        """Membuat daftar produk dengan kolom yang diratakan."""
        if not isinstance(produk, list):
            raise DataKiosTidakValid("Daftar produk harus berupa list.")

        if any(not isinstance(item, Kios) for item in produk):
            raise DataKiosTidakValid("Daftar hanya boleh berisi produk Kios.")

        baris = [
            f"{'KODE':<10} {'NAMA':<20} {'HARGA JUAL':>15} {'STOK':>6}"
        ]

        for item in produk:
            baris.append(
                f"{item.kode:<10} {item.nama:<20} "
                f"{cls.format_rupiah(item.harga_jual):>15} {item.stok:>6}"
            )

        return "\n".join(baris)
