

"""Pengujian untuk modul alat tani dan pengelolanya."""
from __future__ import annotations

import pytest
from src.alat_tani import AlatTani
from src.pengelola_alat import PengelolaAlat


@pytest.fixture
def alat() -> AlatTani:
    """Menyediakan objek alat tani untuk pengujian."""
    return AlatTani("TR-01", "Traktor", 150_000)


def test_konstruktor_menyimpan_kode(alat: AlatTani) -> None:
    assert alat._kode == "TR-01"


def test_konstruktor_menyimpan_nama(alat: AlatTani) -> None:
    assert alat._nama == "Traktor"


def test_konstruktor_menyimpan_tarif(alat: AlatTani) -> None:
    assert alat._tarif_per_hari == 150_000


def test_kode_kosong_ditolak() -> None:
    with pytest.raises(ValueError):
        AlatTani("", "Traktor", 150_000)


def test_nama_kosong_ditolak() -> None:
    with pytest.raises(ValueError):
        AlatTani("TR-01", "", 150_000)


def test_tarif_di_bawah_batas_ditolak() -> None:
    with pytest.raises(ValueError):
        AlatTani("TR-01", "Traktor", 5_000)


def test_tarif_di_atas_batas_ditolak() -> None:
    with pytest.raises(ValueError):
        AlatTani("TR-01", "Traktor", 6_000_000)


def test_tarif_minimum_diterima() -> None:
    assert AlatTani.tarif_wajar(10_000)


def test_tarif_maksimum_diterima() -> None:
    assert AlatTani.tarif_wajar(5_000_000)


def test_tarif_normal_diterima() -> None:
    assert AlatTani.tarif_wajar(150_000)


def test_tarif_terlalu_rendah_ditolak() -> None:
    assert not AlatTani.tarif_wajar(5_000)


def test_tarif_terlalu_tinggi_ditolak() -> None:
    assert not AlatTani.tarif_wajar(6_000_000)


def test_format_rupiah() -> None:
    assert AlatTani.format_rupiah(150_000) == "Rp150.000"


def test_format_rupiah_jutaan() -> None:
    assert AlatTani.format_rupiah(1_500_000) == "Rp1.500.000"


def test_format_rupiah_nol() -> None:
    assert AlatTani.format_rupiah(0) == "Rp0"


def test_denda_satu_hari(alat: AlatTani) -> None:
    assert alat.hitung_denda(1) == 7_500


def test_denda_dua_hari(alat: AlatTani) -> None:
    assert alat.hitung_denda(2) == 15_000


def test_denda_nol_hari(alat: AlatTani) -> None:
    assert alat.hitung_denda(0) == 0


def test_denda_hari_negatif_ditolak(alat: AlatTani) -> None:
    with pytest.raises(ValueError):
        alat.hitung_denda(-1)


def test_pengelola_awalnya_kosong() -> None:
    pengelola = PengelolaAlat()
    assert pengelola.jumlah_alat() == 0


def test_pengelola_menambah_alat(alat: AlatTani) -> None:
    pengelola = PengelolaAlat()
    pengelola.tambah_alat(alat)
    assert pengelola.jumlah_alat() == 1


def test_pengelola_menampilkan_alat(alat: AlatTani) -> None:
    pengelola = PengelolaAlat()
    pengelola.tambah_alat(alat)
    assert "[TR-01] Traktor" in pengelola.tampilkan_semua()


def test_pengelola_kosong_menampilkan_pesan() -> None:
    pengelola = PengelolaAlat()
    assert pengelola.tampilkan_semua() == "Belum ada alat yang terdaftar."
