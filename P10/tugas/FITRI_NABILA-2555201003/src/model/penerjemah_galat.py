"""Penerjemah eksepsi menjadi pesan yang mudah dipahami pengguna."""

from src.model.galat_kios import (
    AturanKiosDilanggar,
    BarisPendataanKiosTidakValid,
    DataKiosTidakValid,
    KiosError,
)


def terjemahkan_galat(galat: Exception) -> str:
    """Mengubah eksepsi menjadi pesan yang ramah bagi pemilik kios."""
    if isinstance(galat, BarisPendataanKiosTidakValid):
        return (
            "Data produk tidak dapat dibaca. "
            "Periksa kembali format dan isi data."
        )

    if isinstance(galat, DataKiosTidakValid):
        return (
            "Data produk tidak valid. "
            "Periksa kembali kode, nama, harga, dan stok."
        )

    if isinstance(galat, AturanKiosDilanggar):
        return (
            "Transaksi tidak dapat dilanjutkan karena "
            "melanggar aturan usaha."
        )

    if isinstance(galat, KiosError):
        return "Terjadi kesalahan pada sistem kios."

    return "Terjadi kesalahan yang tidak terduga. Silakan coba kembali."
