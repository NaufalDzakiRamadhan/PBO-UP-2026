import pytest
from src.format_nilai import sebagai_teks
from src.model.alat_tani import AlatTani
from src.model.daftar_harga import DaftarHarga
from src.model.perontok import Perontok
from src.model.pompa_air import PompaAir
from src.model.traktor import Traktor
from src.ui.perintah_konsol import PerintahKonsol


@pytest.fixture
def daftar_alat() -> list[AlatTani]:
    return [
        Traktor("TR-01", "Traktor Roda Dua Kubota", 150000, 8),
        PompaAir("PA-01", "Pompa Air 3 Inci", 75000, 600),
        Perontok("PR-01", "Mesin Perontok Padi", 200000),
    ]


def test_biaya_semua(daftar_alat: list[AlatTani]) -> None:
    daftar = DaftarHarga(daftar_alat)

    hasil = daftar.biaya_semua(3)

    assert hasil == [
        ("Traktor Roda Dua Kubota", 750000),
        ("Pompa Air 3 Inci", 603000),
        ("Mesin Perontok Padi", 600000),
    ]


def test_termurah(daftar_alat: list[AlatTani]) -> None:
    daftar = DaftarHarga(daftar_alat)

    hasil = daftar.termurah(3)

    assert hasil.nama == "Mesin Perontok Padi"


def test_total_bila_semua_disewa(daftar_alat: list[AlatTani]) -> None:
    daftar = DaftarHarga(daftar_alat)

    assert daftar.total_bila_semua_disewa(3) == 1953000


def test_daftar_kosong_ditolak() -> None:
    with pytest.raises(ValueError):
        DaftarHarga([])

class Penggiling(AlatTani):
    """Merepresentasikan mesin penggiling hasil pertanian."""

    def biaya_sewa(self, jumlah_hari: int) -> int:
        """Menghitung biaya sewa ditambah biaya layanan."""
        return super().biaya_sewa(jumlah_hari) + 50_000


def test_daftar_harga_menerima_penggiling() -> None:
    penggiling = Penggiling(
        "PG-01",
        "Mesin Penggiling Padi",
        100_000,
    )

    daftar = DaftarHarga([penggiling])

    assert daftar.biaya_semua(2) == [
        ("Mesin Penggiling Padi", 250_000)
    ]


def test_total_daftar_harga_dengan_penggiling() -> None:
    penggiling = Penggiling(
        "PG-01",
        "Mesin Penggiling Padi",
        100_000,
    )

    daftar = DaftarHarga([penggiling])

    assert daftar.total_bila_semua_disewa(2) == 250_000


def test_penggiling_dapat_dipilih_sebagai_termurah() -> None:
    penggiling = Penggiling(
        "PG-01",
        "Mesin Penggiling Padi",
        100_000,
    )

    traktor = Traktor(
        "TR-02",
        "Traktor Besar",
        200_000,
        8,
    )

    daftar = DaftarHarga([penggiling, traktor])

    assert daftar.termurah(2).nama == "Mesin Penggiling Padi"


def test_perintah_bantuan(daftar_alat: list[AlatTani]) -> None:
    penerjemah = PerintahKonsol(DaftarHarga(daftar_alat))
    assert "daftar <hari>" in penerjemah.jalankan("bantuan")


def test_perintah_daftar(daftar_alat: list[AlatTani]) -> None:
    penerjemah = PerintahKonsol(DaftarHarga(daftar_alat))
    assert "Traktor Roda Dua Kubota" in penerjemah.jalankan("daftar 3")


def test_perintah_harga(daftar_alat: list[AlatTani]) -> None:
    penerjemah = PerintahKonsol(DaftarHarga(daftar_alat))
    assert "Rp750.000" in penerjemah.jalankan("harga TR-01 3")


def test_perintah_termurah(daftar_alat: list[AlatTani]) -> None:
    penerjemah = PerintahKonsol(DaftarHarga(daftar_alat))
    assert "Mesin Perontok Padi" in penerjemah.jalankan("termurah 3")


