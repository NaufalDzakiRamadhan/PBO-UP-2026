
"""Pengujian untuk kelas Sewa."""

import pytest
from src.model.alamat import Alamat
from src.model.baris_sewa import BarisSewa
from src.model.galat import (
    AlatSudahAdaDalamSewa,
    AturanUsahaDilanggar,
    BatasAlatTerlampaui,
    DataTidakValid,
    TransaksiTerkunci,
)
from src.model.penyewa import Penyewa
from src.model.sewa import Sewa
from src.model.status_sewa import StatusSewa
from src.model.traktor import Traktor


def buat_penyewa() -> Penyewa:
    alamat_budi = Alamat("Salo Timur", "Salo", "Salo")
    return Penyewa("1406012509900001", "Budi Santoso", alamat_budi)


def test_salinan_tidak_ikut_berubah_saat_tarif_alat_naik() -> None:
    alat = Traktor("TR-01", "Traktor", 150_000, 8)
    baris = BarisSewa(alat, 3)

    alat.tarif_harian = 175_000

    assert baris.tarif_saat_sewa == 150_000
    assert baris.subtotal() == 450_000


def test_komposisi_tidak_dapat_dibongkar_dari_luar() -> None:
    sewa = Sewa("SW-001", buat_penyewa())
    sewa.tambah_alat(Traktor("TR-01", "Traktor", 150_000, 8), 3)

    with pytest.raises(AttributeError):
        sewa.baris.append(None)  # type: ignore[attr-defined]

    assert sewa.jumlah_alat() == 1


def test_penyewa_tetap_hidup_setelah_sewa_dihapus() -> None:
    budi = buat_penyewa()
    sewa = Sewa("SW-001", budi)

    del sewa

    assert budi._nama == "Budi Santoso"


def test_status_awal_sewa_adalah_dipesan() -> None:
    sewa = Sewa("SW-001", buat_penyewa())

    assert sewa.status == StatusSewa.DIPESAN


@pytest.mark.parametrize(
    "status",
    [StatusSewa.SELESAI, StatusSewa.BATAL],
)
def test_sewa_selesai_atau_batal_menolak_penambahan_alat(
    status: StatusSewa,
) -> None:
    sewa = Sewa("SW-001", buat_penyewa())
    sewa.ubah_status(status)

    with pytest.raises(TransaksiTerkunci):
        sewa.tambah_alat(
            Traktor("TR-01", "Traktor", 150_000, 8),
            3,
        )

    assert sewa.jumlah_alat() == 0


@pytest.mark.parametrize(
    "status_akhir",
    [StatusSewa.SELESAI, StatusSewa.BATAL],
)
def test_status_akhir_menolak_perubahan_status(
    status_akhir: StatusSewa,
) -> None:
    sewa = Sewa("SW-001", buat_penyewa())
    sewa.ubah_status(status_akhir)

    with pytest.raises(TransaksiTerkunci):
        sewa.ubah_status(StatusSewa.DIPESAN)

    assert sewa.status == status_akhir


def test_alat_yang_sama_tidak_boleh_ditambahkan_dua_kali() -> None:
    sewa = Sewa("SW-001", buat_penyewa())
    alat = Traktor("TR-01", "Traktor", 150_000, 8)

    sewa.tambah_alat(alat, 3)

    with pytest.raises(AlatSudahAdaDalamSewa):
        sewa.tambah_alat(alat, 2)

    assert sewa.jumlah_alat() == 1


def test_batas_maksimum_jumlah_alat_dalam_sewa() -> None:
    sewa = Sewa("SW-001", buat_penyewa())

    for nomor in range(10):
        alat = Traktor(
            f"TR-{nomor:02d}",
            f"Traktor {nomor}",
            150_000,
            8,
        )
        sewa.tambah_alat(alat, 1)

    alat_ke_11 = Traktor("TR-11", "Traktor 11", 150_000, 8)

    with pytest.raises(BatasAlatTerlampaui):
        sewa.tambah_alat(alat_ke_11, 1)

    assert sewa.jumlah_alat() == 10


def test_dua_cabang_dapat_dipisahkan_saat_ditangkap() -> None:
    sewa = Sewa("SW-001", buat_penyewa())
    sewa.ubah_status(StatusSewa.SELESAI)

    with pytest.raises(AturanUsahaDilanggar) as hasil:
        sewa.tambah_alat(
            Traktor("TR-01", "Traktor", 150_000, 8),
            3,
        )

    assert not isinstance(hasil.value, DataTidakValid)
    assert "tidak dapat ditambah alat" in str(hasil.value)


def test_transaksi_gagal_dibatalkan_seluruhnya() -> None:
    sewa = Sewa("SW-001", buat_penyewa())

    with pytest.raises(AlatSudahAdaDalamSewa), sewa.transaksi() as transaksi:
        transaksi.tambah_alat(
            Traktor("TR-01", "Traktor", 150_000, 8),
            3,
        )
        transaksi.tambah_alat(
            Traktor("PA-01", "Pompa", 75_000, 8),
            2,
        )
        transaksi.tambah_alat(
            Traktor("TR-01", "Traktor lagi", 160_000, 9),
            1,
        )

    assert sewa.jumlah_alat() == 0
