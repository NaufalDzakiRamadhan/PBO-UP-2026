"""Model domain: transaksi penyewaan alat tani."""

from src.alat_tani import AlatTani
from src.model.baris_sewa import BarisSewa
from src.model.penyewa import Penyewa


class Sewa:
    """Mengelola transaksi penyewaan alat tani."""

    BATAS_ALAT_PER_SEWA = 10

    def __init__(self, nomor: str, penyewa: Penyewa) -> None:
        if not nomor.strip():
            raise ValueError("Nomor sewa tidak boleh kosong")

        self._nomor = nomor
        self._penyewa = penyewa
        self._baris: list[BarisSewa] = []

    @property
    def baris(self) -> tuple[BarisSewa, ...]:
        """Mengembalikan kumpulan baris sewa dalam bentuk tuple."""
        return tuple(self._baris)

    def tambah_alat(self, alat: AlatTani, jumlah_hari: int) -> None:
        """Menambahkan alat ke dalam transaksi penyewaan."""
        if len(self._baris) >= self.BATAS_ALAT_PER_SEWA:
            raise ValueError("Maksimal 10 jenis alat dalam satu transaksi")

        for baris in self._baris:
            if baris.kode_alat == alat.kode:
                raise ValueError("Alat yang sama tidak boleh ditambahkan dua kali")

        self._baris.append(BarisSewa(alat, jumlah_hari))

    def total(self) -> int:
        """Menghitung total seluruh biaya penyewaan."""
        return sum(baris.subtotal() for baris in self._baris)

    def nota(self) -> str:
        """Membuat nota transaksi penyewaan."""
        rincian = "\n".join(
            baris.baris_nota() for baris in self._baris
        )

        return (
            f"Nomor Sewa: {self._nomor}\n"
            f"Penyewa: {self._penyewa.identitas()}\n"
            f"{rincian}\n"
            f"TOTAL: {AlatTani.format_rupiah(self.total())}"
        )
