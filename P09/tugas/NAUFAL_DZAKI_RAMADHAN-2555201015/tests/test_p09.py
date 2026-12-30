"""Pengujian fitur P09 sistem penyewaan alat tani."""

import pytest
from src.model.alat_tani import AlatTani
from src.model.daftar_harga import DaftarHarga
from src.model.gerobak_dorong import GerobakDorong
from src.model.perontok import Perontok
from src.model.pompa_air import PompaAir
from src.model.sewa import Sewa
from src.model.sewaan import Sewaan
from src.model.status_sewa import StatusSewa
from src.model.traktor import Traktor
from src.ui.perintah_konsol import PerintahKonsol


@pytest.fixture
def daftar_alat() -> list[Sewaan]:
    """Menyediakan beberapa objek yang memenuhi kontrak Sewaan."""
    return [
        Traktor("TR-01", "Traktor Kubota", 150_000, 8),
        PompaAir("PA-01", "Pompa Air", 75_000, 600),
        Perontok("PR-01", "Mesin Perontok", 200_000),
        GerobakDorong("GD-01", "Gerobak Dorong", 50_000),
    ]


def test_alat_tani_merupakan_class_abstrak() -> None:
    with pytest.raises(TypeError):
        AlatTani("AT-01", "Cangkul", 20_000)


def test_traktor_memenuhi_kontrak_sewaan() -> None:
    alat = Traktor("TR-01", "Traktor", 150_000, 8)
    assert isinstance(alat, Sewaan)


def test_pompa_air_memenuhi_kontrak_sewaan() -> None:
    alat = PompaAir("PA-01", "Pompa Air", 75_000, 600)
    assert isinstance(alat, Sewaan)


def test_perontok_memenuhi_kontrak_sewaan() -> None:
    alat = Perontok("PR-01", "Perontok", 200_000)
    assert isinstance(alat, Sewaan)


def test_gerobak_dorong_memenuhi_kontrak_sewaan() -> None:
    gerobak = GerobakDorong("GD-01", "Gerobak", 50_000)
    assert isinstance(gerobak, Sewaan)


def test_gerobak_dorong_bukan_turunan_alat_tani() -> None:
    gerobak = GerobakDorong("GD-01", "Gerobak", 50_000)
    assert not isinstance(gerobak, AlatTani)


def test_daftar_harga_menerima_gerobak_dorong() -> None:
    gerobak = GerobakDorong("GD-01", "Gerobak", 50_000)
    daftar = DaftarHarga([gerobak])
    assert daftar.biaya_semua(2) == [("Gerobak", 100_000)]


def test_daftar_harga_menerima_berbagai_objek(
    daftar_alat: list[Sewaan],
) -> None:
    daftar = DaftarHarga(daftar_alat)
    assert len(daftar.biaya_semua(2)) == 4


def test_biaya_sewa_traktor() -> None:
    traktor = Traktor("TR-01", "Traktor", 150_000, 8)
    assert traktor.biaya_sewa(2) == 500_000


def test_biaya_sewa_pompa_air() -> None:
    pompa = PompaAir("PA-01", "Pompa Air", 75_000, 600)
    assert pompa.biaya_sewa(2) == 402_000


def test_perontok_minimum_ditagih_dua_hari() -> None:
    perontok = Perontok("PR-01", "Perontok", 200_000)
    assert perontok.biaya_sewa(1) == 400_000


def test_perontok_tiga_hari() -> None:
    perontok = Perontok("PR-02", "Perontok", 200_000)
    assert perontok.biaya_sewa(3) == 600_000


def test_traktor_biaya_sewa_satu_hari() -> None:
    alat = Traktor("TR-10", "Traktor", 150_000, 8)
    assert alat.biaya_sewa(1) == 250_000


def test_pompa_air_biaya_sewa_satu_hari() -> None:
    alat = PompaAir("PA-10", "Pompa Air", 75_000, 600)
    assert alat.biaya_sewa(1) == 201_000


def test_perontok_biaya_sewa_satu_hari() -> None:
    alat = Perontok("PR-10", "Perontok", 200_000)
    assert alat.biaya_sewa(1) == 400_000


def test_traktor_biaya_sewa_tiga_hari() -> None:
    alat = Traktor("TR-20", "Traktor", 150_000, 8)
    assert alat.biaya_sewa(3) == 750_000


