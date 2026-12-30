
"""Pengujian lengkap praktikum P06."""

import pytest
from src.alat_tani import AlatTani
from src.pegawai import Pegawai
from src.pegawai_lapangan import PegawaiLapangan
from src.pegawai_penyuluh import PegawaiPenyuluh
from src.pegawai_struktural import PegawaiStruktural
from src.perontok import Perontok
from src.pompa_air import PompaAir
from src.traktor import Traktor

# ============================================================
# PENGUJIAN ALAT TANI
# ============================================================


def test_alat_tani_dapat_dibuat() -> None:
    alat = AlatTani("AT-01", "Cangkul", 50000)

    assert alat.kode == "AT-01"
    assert alat.nama == "Cangkul"
    assert alat.tarif_harian == 50000


@pytest.mark.parametrize("kode", ["", " ", "   "])
def test_alat_tani_menolak_kode_kosong(kode: str) -> None:
    with pytest.raises(ValueError):
        AlatTani(kode, "Cangkul", 50000)


@pytest.mark.parametrize("nama", ["", " ", "   "])
def test_alat_tani_menolak_nama_kosong(nama: str) -> None:
    with pytest.raises(ValueError):
        AlatTani("AT-02", nama, 50000)


@pytest.mark.parametrize("tarif", [10000, 50000, 100000, 5000000])
def test_tarif_wajar(tarif: int) -> None:
    assert AlatTani.tarif_wajar(tarif) is True


@pytest.mark.parametrize("tarif", [9999, 5000001, 0, -100])
def test_tarif_tidak_wajar(tarif: int) -> None:
    assert AlatTani.tarif_wajar(tarif) is False


@pytest.mark.parametrize("tarif", [9999, 5000001, 0])
def test_alat_tani_menolak_tarif_tidak_wajar(tarif: int) -> None:
    with pytest.raises(ValueError):
        AlatTani("AT-03", "Cangkul", tarif)


def test_alat_tani_dari_baris_csv() -> None:
    alat = AlatTani.dari_baris_csv("AT-04|Cangkul|50000")

    assert alat.kode == "AT-04"
    assert alat.nama == "Cangkul"
    assert alat.tarif_harian == 50000


@pytest.mark.parametrize(
    "baris",
    [
        "AT-05|Cangkul",
        "AT-05|Cangkul|50000|Tambahan",
        "",
    ],
)
def test_alat_tani_menolak_format_csv_salah(baris: str) -> None:
    with pytest.raises(ValueError):
        AlatTani.dari_baris_csv(baris)


def test_alat_tani_format_rupiah() -> None:
    assert AlatTani.format_rupiah(150000) == "Rp150.000"


def test_alat_tani_string() -> None:
    alat = AlatTani("AT-06", "Cangkul", 50000)

    assert "[AT-06]" in str(alat)
    assert "Cangkul" in str(alat)


def test_alat_tani_repr() -> None:
    alat = AlatTani("AT-07", "Cangkul", 50000)

    assert repr(alat) == (
        "AlatTani(kode='AT-07', nama='Cangkul', tarif_per_hari=50000)"
    )


def test_alat_tani_sama_berdasarkan_kode() -> None:
    alat_pertama = AlatTani("AT-08", "Cangkul", 50000)
    alat_kedua = AlatTani("AT-08", "Cangkul Besar", 75000)

    assert alat_pertama == alat_kedua


def test_alat_tani_berbeda_kode() -> None:
    alat_pertama = AlatTani("AT-09", "Cangkul", 50000)
    alat_kedua = AlatTani("AT-10", "Cangkul", 50000)

    assert alat_pertama != alat_kedua


def test_alat_tani_dapat_digunakan_sebagai_kunci_dict() -> None:
    alat = AlatTani("AT-11", "Cangkul", 50000)
    data = {alat: "tersedia"}

    assert data[alat] == "tersedia"


