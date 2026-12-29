"""Model domain petugas UPJA."""

from typing import Final

from src.model.periode_tugas import PeriodeTugas

MINIMAL_DIGIT_TELEPON: Final[int] = 10
MAKSIMAL_DIGIT_TELEPON: Final[int] = 15


class Petugas:
    """Mewakili petugas yang bekerja pada UPJA."""

    def __init__(
        self,
        nip: str,
        nama: str,
        jabatan: str,
        nomor_telepon: str = "-",
        periode_tugas: PeriodeTugas | None = None,
    ) -> None:
        """Membuat objek petugas dengan validasi data."""
        if not nip.strip():
            raise ValueError("NIP tidak boleh kosong")
        if not nama.strip():
            raise ValueError("Nama tidak boleh kosong")
        if not jabatan.strip():
            raise ValueError("Jabatan tidak boleh kosong")

        self._nip = nip
        self._nama = nama
        self._jabatan = jabatan
        self.nomor_telepon = nomor_telepon
        self._periode_tugas = periode_tugas

    # NIP read-only karena menjadi identitas tetap petugas.
    @property
    def nip(self) -> str:
        return self._nip

    # Nama read-only untuk menjaga identitas petugas.
    @property
    def nama(self) -> str:
        return self._nama

    # Jabatan read-only karena ditentukan saat objek dibuat.
    @property
    def jabatan(self) -> str:
        return self._jabatan

    # Nomor telepon memakai setter karena dapat diperbarui.
    @property
    def nomor_telepon(self) -> str:
        return self._nomor_telepon

    @nomor_telepon.setter
    def nomor_telepon(self, nilai: str) -> None:
        if not isinstance(nilai, str):
            raise TypeError("Nomor telepon harus berupa teks")

        if nilai != "-" and (
            not nilai.isdigit() or not MINIMAL_DIGIT_TELEPON <= len(nilai) <= MAKSIMAL_DIGIT_TELEPON
        ):
            raise ValueError("Nomor telepon harus 10-15 digit")

        self._nomor_telepon = nilai

    # Periode read-only karena menggunakan frozen value object.
    @property
    def periode_tugas(self) -> PeriodeTugas | None:
        return self._periode_tugas

    def identitas(self) -> str:
        """Mengembalikan identitas petugas."""
        return f"{self.nama} ({self.nip}) - {self.jabatan}"

    def kontak(self) -> str:
        """Mengembalikan informasi kontak petugas."""
        if self.nomor_telepon == "-":
            return f"{self.nama} belum mencantumkan nomor telepon"

        return (
            f"{self.nama} dapat dihubungi di "
            f"{self.nomor_telepon}"
        )
