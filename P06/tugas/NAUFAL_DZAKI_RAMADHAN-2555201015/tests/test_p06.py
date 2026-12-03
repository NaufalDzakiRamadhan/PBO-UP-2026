
"""Pengujian kelas turunan pada praktikum P06."""

import pytest

from src.alat_tani import AlatTani
from src.traktor import Traktor
from src.pompa_air import PompaAir
from src.perontok import Perontok


def test_traktor_mewarisi_alat_tani() -> None:
    alat = Traktor("TR-01", "Traktor Kubota", 150000, 8)

    assert isinstance(alat, AlatTani)
    assert alat.tenaga_kuda == 8


def test_biaya_sewa_traktor() -> None:
    alat = Traktor("TR-02", "Traktor Yanmar", 150000, 8)

    assert alat.biaya_sewa(3) == 750000


def test_pompa_air_mewarisi_alat_tani() -> None:
    alat = PompaAir("PA-01", "Pompa Air", 75000, 600)

    assert isinstance(alat, AlatTani)
    assert alat.debit == 600


def test_konsumsi_solar_pompa_air() -> None:
    alat = PompaAir("PA-02", "Pompa Air", 75000, 600)

    assert alat.konsumsi_solar_harian() == 18


def test_biaya_sewa_pompa_air() -> None:
    alat = PompaAir("PA-03", "Pompa Air", 75000, 600)

    assert alat.biaya_sewa(3) == 603000


def test_perontok_mewarisi_alat_tani() -> None:
    alat = Perontok("PR-01", "Mesin Perontok", 200000)

    assert isinstance(alat, AlatTani)


def test_minimum_sewa_perontok() -> None:
    alat = Perontok("PR-02", "Mesin Perontok", 200000)

    assert alat.biaya_sewa(1) == 400000
    assert alat.biaya_sewa(3) == 600000


def test_perontok_menolak_nol_hari() -> None:
    alat = Perontok("PR-03", "Mesin Perontok", 200000)

    with pytest.raises(ValueError):
        alat.biaya_sewa(0)


def test_traktor_menolak_tenaga_kuda_nol() -> None:
    with pytest.raises(ValueError):
        Traktor("TR-03", "Traktor", 150000, 0)


def test_pompa_air_menolak_debit_nol() -> None:
    with pytest.raises(ValueError):
        PompaAir("PA-04", "Pompa Air", 75000, 0)