def test_pompa_air_biaya_sewa_tiga_hari() -> None:
    alat = PompaAir("PA-20", "Pompa Air", 75_000, 600)
    assert alat.biaya_sewa(3) == 603_000


def test_perontok_biaya_sewa_tiga_hari() -> None:
    alat = Perontok("PR-20", "Perontok", 200_000)
    assert alat.biaya_sewa(3) == 600_000


def test_gerobak_dorong_biaya_sewa_tiga_hari() -> None:
    alat = GerobakDorong("GD-10", "Gerobak", 50_000)
    assert alat.biaya_sewa(3) == 150_000


def test_status_awal_sewa_dipesan() -> None:
    transaksi = Sewa("SW-001")
    assert transaksi.status == StatusSewa.DIPESAN


def test_status_sewa_dapat_diubah() -> None:
    transaksi = Sewa("SW-002")
    transaksi.ubah_status(StatusSewa.BERJALAN)
    assert transaksi.status == StatusSewa.BERJALAN


def test_status_sewa_selesai() -> None:
    transaksi = Sewa("SW-003")
    transaksi.ubah_status(StatusSewa.SELESAI)
    assert transaksi.status == StatusSewa.SELESAI


def test_status_sewa_tidak_valid() -> None:
    with pytest.raises(ValueError):
        StatusSewa("seleai")


def test_status_selesai_tidak_boleh_diubah() -> None:
    transaksi = Sewa("SW-004")
    transaksi.ubah_status(StatusSewa.SELESAI)
    with pytest.raises(ValueError):
        transaksi.ubah_status(StatusSewa.BATAL)


def test_menambahkan_alat_ke_transaksi() -> None:
    transaksi = Sewa("SW-005")
    pompa = PompaAir("PA-01", "Pompa Air", 75_000, 600)
    transaksi.tambah_alat(pompa, 2)
    assert len(transaksi.daftar_alat) == 1


def test_total_biaya_transaksi() -> None:
    transaksi = Sewa("SW-006")
    pompa = PompaAir("PA-01", "Pompa Air", 75_000, 600)
    transaksi.tambah_alat(pompa, 2)
    assert transaksi.total_biaya() == 402_000


def test_transaksi_selesai_menolak_penambahan_alat() -> None:
    transaksi = Sewa("SW-007")
    pompa = PompaAir("PA-01", "Pompa Air", 75_000, 600)
    transaksi.ubah_status(StatusSewa.SELESAI)
    with pytest.raises(ValueError):
        transaksi.tambah_alat(pompa, 2)


def test_transaksi_batal_menolak_penambahan_alat() -> None:
    transaksi = Sewa("SW-008")
    pompa = PompaAir("PA-01", "Pompa Air", 75_000, 600)
    transaksi.ubah_status(StatusSewa.BATAL)
    with pytest.raises(ValueError):
        transaksi.tambah_alat(pompa, 2)


def test_jumlah_hari_transaksi_tidak_valid() -> None:
    transaksi = Sewa("SW-009")
    pompa = PompaAir("PA-01", "Pompa Air", 75_000, 600)
    with pytest.raises(ValueError):
        transaksi.tambah_alat(pompa, 0)


def test_kode_transaksi_kosong_ditolak() -> None:
    with pytest.raises(ValueError):
        Sewa("")


def test_daftar_harga_kosong_ditolak() -> None:
    with pytest.raises(ValueError):
        DaftarHarga([])


def test_gerobak_dorong_jumlah_hari_nol_ditolak() -> None:
    alat = GerobakDorong("GD-11", "Gerobak", 50_000)
    with pytest.raises(ValueError):
        alat.biaya_sewa(0)


def test_gerobak_dorong_kode_kosong_ditolak() -> None:
    with pytest.raises(ValueError):
        GerobakDorong("", "Gerobak", 50_000)


def test_gerobak_dorong_nama_kosong_ditolak() -> None:
    with pytest.raises(ValueError):
        GerobakDorong("GD-12", "", 50_000)


def test_gerobak_dorong_tarif_nol_ditolak() -> None:
    with pytest.raises(ValueError):
        GerobakDorong("GD-13", "Gerobak", 0)


