
"""Pengujian untuk tugas P10 bagian Kios."""

import pytest
from src.model.galat import (
    AturanUsahaDilanggarError,
    BarisProdukTidakValidError,
    HargaTidakValidError,
    KodeProdukTidakValidError,
    MarginKeuntunganTidakTerpenuhiError,
    NamaProdukTidakValidError,
    StokTidakMencukupiError,
    StokTidakValidError,
)
from src.model.kios import Kios
from src.model.pesan_galat import terjemahkan_galat


def test_kode_produk_kosong() -> None:
    with pytest.raises(KodeProdukTidakValidError):
        Kios("", "Beras", 10, 10000, 11000)


def test_nama_produk_kosong() -> None:
    with pytest.raises(NamaProdukTidakValidError):
        Kios("P01", "", 10, 10000, 11000)


def test_stok_produk_negatif() -> None:
    with pytest.raises(StokTidakValidError):
        Kios("P01", "Beras", -1, 10000, 11000)


def test_harga_modal_nol() -> None:
    with pytest.raises(HargaTidakValidError):
        Kios("P01", "Beras", 10, 0, 11000)


def test_baris_produk_tidak_lengkap() -> None:
    with pytest.raises(BarisProdukTidakValidError):
        Kios.dari_baris("P01;Beras;10")


def test_baris_produk_mengandung_huruf() -> None:
    with pytest.raises(BarisProdukTidakValidError):
        Kios.dari_baris("P01;Beras;abc;10000;11000")


def test_margin_keuntungan_tidak_terpenuhi() -> None:
    with pytest.raises(MarginKeuntunganTidakTerpenuhiError):
        Kios("P01", "Beras", 10, 10000, 10500)


def test_stok_tidak_mencukupi() -> None:
    produk = Kios("P01", "Beras", 5, 10000, 11000)

    with pytest.raises(StokTidakMencukupiError):
        produk.kurangi_stok(10)


def test_tambah_stok_nol() -> None:
    produk = Kios("P01", "Beras", 10, 10000, 11000)

    with pytest.raises(StokTidakValidError):
        produk.tambah_stok(0)


def test_kurangi_stok_nol() -> None:
    produk = Kios("P01", "Beras", 10, 10000, 11000)

    with pytest.raises(StokTidakValidError):
        produk.kurangi_stok(0)


def test_penyebab_error_harga_tetap_tersimpan() -> None:
    with pytest.raises(HargaTidakValidError) as hasil:
        Kios.baca_rupiah("sepuluh ribu")

    assert isinstance(hasil.value.__cause__, ValueError)


def test_transaksi_gagal_mengembalikan_semua_stok() -> None:
    beras = Kios("P01", "Beras", 10, 10000, 11000)
    gula = Kios("P02", "Gula", 5, 12000, 13200)

    with pytest.raises(StokTidakMencukupiError), Kios.transaksi([beras, gula]):
        beras.kurangi_stok(2)
        gula.kurangi_stok(10)

    assert beras.stok == 10
    assert gula.stok == 5


def test_transaksi_berhasil_menyimpan_perubahan_stok() -> None:
    beras = Kios("P01", "Beras", 10, 10000, 11000)
    gula = Kios("P02", "Gula", 5, 12000, 13200)

    with Kios.transaksi([beras, gula]):
        beras.kurangi_stok(2)
        gula.kurangi_stok(1)

    assert beras.stok == 8
    assert gula.stok == 4


def test_terjemahkan_error_stok() -> None:
    galat = StokTidakMencukupiError("Stok kurang")
    assert terjemahkan_galat(galat) == (
        "Stok produk tidak mencukupi untuk transaksi."
    )


def test_terjemahkan_error_margin() -> None:
    galat = MarginKeuntunganTidakTerpenuhiError("Margin kurang")
    assert terjemahkan_galat(galat) == (
        "Harga jual belum memenuhi keuntungan minimum."
    )


def test_terjemahkan_error_data() -> None:
    galat = HargaTidakValidError("Harga salah")
    assert terjemahkan_galat(galat) == (
        "Data produk yang dimasukkan belum benar."
    )


def test_terjemahkan_error_aturan_usaha() -> None:
    galat = AturanUsahaDilanggarError("Aturan dilanggar")
    assert terjemahkan_galat(galat) == (
        "Transaksi melanggar aturan usaha Kios."
    )


def test_terjemahkan_error_umum() -> None:
    galat = RuntimeError("Kesalahan umum")
    assert terjemahkan_galat(galat) == (
        "Terjadi kesalahan yang tidak diketahui."
    )
