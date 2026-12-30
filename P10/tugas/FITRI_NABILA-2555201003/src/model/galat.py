
"""Hierarki eksepsi khusus untuk sistem SIPALA."""


class SipalaError(Exception):
    """Induk seluruh kegagalan dari aturan SIPALA."""


class DataTidakValid(SipalaError, ValueError):
    """Data masukan tidak memenuhi ketentuan."""


class TarifTidakValid(DataTidakValid):
    """Tarif alat tidak valid."""


class NikTidakValid(DataTidakValid):
    """NIK penyewa tidak valid."""


class HariTidakValid(DataTidakValid):
    """Jumlah hari tidak valid."""


class TeleponTidakValid(DataTidakValid):
    """Nomor telepon tidak valid."""


class BarisPendataanRusak(DataTidakValid):
    """Baris pendataan tidak dapat dibaca."""


class AturanUsahaDilanggar(SipalaError):
    """Pelanggaran terhadap aturan usaha UPJA."""


class AlatSudahAdaDalamSewa(AturanUsahaDilanggar):
    """Alat sudah terdaftar dalam transaksi sewa."""


class BatasAlatTerlampaui(AturanUsahaDilanggar):
    """Jumlah alat dalam transaksi melampaui batas."""


class TransaksiTerkunci(AturanUsahaDilanggar):
    """Transaksi tidak dapat diubah lagi."""
