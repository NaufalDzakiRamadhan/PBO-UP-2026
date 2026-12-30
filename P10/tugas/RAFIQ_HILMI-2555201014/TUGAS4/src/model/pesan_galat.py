
"""Penerjemah kesalahan menjadi pesan untuk pemilik Kios."""

from src.model.galat import (
    AturanUsahaDilanggarError,
    DataTidakValidError,
    KesalahanKiosError,
    MarginKeuntunganTidakTerpenuhiError,
    StokTidakMencukupiError,
)


def terjemahkan_galat(galat: Exception) -> str:
    """Mengubah kesalahan program menjadi pesan yang mudah dipahami."""
    if isinstance(galat, StokTidakMencukupiError):
        return "Stok produk tidak mencukupi untuk transaksi."

    if isinstance(galat, MarginKeuntunganTidakTerpenuhiError):
        return "Harga jual belum memenuhi keuntungan minimum."

    if isinstance(galat, AturanUsahaDilanggarError):
        return "Transaksi melanggar aturan usaha Kios."

    if isinstance(galat, DataTidakValidError):
        return "Data produk yang dimasukkan belum benar."

    if isinstance(galat, KesalahanKiosError):
        return "Terjadi kesalahan pada sistem Kios."

    return "Terjadi kesalahan yang tidak diketahui."
