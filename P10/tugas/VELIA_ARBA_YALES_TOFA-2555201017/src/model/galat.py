"""Hierarki exception khusus untuk sistem Sipala."""


class SipalaError(Exception):
    """Exception dasar sistem Sipala."""


# Cabang 1: Kesalahan data
class DataTidakValid(SipalaError, ValueError):  # noqa: N818
    """Kesalahan akibat data yang tidak valid."""


class TarifTidakValid(DataTidakValid):
    """Tarif tidak valid."""


class NikTidakValid(DataTidakValid):
    """NIK tidak valid."""


class HariTidakValid(DataTidakValid):
    """Jumlah hari tidak valid."""


class TeleponTidakValid(DataTidakValid):
    """Nomor telepon tidak valid."""


class BarisPendataanRusak(DataTidakValid):
    """Baris pendataan mengalami kerusakan."""


# Cabang 2: Pelanggaran aturan usaha
class AturanUsahaDilanggar(SipalaError):  # noqa: N818
    """Pelanggaran aturan usaha."""


class AlatSudahAdaDalamSewa(AturanUsahaDilanggar):
    """Alat sudah tercatat dalam penyewaan."""


class BatasAlatTerlampaui(AturanUsahaDilanggar):
    """Batas jumlah alat terlampaui."""


class TransaksiTerkunci(AturanUsahaDilanggar):
    """Transaksi sudah terkunci."""


# Hierarki galat Kios berdiri sendiri, tidak mewarisi SipalaError.
class KiosError(Exception):
    """Exception dasar khusus untuk pengelolaan Kios."""


class KiosDataError(KiosError, ValueError):
    """Kesalahan data pada pengelolaan Kios."""


class KiosBusinessError(KiosError):
    """Pelanggaran aturan usaha pada pengelolaan Kios."""


class KodeBarangTidakValid(KiosDataError):  # noqa: N818
    """Kode barang kosong atau tidak sesuai."""


class NamaBarangTidakValid(KiosDataError):  # noqa: N818
    """Nama barang kosong atau tidak sesuai."""


class HargaBarangTidakValid(KiosDataError):  # noqa: N818
    """Harga barang bukan nominal positif yang sah."""


class JumlahBarangTidakValid(KiosDataError):  # noqa: N818
    """Jumlah barang yang dimasukkan bukan bilangan positif."""


class BarangTidakDitemukan(KiosBusinessError):  # noqa: N818
    """Barang yang diminta belum terdaftar di kios."""


class StokTidakCukup(KiosBusinessError):  # noqa: N818
    """Stok barang tidak mencukupi jumlah pembelian."""
