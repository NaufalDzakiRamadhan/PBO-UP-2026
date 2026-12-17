"""Model domain: satu baris alat dalam transaksi penyewaan."""

from src.alat_tani import AlatTani


class BarisSewa:
    """Menyimpan detail alat yang disewa dalam satu transaksi."""

    def __init__(
        self,
        alat: AlatTani,
        jumlah_hari: int,
    ) -> None:
        if jumlah_hari <= 0:
            raise ValueError("Jumlah hari sewa harus lebih dari nol")

        self._alat = alat
        self._jumlah_hari = jumlah_hari

        # Menyimpan data alat saat transaksi dilakukan.
        self._kode_alat = alat.kode
        self._nama_alat = alat.nama
        self._tarif_saat_sewa = alat.tarif_harian
    @property
    def kode_alat(self) -> str:
        """Mengembalikan kode alat pada baris sewa."""
        return self._kode_alat
    def subtotal(self) -> int:
        """Menghitung biaya berdasarkan tarif saat penyewaan."""
        return self._tarif_saat_sewa * self._jumlah_hari

    def baris_nota(self) -> str:
        """Menghasilkan keterangan satu baris pada nota sewa."""
        return (
            f"{self._kode_alat} - {self._nama_alat} | "
            f"{self._jumlah_hari} hari x "
            f"{AlatTani.format_rupiah(self._tarif_saat_sewa)} = "
            f"{AlatTani.format_rupiah(self.subtotal())}"
        )
