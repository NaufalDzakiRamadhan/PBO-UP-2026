"""Pengujian kelas Kios."""
from __future__ import annotations

import pytest
from src.kios import Kios


def test_kios_menerima_produk_valid() -> None:
    produk = Kios("Beras", 10000, 12000, 20)
    assert produk._nama_produk == "Beras"


def test_nama_produk_kosong_ditolak() -> None:
    with pytest.raises(ValueError):
        Kios("", 10000, 12000, 20)


def test_harga_modal_nol_ditolak() -> None:
    with pytest.raises(ValueError):
        Kios("Beras", 0, 12000, 20)


def test_harga_modal_negatif_ditolak() -> None:
    with pytest.raises(ValueError):
        Kios("Beras", -10000, 12000, 20)


def test_harga_jual_di_bawah_margin_ditolak() -> None:
    with pytest.raises(ValueError):
        Kios("Beras", 10000, 10500, 20)


def test_stok_negatif_ditolak() -> None:
    with pytest.raises(ValueError):
        Kios("Beras", 10000, 12000, -1)


def test_classmethod_membuat_produk() -> None:
    produk = Kios.dari_baris("Gula|10000|12000|15")
    assert produk._nama_produk == "Gula"
    assert produk._stok == 15


def test_classmethod_format_salah_ditolak() -> None:
    with pytest.raises(ValueError):
        Kios.dari_baris("Gula|10000|12000")


def test_classmethod_angka_salah_ditolak() -> None:
    with pytest.raises(ValueError):
        Kios.dari_baris("Gula|modal|12000|15")


def test_staticmethod_harga_wajar() -> None:
    assert Kios.harga_jual_wajar(10000, 11000)


def test_staticmethod_harga_tidak_wajar() -> None:
    assert not Kios.harga_jual_wajar(10000, 10500)


def test_staticmethod_harga_negatif() -> None:
    assert not Kios.harga_jual_wajar(10000, -1)


def test_penghitung_produk_menggunakan_selisih() -> None:
    sebelum = Kios.jumlah_produk()
    Kios("Minyak", 15000, 18000, 10)
    sesudah = Kios.jumlah_produk()
    assert sesudah - sebelum == 1


def test_format_daftar_produk() -> None:
    produk = [Kios("Beras", 10000, 12000, 20)]
    hasil = Kios.format_daftar(produk)
    assert "PRODUK" in hasil
    assert "Beras" in hasil
    assert "STOK" in hasil
