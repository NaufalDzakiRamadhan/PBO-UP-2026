"""Pengujian untuk kelas Kios."""

from typing import Any, cast

import pytest
from src.model.galat_kios import (
    BarisPendataanKiosTidakValid,
    DataKiosTidakValid,
    HargaProdukTidakValid,
    KodeProdukTidakValid,
    StokProdukTidakValid,
)
from src.model.kios import Kios
from src.model.penerjemah_galat import terjemahkan_galat


def buat_produk() -> Kios:
    """Membuat produk untuk kebutuhan pengujian."""
    return Kios("BR-01", "Beras", 100_000, 110_000, 10)


def test_produk_bisa_dibuat() -> None:
    produk = buat_produk()
    assert produk.kode == "BR-01"
    assert produk.nama == "Beras"
    assert produk.stok == 10


def test_nama_dan_kode_dibersihkan() -> None:
    produk = Kios(" BR-01 ", " Beras ", 100_000, 110_000, 5)
    assert produk.kode == "BR-01"
    assert produk.nama == "Beras"


def test_harga_jual_wajar() -> None:
    assert Kios.harga_jual_wajar(100_000, 110_000) is True


def test_harga_jual_tidak_wajar() -> None:
    assert Kios.harga_jual_wajar(100_000, 109_000) is False


def test_harga_modal_nol_ditolak() -> None:
    with pytest.raises(HargaProdukTidakValid):
        Kios("BR-01", "Beras", 0, 110_000, 5)


def test_harga_jual_di_bawah_margin_ditolak() -> None:
    with pytest.raises(HargaProdukTidakValid):
        Kios("BR-01", "Beras", 100_000, 105_000, 5)


def test_stok_minus_ditolak() -> None:
    with pytest.raises(StokProdukTidakValid):
        Kios("BR-01", "Beras", 100_000, 110_000, -1)


def test_kode_kosong_ditolak() -> None:
    with pytest.raises(KodeProdukTidakValid):
        Kios("   ", "Beras", 100_000, 110_000, 5)


def test_nama_kosong_ditolak() -> None:
    with pytest.raises(KodeProdukTidakValid):
        Kios("BR-01", "   ", 100_000, 110_000, 5)


def test_tambah_stok() -> None:
    produk = buat_produk()
    produk.tambah_stok(3)
    assert produk.stok == 13


def test_tambah_stok_nol_ditolak() -> None:
    produk = buat_produk()
    with pytest.raises(StokProdukTidakValid):
        produk.tambah_stok(0)


def test_konstruktor_dari_baris_csv() -> None:
    produk = Kios.dari_baris_csv("BR-01;Beras;100000;110000;8")
    assert produk.kode == "BR-01"
    assert produk.harga_jual == 110_000
    assert produk.stok == 8


def test_csv_dengan_bagian_kurang_ditolak() -> None:
    with pytest.raises(BarisPendataanKiosTidakValid):
        Kios.dari_baris_csv("BR-01;Beras;100000;110000")


def test_csv_harga_bukan_angka_ditolak() -> None:
    with pytest.raises(BarisPendataanKiosTidakValid):
        Kios.dari_baris_csv("BR-01;Beras;seratus;110000;8")


def test_csv_menyimpan_penyebab_error() -> None:
    with pytest.raises(BarisPendataanKiosTidakValid) as hasil:
        Kios.dari_baris_csv("BR-01;Beras;seratus;110000;8")

    assert isinstance(hasil.value.__cause__, ValueError)


def test_nilai_persediaan() -> None:
    produk = buat_produk()
    assert produk.nilai_persediaan() == 1_000_000


def test_format_rupiah() -> None:
    assert Kios.format_rupiah(1_250_000) == "Rp1.250.000"


def test_keterangan_produk() -> None:
    produk = buat_produk()
    assert "[BR-01] Beras" in produk.keterangan()


def test_pencacah_naik_dengan_selisih() -> None:
    awal = Kios.jumlah_terdaftar()
    Kios("BR-90", "Produk Uji 1", 10_000, 11_000, 1)
    Kios("BR-91", "Produk Uji 2", 10_000, 11_000, 1)
    assert Kios.jumlah_terdaftar() == awal + 2


def test_transaksi_berhasil_mempertahankan_perubahan() -> None:
    produk = buat_produk()

    with produk.transaksi():
        produk.tambah_stok(5)

    assert produk.stok == 15


def test_transaksi_gagal_mengembalikan_stok() -> None:
    produk = buat_produk()

    with pytest.raises(RuntimeError), produk.transaksi():
        produk.tambah_stok(5)
        raise RuntimeError("Transaksi gagal.")

    assert produk.stok == 10


def test_transaksi_meneruskan_exception() -> None:
    produk = buat_produk()

    with pytest.raises(StokProdukTidakValid), produk.transaksi():
        produk.tambah_stok(0)

    assert produk.stok == 10


def test_transaksi_membatalkan_seluruh_perubahan() -> None:
    produk = buat_produk()

    with pytest.raises(RuntimeError), produk.transaksi():
        produk.tambah_stok(5)
        produk.tambah_stok(10)
        produk.tambah_stok(20)
        raise RuntimeError("Batalkan transaksi.")

    assert produk.stok == 10


def test_penerjemah_galat_baris_rusak() -> None:
    pesan = terjemahkan_galat(
        BarisPendataanKiosTidakValid("Format salah")
    )
    assert "Data produk tidak dapat dibaca" in pesan


def test_penerjemah_galat_data_tidak_valid() -> None:
    pesan = terjemahkan_galat(DataKiosTidakValid("Data salah"))
    assert "Data produk tidak valid" in pesan


def test_penerjemah_galat_umum() -> None:
    pesan = terjemahkan_galat(RuntimeError("Kesalahan"))
    assert "tidak terduga" in pesan


def test_kode_bukan_teks_ditolak() -> None:
    with pytest.raises(KodeProdukTidakValid):
        Kios(cast(Any, 123), "Beras", 100_000, 110_000, 5)


def test_nama_bukan_teks_ditolak() -> None:
    with pytest.raises(KodeProdukTidakValid):
        Kios("BR-01", cast(Any, None), 100_000, 110_000, 5)


def test_harga_modal_bukan_angka_ditolak() -> None:
    with pytest.raises(HargaProdukTidakValid):
        Kios("BR-01", "Beras", cast(Any, "seratus"), 110_000, 5)


def test_harga_jual_bukan_angka_ditolak() -> None:
    with pytest.raises(HargaProdukTidakValid):
        Kios("BR-01", "Beras", 100_000, cast(Any, "mahal"), 5)


def test_stok_bukan_angka_ditolak() -> None:
    with pytest.raises(StokProdukTidakValid):
        Kios("BR-01", "Beras", 100_000, 110_000, cast(Any, "banyak"))


def test_harga_jual_wajar_menolak_tipe_salah() -> None:
    assert Kios.harga_jual_wajar(cast(Any, "100000"), 110_000) is False
    assert Kios.harga_jual_wajar(100_000, cast(Any, None)) is False
    assert Kios.harga_jual_wajar(True, 110_000) is False


def test_format_rupiah_menolak_tipe_salah() -> None:
    with pytest.raises(DataKiosTidakValid):
        Kios.format_rupiah(cast(Any, "seratus"))


def test_daftar_rapi_menolak_bukan_list() -> None:
    with pytest.raises(DataKiosTidakValid):
        Kios.daftar_rapi(cast(Any, "Beras"))


def test_daftar_rapi_menolak_item_bukan_kios() -> None:
    with pytest.raises(DataKiosTidakValid):
        Kios.daftar_rapi(cast(Any, ["Beras"]))
