class SipalaError(Exception):
    """Kelas dasar untuk semua kesalahan dalam aplikasi SIPALA."""


class DataTidakValid(SipalaError, ValueError):  # noqa: N818
    """Kesalahan pada data masukan yang tidak valid."""


class TarifTidakValid(DataTidakValid):
    """Kesalahan pada tarif alat tani."""


class NikTidakValid(DataTidakValid):
    """Kesalahan pada NIK penyewa."""


class HariTidakValid(DataTidakValid):
    """Kesalahan pada jumlah hari sewa."""


class TeleponTidakValid(DataTidakValid):
    """Kesalahan pada nomor telepon penyewa."""


class BarisPendataanRusak(DataTidakValid):
    """Kesalahan pada baris data pendataan."""


class AturanUsahaDilanggar(SipalaError):  # noqa: N818
    """Kesalahan karena aturan usaha tidak terpenuhi."""


class AlatSudahAdaDalamSewa(AturanUsahaDilanggar):
    """Alat sudah tercatat dalam transaksi sewa."""


class BatasAlatTerlampaui(AturanUsahaDilanggar):
    """Jumlah alat dalam transaksi melebihi batas."""


class TransaksiTerkunci(AturanUsahaDilanggar):
    """Transaksi tidak dapat diubah karena sudah terkunci."""
