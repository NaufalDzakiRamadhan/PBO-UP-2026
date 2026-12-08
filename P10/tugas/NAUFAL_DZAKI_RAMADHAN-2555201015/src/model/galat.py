
"""Hierarki eksepsi khusus sistem penyewaan alat tani."""


class SipalaError(Exception):
    """Induk seluruh kegagalan dari aturan sistem SIPALA."""


class DataTidakValid(SipalaError, ValueError):  # noqa: N818
    """Masukan tidak memenuhi bentuk atau ketentuan data yang sah."""


class TarifTidakValid(DataTidakValid):
    """Tarif berada di luar rentang yang wajar."""


class NikTidakValid(DataTidakValid):
    """NIK bukan 16 digit angka."""


class HariTidakValid(DataTidakValid):
    """Jumlah hari tidak masuk akal."""


class TeleponTidakValid(DataTidakValid):
    """Nomor telepon tidak sah."""


class BarisPendataanRusak(DataTidakValid):
    """Baris pendataan CSV tidak dapat dibaca."""


class AturanUsahaDilanggar(SipalaError):  # noqa: N818
    """Masukan sah tetapi tidak diizinkan oleh aturan usaha."""


class AlatSudahAdaDalamSewa(AturanUsahaDilanggar):
    """Alat yang sama tidak boleh dimasukkan dua kali."""


class BatasAlatTerlampaui(AturanUsahaDilanggar):
    """Jumlah alat dalam transaksi melebihi batas."""


class TransaksiTerkunci(AturanUsahaDilanggar):
    """Transaksi selesai atau batal tidak dapat diubah."""
