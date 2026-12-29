"""Pengujian hierarki galat Kios dan penerjemahnya."""

import pytest
from src.model.galat_kios import (
    AturanKiosDilanggar,
    BarisPendataanKiosTidakValid,
    DataKiosTidakValid,
    HargaProdukTidakValid,
    KiosError,
    KodeProdukTidakValid,
    StokProdukTidakValid,
    StokTidakCukup,
    TransaksiKiosGagal,
)
from src.model.penerjemah_galat import terjemahkan_galat

CABANG_DATA: list[type[KiosError]] = [
    DataKiosTidakValid,
    KodeProdukTidakValid,
    HargaProdukTidakValid,
    StokProdukTidakValid,
    BarisPendataanKiosTidakValid,
]
CABANG_ATURAN: list[type[KiosError]] = [
    AturanKiosDilanggar,
    StokTidakCukup,
    TransaksiKiosGagal,
]


@pytest.mark.parametrize("galat", CABANG_DATA + CABANG_ATURAN)
def test_semua_galat_berinduk_kios_error(galat: type[KiosError]) -> None:
    assert issubclass(galat, KiosError)


@pytest.mark.parametrize("galat", CABANG_DATA)
def test_cabang_data_mewarisi_value_error(galat: type[KiosError]) -> None:
    assert issubclass(galat, DataKiosTidakValid)
    assert issubclass(galat, ValueError)


@pytest.mark.parametrize("galat", CABANG_ATURAN)
def test_cabang_aturan_bukan_value_error(galat: type[KiosError]) -> None:
    assert issubclass(galat, AturanKiosDilanggar)
    assert not issubclass(galat, ValueError)


def test_dua_cabang_saling_terpisah() -> None:
    assert not issubclass(DataKiosTidakValid, AturanKiosDilanggar)
    assert not issubclass(AturanKiosDilanggar, DataKiosTidakValid)


@pytest.mark.parametrize(
    ("galat", "potongan_pesan"),
    [
        (BarisPendataanKiosTidakValid("x"), "tidak dapat dibaca"),
        (KodeProdukTidakValid("x"), "tidak valid"),
        (HargaProdukTidakValid("x"), "tidak valid"),
        (StokProdukTidakValid("x"), "tidak valid"),
        (StokTidakCukup("x"), "aturan usaha"),
        (TransaksiKiosGagal("x"), "aturan usaha"),
        (KiosError("x"), "sistem kios"),
        (RuntimeError("x"), "tidak terduga"),
    ],
)
def test_penerjemah_galat(galat: Exception, potongan_pesan: str) -> None:
    assert potongan_pesan in terjemahkan_galat(galat)