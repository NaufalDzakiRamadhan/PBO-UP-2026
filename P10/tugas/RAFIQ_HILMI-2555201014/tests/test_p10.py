
import pytest
from src.model.alat_tani import AlatTani
from src.model.galat import (
    AlatSudahAdaDalamSewa,
    AturanUsahaDilanggar,
    BatasAlatTerlampaui,
    DataTidakValid,
    TarifTidakValid,
    TransaksiTerkunci,
)
from src.model.gerobak_dorong import GerobakDorong
from src.model.sewa import Sewa
from src.model.status_sewa import StatusSewa


def test_cabang_galat_dapat_dibedakan() -> None:
    assert issubclass(DataTidakValid, ValueError)
    assert not issubclass(AturanUsahaDilanggar, ValueError)


def test_baca_rupiah_menyimpan_penyebab_galat() -> None:
    with pytest.raises(TarifTidakValid) as hasil:
        AlatTani.baca_rupiah("Rpabc")

    assert isinstance(hasil.value.__cause__, ValueError)


def test_transaksi_mengembalikan_daftar_alat_jika_gagal() -> None:
    sewa = Sewa("S001")
    alat_awal = GerobakDorong("G001", "Gerobak", 50000)
    alat_baru = GerobakDorong("G002", "Gerobak Kedua", 60000)

    sewa.tambah_alat(alat_awal)
    sewa.ubah_status(StatusSewa.BERJALAN)

    with pytest.raises(RuntimeError), sewa.transaksi():
        sewa.tambah_alat(alat_baru)
        sewa.ubah_status(StatusSewa.SELESAI)
        raise RuntimeError("Simulasi kegagalan transaksi")

    assert sewa._alat == [alat_awal]
    assert sewa.status == StatusSewa.BERJALAN


def test_alat_dengan_kode_sama_ditolak() -> None:
    sewa = Sewa("S002")
    alat_pertama = GerobakDorong("G001", "Gerobak", 50000)
    alat_kedua = GerobakDorong("G001", "Gerobak Lain", 60000)

    sewa.tambah_alat(alat_pertama)

    with pytest.raises(AlatSudahAdaDalamSewa):
        sewa.tambah_alat(alat_kedua)


def test_batas_maksimal_sepuluh_alat() -> None:
    sewa = Sewa("S003")

    for nomor in range(10):
        alat = GerobakDorong(
            f"G{nomor:03}",
            f"Gerobak {nomor}",
            50000,
        )
        sewa.tambah_alat(alat)

    alat_ke_sebelas = GerobakDorong("G010", "Gerobak 10", 50000)

    with pytest.raises(BatasAlatTerlampaui):
        sewa.tambah_alat(alat_ke_sebelas)


def test_status_selesai_tidak_boleh_diubah() -> None:
    sewa = Sewa("S004")
    sewa.ubah_status(StatusSewa.SELESAI)

    with pytest.raises(TransaksiTerkunci):
        sewa.ubah_status(StatusSewa.BATAL)