def test_perintah_tidak_dikenal(daftar_alat: list[AlatTani]) -> None:
    penerjemah = PerintahKonsol(DaftarHarga(daftar_alat))
    assert "tidak dikenal" in penerjemah.jalankan("hapus")


def test_perintah_kosong(daftar_alat: list[AlatTani]) -> None:
    penerjemah = PerintahKonsol(DaftarHarga(daftar_alat))
    assert "tidak boleh kosong" in penerjemah.jalankan("")


def test_jumlah_hari_tidak_valid(daftar_alat: list[AlatTani]) -> None:
    penerjemah = PerintahKonsol(DaftarHarga(daftar_alat))
    assert "bilangan bulat positif" in penerjemah.jalankan("daftar abc")


def test_kode_alat_tidak_ditemukan(daftar_alat: list[AlatTani]) -> None:
    penerjemah = PerintahKonsol(DaftarHarga(daftar_alat))
    assert "tidak ditemukan" in penerjemah.jalankan("harga XX-99 3")


def test_format_bilangan_bulat() -> None:
    assert sebagai_teks(150000) == "Rp150.000"


def test_format_bilangan_nol() -> None:
    assert sebagai_teks(0) == "Rp0"


def test_format_bilangan_pecahan() -> None:
    assert sebagai_teks(0.75) == "75.0%"


def test_format_persentase_penuh() -> None:
    assert sebagai_teks(1.0) == "100.0%"


def test_format_daftar() -> None:
    assert sebagai_teks([10000, 0.5]) == "Rp10.000, 50.0%"


def test_format_daftar_kosong() -> None:
    assert sebagai_teks([]) == ""


def test_format_teks_biasa() -> None:
    assert sebagai_teks("Traktor") == "Traktor"


def test_format_tipe_data_lain() -> None:
    assert sebagai_teks(None) == "None"


def test_alat_tani_menyimpan_kode() -> None:
    alat = AlatTani("AT-01", "Cangkul", 20_000)
    assert alat.kode == "AT-01"


def test_alat_tani_menyimpan_nama() -> None:
    alat = AlatTani("AT-02", "Cangkul", 20_000)
    assert alat.nama == "Cangkul"


def test_alat_tani_menyimpan_tarif() -> None:
    alat = AlatTani("AT-03", "Cangkul", 20_000)
    assert alat.tarif_harian == 20_000


def test_kode_kosong_ditolak() -> None:
    with pytest.raises(ValueError):
        AlatTani("", "Cangkul", 20_000)


def test_kode_hanya_spasi_ditolak() -> None:
    with pytest.raises(ValueError):
        AlatTani("   ", "Cangkul", 20_000)


def test_nama_kosong_ditolak() -> None:
    with pytest.raises(ValueError):
        AlatTani("AT-04", "", 20_000)


def test_nama_hanya_spasi_ditolak() -> None:
    with pytest.raises(ValueError):
        AlatTani("AT-05", "   ", 20_000)


def test_tarif_di_bawah_minimum_ditolak() -> None:
    with pytest.raises(ValueError):
        AlatTani("AT-06", "Cangkul", 9_000)


def test_tarif_di_atas_maksimum_ditolak() -> None:
    with pytest.raises(ValueError):
        AlatTani("AT-07", "Cangkul", 5_000_001)


def test_tarif_minimum_diterima() -> None:
    alat = AlatTani("AT-08", "Cangkul", 10_000)
    assert alat.tarif_harian == 10_000


def test_tarif_maksimum_diterima() -> None:
    alat = AlatTani("AT-09", "Cangkul", 5_000_000)
    assert alat.tarif_harian == 5_000_000


def test_tarif_wajar() -> None:
    assert AlatTani.tarif_wajar(100_000) is True


def test_tarif_tidak_wajar() -> None:
    assert AlatTani.tarif_wajar(5_000) is False


def test_biaya_sewa_satu_hari() -> None:
    alat = AlatTani("AT-10", "Cangkul", 20_000)
    assert alat.biaya_sewa(1) == 20_000