@pytest.mark.parametrize(
    ("jumlah_hari", "hasil"),
    [(1, 50000), (2, 100000), (5, 250000)],
)
def test_biaya_sewa_alat_tani(jumlah_hari: int, hasil: int) -> None:
    alat = AlatTani("AT-12", "Cangkul", 50000)

    assert alat.biaya_sewa(jumlah_hari) == hasil


@pytest.mark.parametrize("jumlah_hari", [0, -1, -5])
def test_alat_tani_menolak_hari_sewa_tidak_valid(
    jumlah_hari: int,
) -> None:
    alat = AlatTani("AT-13", "Cangkul", 50000)

    with pytest.raises(ValueError):
        alat.biaya_sewa(jumlah_hari)


@pytest.mark.parametrize(
    ("hari_terlambat", "hasil"),
    [(0, 0), (1, 2500), (2, 5000), (4, 10000)],
)
def test_hitung_denda_alat_tani(
    hari_terlambat: int,
    hasil: int,
) -> None:
    alat = AlatTani("AT-14", "Cangkul", 50000)

    assert alat.hitung_denda(hari_terlambat) == hasil


def test_alat_tani_menolak_denda_negatif() -> None:
    alat = AlatTani("AT-15", "Cangkul", 50000)

    with pytest.raises(ValueError):
        alat.hitung_denda(-1)


# ============================================================
# PENGUJIAN TRAKTOR
# ============================================================


def test_traktor_mewarisi_alat_tani() -> None:
    alat = Traktor("TR-01", "Traktor Kubota", 150000, 8)

    assert isinstance(alat, AlatTani)
    assert alat.tenaga_kuda == 8


def test_biaya_sewa_traktor() -> None:
    alat = Traktor("TR-02", "Traktor Yanmar", 150000, 8)

    assert alat.biaya_sewa(3) == 750000


@pytest.mark.parametrize("tenaga_kuda", [0, -1, -10])
def test_traktor_menolak_tenaga_kuda_tidak_valid(
    tenaga_kuda: int,
) -> None:
    with pytest.raises(ValueError):
        Traktor("TR-03", "Traktor", 150000, tenaga_kuda)


# ============================================================
# PENGUJIAN POMPA AIR
# ============================================================


def test_pompa_air_mewarisi_alat_tani() -> None:
    alat = PompaAir("PA-01", "Pompa Air", 75000, 600)

    assert isinstance(alat, AlatTani)
    assert alat.debit == 600


@pytest.mark.parametrize(
    ("debit", "hasil"),
    [(100, 3), (300, 9), (600, 18), (1000, 30)],
)
def test_konsumsi_solar_pompa_air(debit: int, hasil: int) -> None:
    alat = PompaAir("PA-02", "Pompa Air", 75000, debit)

    assert alat.konsumsi_solar_harian() == hasil


def test_biaya_sewa_pompa_air() -> None:
    alat = PompaAir("PA-03", "Pompa Air", 75000, 600)

    assert alat.biaya_sewa(3) == 603000


@pytest.mark.parametrize("debit", [0, -1, -100])
def test_pompa_air_menolak_debit_tidak_valid(debit: int) -> None:
    with pytest.raises(ValueError):
        PompaAir("PA-04", "Pompa Air", 75000, debit)


def test_pompa_air_dari_baris_csv() -> None:
    alat = PompaAir.dari_baris_csv("PA-05|Pompa Air|75000|600")

    assert alat.kode == "PA-05"
    assert alat.nama == "Pompa Air"
    assert alat.tarif_harian == 75000
    assert alat.debit == 600


@pytest.mark.parametrize(
    "baris",
    [
        "PA-06|Pompa Air|75000",
        "PA-06|Pompa Air|75000|600|Tambahan",
        "",
    ],
)
def test_pompa_air_menolak_format_csv_salah(baris: str) -> None:
    with pytest.raises(ValueError):
        PompaAir.dari_baris_csv(baris)


