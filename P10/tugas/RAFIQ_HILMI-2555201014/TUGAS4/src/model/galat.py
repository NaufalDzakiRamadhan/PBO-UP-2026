
"""Hierarki kesalahan khusus untuk proyek Kios."""


class KesalahanKiosError(Exception):
    """Kesalahan dasar pada sistem Kios."""


class DataTidakValidError(KesalahanKiosError, ValueError):
    """Kesalahan pada data yang dimasukkan."""


class KodeProdukTidakValidError(DataTidakValidError):
    """Kode produk tidak valid."""


class NamaProdukTidakValidError(DataTidakValidError):
    """Nama produk tidak valid."""


class StokTidakValidError(DataTidakValidError):
    """Jumlah stok tidak valid."""


class HargaTidakValidError(DataTidakValidError):
    """Harga produk tidak valid."""


class BarisProdukTidakValidError(DataTidakValidError):
    """Format data produk tidak valid."""


class AturanUsahaDilanggarError(KesalahanKiosError):
    """Pelanggaran aturan usaha Kios."""


class StokTidakMencukupiError(AturanUsahaDilanggarError):
    """Stok tidak mencukupi untuk transaksi."""


class MarginKeuntunganTidakTerpenuhiError(AturanUsahaDilanggarError):
    """Margin keuntungan tidak memenuhi aturan."""
