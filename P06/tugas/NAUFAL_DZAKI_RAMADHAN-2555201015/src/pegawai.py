"""Modul kelas induk Pegawai."""


class Pegawai:
    """Merepresentasikan pegawai pada sebuah instansi."""

    def __init__(
        self,
        nip: str,
        nama: str,
        gaji_pokok: int,
    ) -> None:
        """Membuat data dasar pegawai."""
        if not nip.strip():
            raise ValueError("NIP tidak boleh kosong")

        if not nama.strip():
            raise ValueError("Nama pegawai tidak boleh kosong")

        if gaji_pokok <= 0:
            raise ValueError("Gaji pokok harus lebih dari nol")

        self._nip = nip
        self._nama = nama
        self._gaji_pokok = gaji_pokok

    @property
    def nip(self) -> str:
        """Mengembalikan NIP pegawai."""
        return self._nip

    @property
    def nama(self) -> str:
        """Mengembalikan nama pegawai."""
        return self._nama

    @property
    def gaji_pokok(self) -> int:
        """Mengembalikan gaji pokok pegawai."""
        return self._gaji_pokok

    def hitung_penghasilan(self, tunjangan: int = 0) -> int:
        """Menghitung penghasilan dasar pegawai."""
        if tunjangan < 0:
            raise ValueError("Tunjangan tidak boleh negatif")

        return self._gaji_pokok + tunjangan

    def __str__(self) -> str:
        """Menampilkan informasi pegawai."""
        return (
            f"[{self._nip}] {self._nama} "
            f"- Gaji pokok: Rp{self._gaji_pokok:,}"
        )

    def __repr__(self) -> str:
        """Menghasilkan representasi objek pegawai."""
        return (
            f"{type(self).__name__}("
            f"nip={self._nip!r}, "
            f"nama={self._nama!r}, "
            f"gaji_pokok={self._gaji_pokok!r}"
            f")"
        )

    def __eq__(self, other: object) -> bool:
        """Membandingkan pegawai berdasarkan NIP."""
        if not isinstance(other, Pegawai):
            return NotImplemented

        return self._nip == other._nip

    def __hash__(self) -> int:
        """Menghasilkan hash berdasarkan NIP."""
        return hash(self._nip)