def test_biaya_sewa_beberapa_hari() -> None:
    alat = AlatTani("AT-11", "Cangkul", 20_000)
    assert alat.biaya_sewa(5) == 100_000


def test_biaya_sewa_nol_hari_ditolak() -> None:
    alat = AlatTani("AT-12", "Cangkul", 20_000)
    with pytest.raises(ValueError):
        alat.biaya_sewa(0)


def test_biaya_sewa_hari_negatif_ditolak() -> None:
    alat = AlatTani("AT-13", "Cangkul", 20_000)
    with pytest.raises(ValueError):
        alat.biaya_sewa(-1)


def test_hitung_denda_tanpa_keterlambatan() -> None:
    alat = AlatTani("AT-14", "Cangkul", 100_000)
    assert alat.hitung_denda(0) == 0


def test_hitung_denda_satu_hari() -> None:
    alat = AlatTani("AT-15", "Cangkul", 100_000)
    assert alat.hitung_denda(1) == 5_000


def test_hitung_denda_beberapa_hari() -> None:
    alat = AlatTani("AT-16", "Cangkul", 100_000)
    assert alat.hitung_denda(4) == 20_000


def test_hitung_denda_hari_negatif_ditolak() -> None:
    alat = AlatTani("AT-17", "Cangkul", 100_000)
    with pytest.raises(ValueError):
        alat.hitung_denda(-1)


def test_format_rupiah_nominal_positif() -> None:
    assert AlatTani.format_rupiah(150_000) == "Rp150.000"


def test_format_rupiah_nominal_nol() -> None:
    assert AlatTani.format_rupiah(0) == "Rp0"


def test_format_rupiah_jutaan() -> None:
    assert AlatTani.format_rupiah(2_500_000) == "Rp2.500.000"


def test_dari_baris_csv_berhasil() -> None:
    alat = AlatTani.dari_baris_csv("AT-18|Cangkul|20000")
    assert alat.kode == "AT-18"
    assert alat.nama == "Cangkul"
    assert alat.tarif_harian == 20_000


def test_dari_baris_csv_format_tidak_valid() -> None:
    with pytest.raises(ValueError):
        AlatTani.dari_baris_csv("AT-19|Cangkul")


def test_jumlah_terdaftar_bertambah() -> None:
    jumlah_sebelum = AlatTani.jumlah_terdaftar()
    AlatTani("AT-20", "Cangkul", 20_000)
    jumlah_sesudah = AlatTani.jumlah_terdaftar()

    assert jumlah_sesudah == jumlah_sebelum + 1


def test_traktor_menyimpan_tenaga_kuda() -> None:
    alat = Traktor("TR-10", "Traktor Baru", 150_000, 10)
    assert alat.tenaga_kuda == 10


def test_traktor_tenaga_kuda_nol_ditolak() -> None:
    with pytest.raises(ValueError):
        Traktor("TR-11", "Traktor Baru", 150_000, 0)


def test_traktor_biaya_sewa_satu_hari() -> None:
    alat = Traktor("TR-12", "Traktor Baru", 150_000, 8)
    assert alat.biaya_sewa(1) == 250_000


def test_pompa_air_menyimpan_debit() -> None:
    alat = PompaAir("PA-10", "Pompa Baru", 75_000, 600)
    assert alat.debit == 600


def test_pompa_air_debit_nol_ditolak() -> None:
    with pytest.raises(ValueError):
        PompaAir("PA-11", "Pompa Baru", 75_000, 0)


def test_pompa_air_konsumsi_solar() -> None:
    alat = PompaAir("PA-12", "Pompa Baru", 75_000, 600)
    assert alat.konsumsi_solar_harian() == 18


def test_perontok_minimum_sewa_dua_hari() -> None:
    alat = Perontok("PR-10", "Perontok Baru", 200_000)
    assert alat.biaya_sewa(1) == 400_000


def test_perontok_sewa_tiga_hari() -> None:
    alat = Perontok("PR-11", "Perontok Baru", 200_000)
    assert alat.biaya_sewa(3) == 600_000


