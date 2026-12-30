
"""Hierarki exception khusus sistem Kios."""


class KiosError(Exception):
    """Induk seluruh exception khusus sistem Kios."""


class DataKiosTidakValid(KiosError, ValueError):
    """Induk kesalahan validasi data Kios."""


class KodeProdukTidakValid(DataKiosTidakValid):
    """Kode atau nama produk tidak valid."""


class HargaProdukTidakValid(DataKiosTidakValid):
    """Harga produk tidak valid."""


class StokProdukTidakValid(DataKiosTidakValid):
    """Nilai stok produk tidak valid."""


class BarisPendataanKiosTidakValid(DataKiosTidakValid):
    """Format atau isi baris pendataan produk tidak valid."""


class AturanKiosDilanggar(KiosError):
    """Induk pelanggaran aturan operasional Kios."""


class StokTidakCukup(AturanKiosDilanggar):
    """Stok produk tidak cukup untuk transaksi."""


class TransaksiKiosGagal(AturanKiosDilanggar):
    """Transaksi Kios gagal memenuhi aturan usaha."""
