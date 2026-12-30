"""Modul kelas PegawaiPenyuluh."""

from src.pegawai import Pegawai


class PegawaiPenyuluh(Pegawai):
    """Pegawai penyuluh yang memperoleh insentif penyuluhan."""

    def __init__(
        self,
        nip: str,
        nama: str,
        gaji_pokok: int,
        insentif_penyuluhan: int,
    ) -> None:
        """Membuat pegawai penyuluh."""
        super().__init__(nip, nama, gaji_pokok)

        if insentif_penyuluhan < 0:
            raise ValueError("Insentif tidak boleh negatif")

        self._insentif_penyuluhan = insentif_penyuluhan

    @property
    def insentif_penyuluhan(self) -> int:
        """Mengembalikan insentif penyuluhan."""
        return self._insentif_penyuluhan

    def hitung_penghasilan(self, tunjangan: int = 0) -> int:
        """Menambahkan insentif sebelum menghitung penghasilan induk."""
        return super().hitung_penghasilan(
            tunjangan + self._insentif_penyuluhan
        )
