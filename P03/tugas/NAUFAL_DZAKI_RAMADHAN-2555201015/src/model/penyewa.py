
from src.model.alamat import Alamat


class Penyewa:
    """Menyimpan identitas dan informasi kontak penyewa."""

    def __init__(
        self,
        nama: str,
        nik: str,
        telepon: str,
        alamat: Alamat,
    ) -> None:
        if not nik.isdigit() or len(nik) != 16:
            raise ValueError(
                "NIK harus terdiri dari tepat 16 digit"
            )

        self._nama = nama
        self._nik = nik
        self.telepon = telepon
        self._alamat = alamat

    @property
    def nama(self) -> str:
        """Mengambil nama penyewa."""
        return self._nama

    @property
    def nik(self) -> str:
        """Mengambil NIK penyewa."""
        return self._nik

    @property
    def alamat(self) -> Alamat:
        """Mengambil objek alamat penyewa."""
        return self._alamat

    @property
    def telepon(self) -> str:
        """Mengambil nomor telepon penyewa."""
        return self._telepon

    @telepon.setter
    def telepon(self, nilai: str) -> None:
        """Mengatur nomor telepon dengan validasi."""
        if nilai != "-":
            nomor = nilai.replace("-", "").replace(" ", "")

            if not nomor.isdigit() or len(nomor) < 10:
                raise ValueError(
                    "Nomor telepon harus berupa angka minimal 10 digit"
                )

        self._telepon = nilai

    def __str__(self) -> str:
        """Menampilkan informasi lengkap penyewa."""
        return (
            f"{self.nama} | NIK: {self.nik} | "
            f"Telepon: {self.telepon} | "
            f"Alamat: {self.alamat.lengkap()}"
        )
