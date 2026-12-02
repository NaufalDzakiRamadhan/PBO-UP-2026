
class AlatTani:
    """Menyimpan data alat tani dan mengatur tarif sewanya."""

    def __init__(
        self,
        kode: str,
        nama: str,
        tarif_harian: int,
    ) -> None:
        if not kode.strip():
            raise ValueError("Kode alat tani tidak boleh kosong")

        if not nama.strip():
            raise ValueError("Nama alat tani tidak boleh kosong")

        self._kode = kode
        self._nama = nama
        self.tarif_harian = tarif_harian

    @property
    def kode(self) -> str:
        """Mengambil kode alat tani."""
        return self._kode

    @property
    def nama(self) -> str:
        """Mengambil nama alat tani."""
        return self._nama

    @property
    def tarif_harian(self) -> int:
        """Mengambil tarif sewa harian."""
        return self._tarif_harian

    @tarif_harian.setter
    def tarif_harian(self, nilai: int) -> None:
        """Mengatur tarif dengan validasi."""
        if nilai <= 0:
            raise ValueError(
                f"tarif harus lebih dari nol, diterima {nilai}"
            )

        self._tarif_harian = nilai

    def __str__(self) -> str:
        """Menampilkan informasi alat tani."""
        tarif = f"{self.tarif_harian:,}".replace(",", ".")
        return f"[{self.kode}] {self.nama} — Rp{tarif}/hari"
