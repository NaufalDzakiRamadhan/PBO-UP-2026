"""Modul kelas PegawaiStruktural."""

from src.pegawai import Pegawai


class PegawaiStruktural(Pegawai):
    """Pegawai yang memperoleh tunjangan jabatan."""

    def __init__(
        self,
        nip: str,
        nama: str,
        gaji_pokok: int,
        tunjangan_jabatan: int,
    ) -> None:
        """Membuat pegawai struktural."""
        super().__init__(nip, nama, gaji_pokok)

        if tunjangan_jabatan < 0:
            raise ValueError("Tunjangan jabatan tidak boleh negatif")

        self._tunjangan_jabatan = tunjangan_jabatan

    @property
    def tunjangan_jabatan(self) -> int:
        """Mengembalikan tunjangan jabatan."""
        return self._tunjangan_jabatan

    def hitung_penghasilan(self, tunjangan: int = 0) -> int:
        """Menambahkan tunjangan jabatan pada penghasilan dasar."""
        return (
            super().hitung_penghasilan(tunjangan)
            + self._tunjangan_jabatan
        )