def test_traktor_tenaga_kuda_negatif_ditolak() -> None:
    with pytest.raises(ValueError):
        Traktor("TR-11", "Traktor", 150_000, -1)


def test_pompa_air_debit_negatif_ditolak() -> None:
    with pytest.raises(ValueError):
        PompaAir("PA-11", "Pompa Air", 75_000, -1)


def test_transaksi_menolak_objek_bukan_sewaan() -> None:
    transaksi = Sewa("SW-010")
    with pytest.raises(TypeError):
        transaksi.tambah_alat(object(), 1)  # type: ignore[arg-type]


def test_transaksi_menolak_status_asing() -> None:
    transaksi = Sewa("SW-011")
    with pytest.raises(TypeError):
        transaksi.ubah_status("selesai")  # type: ignore[arg-type]


def test_transaksi_batal_tidak_bisa_diubah_status() -> None:
    transaksi = Sewa("SW-012")
    transaksi.ubah_status(StatusSewa.BATAL)
    with pytest.raises(ValueError):
        transaksi.ubah_status(StatusSewa.BERJALAN)


def test_transaksi_menerima_gerobak_dorong() -> None:
    transaksi = Sewa("SW-013")
    alat = GerobakDorong("GD-15", "Gerobak", 50_000)
    transaksi.tambah_alat(alat, 2)
    assert transaksi.total_biaya() == 100_000


def test_daftar_harga_total_seluruh_alat(
    daftar_alat: list[Sewaan],
) -> None:
    daftar = DaftarHarga(daftar_alat)
    assert daftar.total_bila_semua_disewa(2) == 1_402_000


def test_daftar_harga_memilih_alat_termurah(
    daftar_alat: list[Sewaan],
) -> None:
    daftar = DaftarHarga(daftar_alat)
    assert daftar.termurah(1).nama == "Gerobak Dorong"


def test_daftar_harga_mencari_kode() -> None:
    alat = GerobakDorong("GD-16", "Gerobak", 50_000)
    daftar = DaftarHarga([alat])
    assert daftar.biaya_berdasarkan_kode("GD-16", 2) == (
        "Gerobak",
        100_000,
    )


def test_daftar_harga_kode_tidak_ditemukan() -> None:
    alat = GerobakDorong("GD-17", "Gerobak", 50_000)
    daftar = DaftarHarga([alat])
    with pytest.raises(KeyError):
        daftar.biaya_berdasarkan_kode("GD-99", 2)


def test_daftar_harga_menyalin_daftar() -> None:
    alat = GerobakDorong("GD-18", "Gerobak", 50_000)
    daftar_awal = [alat]
    daftar = DaftarHarga(daftar_awal)
    daftar_awal.clear()
    assert daftar.biaya_semua(2) == [("Gerobak", 100_000)]


def test_perintah_konsol_bantuan(
    daftar_alat: list[Sewaan],
) -> None:
    penerjemah = PerintahKonsol(DaftarHarga(daftar_alat))
    assert "daftar <hari>" in penerjemah.jalankan("bantuan")


def test_perintah_konsol_daftar(
    daftar_alat: list[Sewaan],
) -> None:
    penerjemah = PerintahKonsol(DaftarHarga(daftar_alat))
    assert "Traktor Kubota" in penerjemah.jalankan("daftar 2")


def test_perintah_konsol_harga(
    daftar_alat: list[Sewaan],
) -> None:
    penerjemah = PerintahKonsol(DaftarHarga(daftar_alat))
    assert "Rp500.000" in penerjemah.jalankan("harga TR-01 2")


def test_perintah_konsol_termurah(
    daftar_alat: list[Sewaan],
) -> None:
    penerjemah = PerintahKonsol(DaftarHarga(daftar_alat))
    assert "Gerobak Dorong" in penerjemah.jalankan("termurah 1")


def test_perintah_konsol_hari_negatif(
    daftar_alat: list[Sewaan],
) -> None:
    penerjemah = PerintahKonsol(DaftarHarga(daftar_alat))
    assert "bilangan bulat positif" in penerjemah.jalankan("daftar -1")


def test_perintah_konsol_kosong(
    daftar_alat: list[Sewaan],
) -> None:
    penerjemah = PerintahKonsol(DaftarHarga(daftar_alat))
    assert penerjemah.jalankan("") == "Perintah tidak boleh kosong."
