
import pytest

from src.model.alamat import Alamat
from src.model.alat_tani import AlatTani
from src.model.penyewa import Penyewa


# ==========================================
# PENGUJIAN ALAT TANI
# ==========================================

def test_alat_tani_berhasil_dibuat() -> None:
    alat = AlatTani("TR-01", "Traktor", 150000)

    assert alat.kode == "TR-01"
    assert alat.nama == "Traktor"
    assert alat.tarif_harian == 150000


def test_kode_alat_tani_tidak_bisa_diubah() -> None:
    alat = AlatTani("TR-01", "Traktor", 150000)

    with pytest.raises(AttributeError):
        alat.kode = "TR-02"  # type: ignore[misc]


def test_nama_alat_tani_tidak_bisa_diubah() -> None:
    alat = AlatTani("TR-01", "Traktor", 150000)

    with pytest.raises(AttributeError):
        alat.nama = "Bajak"  # type: ignore[misc]


def test_tarif_bisa_diubah() -> None:
    alat = AlatTani("TR-01", "Traktor", 150000)
    alat.tarif_harian = 200000

    assert alat.tarif_harian == 200000


def test_tarif_nol_ditolak() -> None:
    with pytest.raises(ValueError):
        AlatTani("TR-01", "Traktor", 0)


def test_tarif_negatif_ditolak() -> None:
    with pytest.raises(ValueError):
        AlatTani("TR-01", "Traktor", -5000)


def test_tarif_nol_ditolak_saat_diubah() -> None:
    alat = AlatTani("TR-01", "Traktor", 150000)

    with pytest.raises(ValueError):
        alat.tarif_harian = 0


def test_tarif_negatif_ditolak_saat_diubah() -> None:
    alat = AlatTani("TR-01", "Traktor", 150000)

    with pytest.raises(ValueError):
        alat.tarif_harian = -1000


def test_kode_kosong_ditolak() -> None:
    with pytest.raises(ValueError):
        AlatTani("", "Traktor", 150000)


def test_nama_kosong_ditolak() -> None:
    with pytest.raises(ValueError):
        AlatTani("TR-01", "", 150000)


# ==========================================
# PENGUJIAN ALAMAT
# ==========================================

def test_alamat_berhasil_dibuat() -> None:
    alamat = Alamat("Suka Maju", "Padang Luas", "Bangkinang")

    assert alamat.dusun == "Suka Maju"
    assert alamat.desa == "Padang Luas"
    assert alamat.kecamatan == "Bangkinang"


def test_alamat_desa_kosong_ditolak() -> None:
    with pytest.raises(ValueError):
        Alamat("Suka Maju", "", "Bangkinang")


def test_alamat_kecamatan_kosong_ditolak() -> None:
    with pytest.raises(ValueError):
        Alamat("Suka Maju", "Padang Luas", "")


def test_alamat_tidak_bisa_diubah() -> None:
    alamat = Alamat("Suka Maju", "Padang Luas", "Bangkinang")

    with pytest.raises(AttributeError):
        alamat.desa = "Desa Baru"  # type: ignore[misc]


def test_alamat_lengkap() -> None:
    alamat = Alamat("Suka Maju", "Padang Luas", "Bangkinang")

    assert alamat.lengkap() == (
        "Dusun Suka Maju, Desa Padang Luas, "
        "Kecamatan Bangkinang"
    )


def test_alamat_singkat() -> None:
    alamat = Alamat("Suka Maju", "Padang Luas", "Bangkinang")

    assert alamat.singkat() == "Padang Luas, Bangkinang"


# ==========================================
# PENGUJIAN PENYEWA
# ==========================================

def test_penyewa_berhasil_dibuat() -> None:
    alamat = Alamat("Suka Maju", "Padang Luas", "Bangkinang")
    penyewa = Penyewa(
        "Budi",
        "1234567890123456",
        "081234567890",
        alamat,
    )

    assert penyewa.nama == "Budi"
    assert penyewa.nik == "1234567890123456"
    assert penyewa.telepon == "081234567890"
    assert penyewa.alamat is alamat


def test_nik_tidak_bisa_diubah() -> None:
    alamat = Alamat("Suka Maju", "Padang Luas", "Bangkinang")
    penyewa = Penyewa(
        "Budi",
        "1234567890123456",
        "081234567890",
        alamat,
    )

    with pytest.raises(AttributeError):
        penyewa.nik = "1234567890123457"  # type: ignore[misc]


def test_nik_kurang_dari_16_digit_ditolak() -> None:
    alamat = Alamat("Suka Maju", "Padang Luas", "Bangkinang")

    with pytest.raises(ValueError):
        Penyewa("Budi", "12345", "081234567890", alamat)


def test_nik_mengandung_huruf_ditolak() -> None:
    alamat = Alamat("Suka Maju", "Padang Luas", "Bangkinang")

    with pytest.raises(ValueError):
        Penyewa("Budi", "123456789012345A", "081234567890", alamat)


def test_telepon_tidak_valid_ditolak() -> None:
    alamat = Alamat("Suka Maju", "Padang Luas", "Bangkinang")

    with pytest.raises(ValueError):
        Penyewa("Budi", "1234567890123456", "abc", alamat)


def test_telepon_bisa_diubah() -> None:
    alamat = Alamat("Suka Maju", "Padang Luas", "Bangkinang")
    penyewa = Penyewa(
        "Budi",
        "1234567890123456",
        "081234567890",
        alamat,
    )

    penyewa.telepon = "082233445566"

    assert penyewa.telepon == "082233445566"


def test_telepon_tanda_strip_diperbolehkan() -> None:
    alamat = Alamat("Suka Maju", "Padang Luas", "Bangkinang")
    penyewa = Penyewa(
        "Budi",
        "1234567890123456",
        "-",
        alamat,
    )

    assert penyewa.telepon == "-"


def test_telepon_boleh_menggunakan_spasi_dan_strip() -> None:
    alamat = Alamat("Suka Maju", "Padang Luas", "Bangkinang")
    penyewa = Penyewa(
        "Budi",
        "1234567890123456",
        "0812-3456 7890",
        alamat,
    )

    assert penyewa.telepon == "0812-3456 7890"
