import pytest
from src.model.alat_tani import AlatTani
from src.model.galat import (
    AlatSudahAdaDalamSewa,
    BarisPendataanRusak,
    BatasAlatTerlampaui,
    DataTidakValid,
    HariTidakValid,
    NikTidakValid,
    SipalaError,
    TarifTidakValid,
    TeleponTidakValid,
    TransaksiTerkunci,
)


def test_tarif_tidak_valid_memiliki_penyebab() -> None:
    with pytest.raises(TarifTidakValid) as hasil:
        AlatTani.baca_rupiah("seratus")

    assert isinstance(hasil.value.__cause__, ValueError)


def test_galat_data_merupakan_sipala_error() -> None:
    assert issubclass(DataTidakValid, SipalaError)


def test_semua_galat_data_mewarisi_data_tidak_valid() -> None:
    assert issubclass(TarifTidakValid, DataTidakValid)
    assert issubclass(NikTidakValid, DataTidakValid)
    assert issubclass(HariTidakValid, DataTidakValid)
    assert issubclass(TeleponTidakValid, DataTidakValid)
    assert issubclass(BarisPendataanRusak, DataTidakValid)


def test_galat_aturan_usaha_mewarisi_sipala_error() -> None:
    assert issubclass(AlatSudahAdaDalamSewa, SipalaError)
    assert issubclass(BatasAlatTerlampaui, SipalaError)
    assert issubclass(TransaksiTerkunci, SipalaError)