# ============================================================
# PENGUJIAN PERONTOK
# ============================================================


def test_perontok_mewarisi_alat_tani() -> None:
    alat = Perontok("PR-01", "Mesin Perontok", 200000)

    assert isinstance(alat, AlatTani)


@pytest.mark.parametrize(
    ("jumlah_hari", "hasil"),
    [(1, 400000), (2, 400000), (3, 600000), (5, 1000000)],
)
def test_biaya_sewa_perontok(jumlah_hari: int, hasil: int) -> None:
    alat = Perontok("PR-02", "Mesin Perontok", 200000)

    assert alat.biaya_sewa(jumlah_hari) == hasil


@pytest.mark.parametrize("jumlah_hari", [0, -1, -5])
def test_perontok_menolak_hari_tidak_valid(jumlah_hari: int) -> None:
    alat = Perontok("PR-03", "Mesin Perontok", 200000)

    with pytest.raises(ValueError):
        alat.biaya_sewa(jumlah_hari)


def test_perontok_dari_baris_csv() -> None:
    alat = Perontok.dari_baris_csv("PR-04|Mesin Perontok|200000")

    assert alat.kode == "PR-04"
    assert alat.nama == "Mesin Perontok"
    assert alat.tarif_harian == 200000


@pytest.mark.parametrize(
    "baris",
    [
        "PR-05|Mesin Perontok",
        "PR-05|Mesin Perontok|200000|Tambahan",
        "",
    ],
)
def test_perontok_menolak_format_csv_salah(baris: str) -> None:
    with pytest.raises(ValueError):
        Perontok.dari_baris_csv(baris)


# ============================================================
# PENGUJIAN PEGAWAI
# ============================================================


def test_pegawai_dapat_dibuat() -> None:
    pegawai = Pegawai("19800101", "Budi", 3000000)

    assert pegawai.nip == "19800101"
    assert pegawai.nama == "Budi"
    assert pegawai.gaji_pokok == 3000000


@pytest.mark.parametrize("nip", ["", " ", "   "])
def test_pegawai_menolak_nip_kosong(nip: str) -> None:
    with pytest.raises(ValueError):
        Pegawai(nip, "Budi", 3000000)


@pytest.mark.parametrize("nama", ["", " ", "   "])
def test_pegawai_menolak_nama_kosong(nama: str) -> None:
    with pytest.raises(ValueError):
        Pegawai("19800102", nama, 3000000)


@pytest.mark.parametrize("gaji", [0, -1, -100000])
def test_pegawai_menolak_gaji_tidak_valid(gaji: int) -> None:
    with pytest.raises(ValueError):
        Pegawai("19800103", "Budi", gaji)


@pytest.mark.parametrize(
    ("tunjangan", "hasil"),
    [(0, 3000000), (500000, 3500000), (1000000, 4000000)],
)
def test_hitung_penghasilan_pegawai(tunjangan: int, hasil: int) -> None:
    pegawai = Pegawai("19800104", "Budi", 3000000)

    assert pegawai.hitung_penghasilan(tunjangan) == hasil


def test_pegawai_menolak_tunjangan_negatif() -> None:
    pegawai = Pegawai("19800105", "Budi", 3000000)

    with pytest.raises(ValueError):
        pegawai.hitung_penghasilan(-1)


def test_pegawai_repr() -> None:
    pegawai = Pegawai("19800106", "Budi", 3000000)

    assert repr(pegawai) == (
        "Pegawai(nip='19800106', nama='Budi', gaji_pokok=3000000)"
    )


def test_pegawai_string() -> None:
    pegawai = Pegawai("19800107", "Budi", 3000000)

    assert "[19800107]" in str(pegawai)
    assert "Budi" in str(pegawai)


def test_pegawai_sama_berdasarkan_nip() -> None:
    pertama = Pegawai("19800108", "Budi", 3000000)
    kedua = Pegawai("19800108", "Andi", 4000000)

    assert pertama == kedua


