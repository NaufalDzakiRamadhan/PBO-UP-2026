
"""Pengujian untuk kelas Sewa dan BarisSewa."""

import operator
from collections.abc import MutableSequence
from typing import cast

import pytest
from src.alat_tani import AlatTani
from src.model.alamat import Alamat
from src.model.baris_sewa import BarisSewa
from src.model.penyewa import Penyewa
from src.model.sewa import Sewa


@pytest.fixture
def penyewa() -> Penyewa:
    alamat = Alamat("Padang Laweh", "Koto Baru", "Dharmasraya")
    return Penyewa("123456789", "Budi", "Padang Laweh", alamat=alamat)


@pytest.fixture
def alat() -> AlatTani:
    return AlatTani("TR-01", "Traktor", 150_000)


def test_baris_sewa_menyimpan_kode_alat(alat: AlatTani) -> None:
    baris = BarisSewa(alat, 2)
    assert baris.kode_alat == "TR-01"


def test_baris_sewa_menghitung_subtotal(alat: AlatTani) -> None:
    baris = BarisSewa(alat, 2)
    assert baris.subtotal() == 300_000


def test_baris_sewa_menolak_jumlah_hari_nol(alat: AlatTani) -> None:
    with pytest.raises(ValueError):
        BarisSewa(alat, 0)


def test_baris_sewa_menolak_jumlah_hari_negatif(alat: AlatTani) -> None:
    with pytest.raises(ValueError):
        BarisSewa(alat, -1)


def test_sewa_menolak_nomor_kosong(penyewa: Penyewa) -> None:
    with pytest.raises(ValueError):
        Sewa(" ", penyewa)


def test_sewa_dapat_dibuat(penyewa: Penyewa) -> None:
    sewa = Sewa("SW-001", penyewa)
    assert sewa.baris == ()


def test_sewa_dapat_menambahkan_alat(
    penyewa: Penyewa, alat: AlatTani
) -> None:
    sewa = Sewa("SW-001", penyewa)
    sewa.tambah_alat(alat, 2)
    assert len(sewa.baris) == 1


def test_sewa_menghitung_total(
    penyewa: Penyewa, alat: AlatTani
) -> None:
    sewa = Sewa("SW-001", penyewa)
    sewa.tambah_alat(alat, 2)
    assert sewa.total() == 300_000


def test_sewa_menolak_alat_duplikat(
    penyewa: Penyewa, alat: AlatTani
) -> None:
    sewa = Sewa("SW-001", penyewa)
    sewa.tambah_alat(alat, 1)

    with pytest.raises(ValueError):
        sewa.tambah_alat(alat, 2)


def test_sewa_membuat_nota(
    penyewa: Penyewa, alat: AlatTani
) -> None:
    sewa = Sewa("SW-001", penyewa)
    sewa.tambah_alat(alat, 2)

    nota = sewa.nota()

    assert "SW-001" in nota
    assert "Budi" in nota
    assert "TR-01" in nota


def test_baris_sewa_menyimpan_tarif_lama(alat: AlatTani) -> None:
    baris = BarisSewa(alat, 2)
    assert baris.subtotal() == 300_000


def test_sewa_daftar_baris_tidak_bisa_diubah_dari_luar(
    penyewa: Penyewa, alat: AlatTani
) -> None:
    sewa = Sewa("SW-001", penyewa)
    sewa.tambah_alat(alat, 2)

    daftar_baris = sewa.baris

    # Memastikan daftar baris dikembalikan sebagai tuple.
    assert isinstance(daftar_baris, tuple)

    # Memastikan elemen tidak bisa ditambahkan.
    assert not hasattr(daftar_baris, "append")

    # Memastikan elemen tidak bisa diganti.
    with pytest.raises(TypeError):
        operator.setitem(
            cast(MutableSequence[BarisSewa], daftar_baris),
            0,
            BarisSewa(alat, 1),
        )

    # Memastikan elemen tidak bisa dihapus.
    with pytest.raises(TypeError):
        operator.delitem(
            cast(MutableSequence[BarisSewa], daftar_baris),
            0,
        )

    # Memastikan data transaksi tetap utuh.
    assert len(sewa.baris) == 1
    assert sewa.total() == 300_000
