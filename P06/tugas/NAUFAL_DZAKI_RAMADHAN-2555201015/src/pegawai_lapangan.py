"""Modul kelas PegawaiLapangan."""

from src.pegawai import Pegawai


class PegawaiLapangan(Pegawai):
    """Pegawai lapangan dengan penghasilan berdasarkan hari kerja."""

    def __init__(
        self,
        nip: str,
        nama: str,
        gaji_pokok: int,
        upah_per_hari: int,
        hari_kerja: int,
    ) -> None:
        """Membuat pegawai lapangan."""
        super().__init__(nip, nama, gaji_pokok)

        if upah_per_hari <= 0:
            raise ValueError("Upah per hari harus lebih dari nol")

        if hari_kerja < 0:
            raise ValueError("Hari kerja tidak boleh negatif")

        self._upah_per_hari = upah_per_hari
        self._hari_kerja = hari_kerja

    @property
    def upah_per_hari(self) -> int:
        """Mengembalikan upah per hari."""
        return self._upah_per_hari

    @property
    def hari_kerja(self) -> int:
        """Mengembalikan jumlah hari kerja."""
        return self._hari_kerja

    def hitung_penghasilan(self, tunjangan: int = 0) -> int:
        """Menghitung penghasilan berdasarkan hari kerja."""
        if tunjangan < 0:
            raise ValueError("Tunjangan tidak boleh negatif")

        return self._upah_per_hari * self._hari_kerja + tunjangan