def test_pegawai_berbeda_nip() -> None:
    pertama = Pegawai("19800109", "Budi", 3000000)
    kedua = Pegawai("19800110", "Budi", 3000000)

    assert pertama != kedua


def test_pegawai_dapat_digunakan_sebagai_kunci_dict() -> None:
    pegawai = Pegawai("19800111", "Budi", 3000000)
    data = {pegawai: "aktif"}

    assert data[pegawai] == "aktif"


# ============================================================
# PENGUJIAN PEGAWAI STRUKTURAL
# ============================================================


def test_pegawai_struktural_mewarisi_pegawai() -> None:
    pegawai = PegawaiStruktural(
        "19800201",
        "Andi",
        4000000,
        1000000,
    )

    assert isinstance(pegawai, Pegawai)
    assert pegawai.tunjangan_jabatan == 1000000


@pytest.mark.parametrize(
    ("tunjangan", "hasil"),
    [(0, 5000000), (500000, 5500000)],
)
def test_penghasilan_pegawai_struktural(
    tunjangan: int,
    hasil: int,
) -> None:
    pegawai = PegawaiStruktural(
        "19800202",
        "Andi",
        4000000,
        1000000,
    )

    assert pegawai.hitung_penghasilan(tunjangan) == hasil


def test_pegawai_struktural_menolak_tunjangan_negatif() -> None:
    with pytest.raises(ValueError):
        PegawaiStruktural("19800203", "Andi", 4000000, -1)


# ============================================================
# PENGUJIAN PEGAWAI LAPANGAN
# ============================================================


def test_pegawai_lapangan_mewarisi_pegawai() -> None:
    pegawai = PegawaiLapangan(
        "19800301",
        "Dedi",
        3000000,
        150000,
        20,
    )

    assert isinstance(pegawai, Pegawai)
    assert pegawai.upah_per_hari == 150000
    assert pegawai.hari_kerja == 20


@pytest.mark.parametrize(
    ("hari_kerja", "tunjangan", "hasil"),
    [(20, 0, 3000000), (22, 500000, 3800000)],
)
def test_penghasilan_pegawai_lapangan(
    hari_kerja: int,
    tunjangan: int,
    hasil: int,
) -> None:
    pegawai = PegawaiLapangan(
        "19800302",
        "Dedi",
        3000000,
        150000,
        hari_kerja,
    )

    assert pegawai.hitung_penghasilan(tunjangan) == hasil


@pytest.mark.parametrize(
    ("upah", "hari"),
    [(0, 20), (-1, 20), (150000, -1)],
)
def test_pegawai_lapangan_menolak_data_tidak_valid(
    upah: int,
    hari: int,
) -> None:
    with pytest.raises(ValueError):
        PegawaiLapangan("19800303", "Dedi", 3000000, upah, hari)


# ============================================================
# PENGUJIAN PEGAWAI PENYULUH
# ============================================================


def test_pegawai_penyuluh_mewarisi_pegawai() -> None:
    pegawai = PegawaiPenyuluh(
        "19800401",
        "Rudi",
        3500000,
        750000,
    )

    assert isinstance(pegawai, Pegawai)
    assert pegawai.insentif_penyuluhan == 750000


@pytest.mark.parametrize(
    ("tunjangan", "hasil"),
    [(0, 4250000), (250000, 4500000)],
)
def test_penghasilan_pegawai_penyuluh(
    tunjangan: int,
    hasil: int,
) -> None:
    pegawai = PegawaiPenyuluh(
        "19800402",
        "Rudi",
        3500000,
        750000,
    )

    assert pegawai.hitung_penghasilan(tunjangan) == hasil


def test_pegawai_penyuluh_menolak_insentif_negatif() -> None:
    with pytest.raises(ValueError):
        PegawaiPenyuluh("19800403", "Rudi", 3500000, -1)
