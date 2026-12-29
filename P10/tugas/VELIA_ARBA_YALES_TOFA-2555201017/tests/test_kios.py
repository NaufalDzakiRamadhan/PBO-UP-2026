import pytest
from src.model.galat import (
    BarangTidakDitemukan,
    HargaBarangTidakValid,
    JumlahBarangTidakValid,
    KiosBusinessError,
    KiosDataError,
    KiosError,
    KodeBarangTidakValid,
    NamaBarangTidakValid,
    SipalaError,
    StokTidakCukup,
)
from src.model.kios import Kios, terjemahkan_galat


def buat_kios() -> Kios:
    kios = Kios()
    kios.daftarkan_barang("BRG-01", "Beras 5 kg", 75_000, 10)
    return kios


def test_kode_barang_kosong_ditolak() -> None:
    with pytest.raises(KodeBarangTidakValid):
        Kios().daftarkan_barang("", "Beras", 75_000, 5)


def test_nama_barang_kosong_ditolak() -> None:
    with pytest.raises(NamaBarangTidakValid):
        Kios().daftarkan_barang("BRG-02", "  ", 75_000, 5)


def test_harga_barang_nol_ditolak() -> None:
    with pytest.raises(HargaBarangTidakValid):
        Kios().daftarkan_barang("BRG-02", "Beras", 0, 5)


def test_jumlah_stok_awal_nol_ditolak() -> None:
    with pytest.raises(JumlahBarangTidakValid):
        Kios().daftarkan_barang("BRG-02", "Beras", 75_000, 0)


def test_barang_tidak_dikenal_ditolak() -> None:
    with pytest.raises(BarangTidakDitemukan):
        buat_kios().jual("TIDAK-ADA", 1)


def test_stok_tidak_mencukupi_ditolak() -> None:
    with pytest.raises(StokTidakCukup):
        buat_kios().jual("BRG-01", 11)


def test_jumlah_pembelian_negatif_ditolak() -> None:
    with pytest.raises(JumlahBarangTidakValid):
        buat_kios().jual("BRG-01", -1)


def test_harga_rupiah_dibaca_dengan_benar() -> None:
    assert Kios.baca_harga("Rp15.000") == 15_000


def test_harga_rupiah_gagal_menyimpan_cause() -> None:
    with pytest.raises(HargaBarangTidakValid) as info:
        Kios.baca_harga("lima belas ribu")
    assert isinstance(info.value.__cause__, ValueError)


def test_penjualan_mengurangi_stok_dan_mencatat_riwayat() -> None:
    kios = buat_kios()
    assert kios.jual("BRG-01", 3) == 225_000
    assert kios.stok("BRG-01") == 7
    assert kios.penjualan == (("BRG-01", 3, 225_000),)


def test_transaksi_gagal_membatalkan_semua_perubahan() -> None:
    kios = buat_kios()
    with pytest.raises(StokTidakCukup), kios.transaksi() as transaksi:
        transaksi.jual("BRG-01", 4)
        transaksi.tambah_stok("BRG-01", 2)
        transaksi.jual("BRG-01", 20)
    assert kios.stok("BRG-01") == 10
    assert kios.penjualan == ()


def test_transaksi_berhasil_menyimpan_perubahan() -> None:
    kios = buat_kios()
    with kios.transaksi() as transaksi:
        transaksi.jual("BRG-01", 2)
    assert kios.stok("BRG-01") == 8
    assert len(kios.penjualan) == 1


def test_data_tidak_valid_juga_merupakan_value_error() -> None:
    assert issubclass(KiosDataError, KiosError)
    assert issubclass(KiosDataError, ValueError)
    assert issubclass(KodeBarangTidakValid, KiosError)
    assert not issubclass(KodeBarangTidakValid, SipalaError)


def test_pelanggaran_aturan_bukan_value_error() -> None:
    assert issubclass(KiosBusinessError, KiosError)
    assert not issubclass(KiosBusinessError, ValueError)
    assert issubclass(StokTidakCukup, KiosBusinessError)
    assert not issubclass(StokTidakCukup, SipalaError)


def test_penerjemah_menampilkan_pesan_khusus() -> None:
    pesan = terjemahkan_galat(StokTidakCukup("stok habis"))
    assert "Stok tidak mencukupi" in pesan


def test_penerjemah_memisahkan_dua_cabang() -> None:
    assert "Periksa kembali" in terjemahkan_galat(
        KodeBarangTidakValid("kode kosong")
    )
    assert "aturan kios" in terjemahkan_galat(
        KiosBusinessError("aturan")
    )