def test_daftar_harga_menyalin_daftar_alat() -> None:
    alat = AlatTani("AT-21", "Cangkul", 20_000)
    daftar_awal = [alat]

    daftar = DaftarHarga(daftar_awal)
    daftar_awal.clear()

    assert daftar.biaya_semua(2) == [("Cangkul", 40_000)]


def test_biaya_semua_dengan_satu_alat() -> None:
    alat = AlatTani("AT-22", "Cangkul", 20_000)
    daftar = DaftarHarga([alat])

    assert daftar.biaya_semua(3) == [("Cangkul", 60_000)]


def test_total_biaya_satu_alat() -> None:
    alat = AlatTani("AT-23", "Cangkul", 20_000)
    daftar = DaftarHarga([alat])

    assert daftar.total_bila_semua_disewa(4) == 80_000


def test_termurah_memilih_tarif_terendah() -> None:
    murah = AlatTani("AT-24", "Cangkul", 20_000)
    mahal = AlatTani("AT-25", "Mesin Bajak", 100_000)
    daftar = DaftarHarga([mahal, murah])

    assert daftar.termurah(2).nama == "Cangkul"


def test_termurah_memperhitungkan_biaya_sewa() -> None:
    traktor = Traktor("TR-20", "Traktor", 100_000, 8)
    perontok = Perontok("PR-20", "Perontok", 150_000)
    daftar = DaftarHarga([traktor, perontok])

    assert daftar.termurah(1).nama == "Traktor"


def test_biaya_berdasarkan_kode_berhasil() -> None:
    alat = AlatTani("AT-26", "Cangkul", 20_000)
    daftar = DaftarHarga([alat])

    assert daftar.biaya_berdasarkan_kode("AT-26", 3) == (
        "Cangkul",
        60_000,
    )


def test_biaya_berdasarkan_kode_tidak_ditemukan() -> None:
    alat = AlatTani("AT-27", "Cangkul", 20_000)
    daftar = DaftarHarga([alat])

    with pytest.raises(KeyError):
        daftar.biaya_berdasarkan_kode("AT-99", 2)


def test_biaya_semua_mempertahankan_urutan_alat() -> None:
    pertama = AlatTani("AT-28", "Cangkul", 20_000)
    kedua = AlatTani("AT-29", "Sabit", 10_000)
    daftar = DaftarHarga([pertama, kedua])

    hasil = daftar.biaya_semua(1)

    assert hasil[0][0] == "Cangkul"
    assert hasil[1][0] == "Sabit"


def test_perintah_bantuan_dengan_tanda_tanya(
    daftar_alat: list[AlatTani],
) -> None:
    penerjemah = PerintahKonsol(DaftarHarga(daftar_alat))
    assert "daftar <hari>" in penerjemah.jalankan("?")


def test_perintah_keluar(
    daftar_alat: list[AlatTani],
) -> None:
    penerjemah = PerintahKonsol(DaftarHarga(daftar_alat))
    assert "Terima kasih" in penerjemah.jalankan("keluar")


def test_perintah_dengan_huruf_besar(
    daftar_alat: list[AlatTani],
) -> None:
    penerjemah = PerintahKonsol(DaftarHarga(daftar_alat))
    assert "Traktor Roda Dua Kubota" in penerjemah.jalankan("DAFTAR 3")


def test_perintah_dengan_spasi(
    daftar_alat: list[AlatTani],
) -> None:
    penerjemah = PerintahKonsol(DaftarHarga(daftar_alat))
    assert "Traktor Roda Dua Kubota" in penerjemah.jalankan("  daftar 3  ")


def test_perintah_harga_kode_huruf_kecil(
    daftar_alat: list[AlatTani],
) -> None:
    penerjemah = PerintahKonsol(DaftarHarga(daftar_alat))
    assert "Rp750.000" in penerjemah.jalankan("harga tr-01 3")


def test_format_nilai_bilangan_negatif() -> None:
    assert sebagai_teks(-15_000) == "Rp-15.000"


def test_format_nilai_daftar_berisi_teks() -> None:
    assert sebagai_teks(["Traktor", "Pompa Air"]) == "Traktor, Pompa Air"
