import pytest
from src.model.alamat import Alamat
from src.model.penyewa import Penyewa
from src.model.sewa import Sewa
from src.model.traktor import Traktor


def buat_sewa() -> Sewa:
    penyewa = Penyewa(
        "1234567890123456",
        "Budi",
        Alamat("Dusun Maju", "Bangkinang", "Suka Maju"),
    )
    return Sewa("SW-01", penyewa)


def buat_traktor(kode: str) -> Traktor:
    return Traktor(kode, f"Traktor {kode}", 150_000, 8)


def test_transaksi_mengembalikan_baris_jika_gagal() -> None:
    sewa = buat_sewa()
    sewa.tambah_alat(buat_traktor("TR-01"), 2)

    with pytest.raises(RuntimeError), sewa.transaksi():
        sewa.tambah_alat(buat_traktor("TR-02"), 3)
        raise RuntimeError("Simulasi kegagalan")

    assert sewa.jumlah_alat() == 1
    assert sewa.baris[0].kode_alat == "TR-01"


def test_transaksi_menyimpan_perubahan_jika_berhasil() -> None:
    sewa = buat_sewa()

    with sewa.transaksi():
        sewa.tambah_alat(buat_traktor("TR-01"), 2)

    assert sewa.jumlah_alat() == 1
