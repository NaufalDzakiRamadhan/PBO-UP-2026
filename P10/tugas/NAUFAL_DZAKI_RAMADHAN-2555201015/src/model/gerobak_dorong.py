
"""Modul objek gerobak dorong yang dapat disewakan."""

from src.model.galat import DataTidakValid, HariTidakValid


class GerobakDorong:
    """Merepresentasikan gerobak dorong sebagai objek sewaan."""

    def __init__(
        self,
        kode: str,
        nama: str,
        tarif_per_hari: int,
    ) -> None:
        if not kode.strip():
            raise DataTidakValid("Kode gerobak tidak boleh kosong")
        if not nama.strip():
            raise DataTidakValid("Nama gerobak tidak boleh kosong")
        if tarif_per_hari <= 0:
            raise DataTidakValid("Tarif harus lebih dari nol")

        self._kode = kode
        self._nama = nama
        self._tarif_per_hari = tarif_per_hari

    @property
    def kode(self) -> str:
        return self._kode

    @property
    def nama(self) -> str:
        return self._nama

    def biaya_sewa(self, jumlah_hari: int) -> int:
        """Menghitung biaya sewa berdasarkan jumlah hari."""
        if jumlah_hari < 1:
            raise HariTidakValid("Jumlah hari minimal 1 hari")
        return self._tarif_per_hari * jumlah_hari

    def keterangan(self) -> str:
        """Mengembalikan keterangan gerobak dorong."""
        return (
            f"[{self._kode}] {self._nama} - "
            f"Rp{self._tarif_per_hari:,}/hari"
        )
