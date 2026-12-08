
"""Program utama sistem penyewaan alat tani UD Barokah."""

from src.model.daftar_harga import DaftarHarga
from src.model.galat import TransaksiTerkunci
from src.model.gerobak_dorong import GerobakDorong
from src.model.perontok import Perontok
from src.model.pompa_air import PompaAir
from src.model.sewa import Sewa
from src.model.sewaan import Sewaan
from src.model.status_sewa import StatusSewa
from src.model.traktor import Traktor
from src.ui.perintah_konsol import jalankan_menu


def buat_daftar_alat() -> tuple[list[Sewaan], PompaAir]:
    """Membuat daftar alat tani yang disewakan."""
    traktor = Traktor(
        "TR-01",
        "Traktor Roda Dua Kubota",
        150000,
        8,
    )
    pompa = PompaAir(
        "PA-01",
        "Pompa Air 3 Inci",
        75000,
        600,
    )
    perontok = Perontok(
        "PR-01",
        "Mesin Perontok Padi",
        200000,
    )
    gerobak = GerobakDorong(
        "GD-01",
        "Gerobak Dorong",
        50000,
    )

    daftar_alat: list[Sewaan] = [
        traktor,
        pompa,
        perontok,
        gerobak,
    ]

    return daftar_alat, pompa


def uji_transaksi(pompa: PompaAir) -> None:
    """Menguji proses transaksi penyewaan alat."""
    print("\n3. Pengujian transaksi sewa")

    transaksi = Sewa("SW-001")
    transaksi.tambah_alat(pompa, 2)

    print(f"Kode transaksi: {transaksi.kode_sewa}")
    print(f"Status awal: {transaksi.status.value}")
    print(
        "Total biaya: "
        f"Rp{transaksi.total_biaya():,}".replace(",", ".")
    )

    transaksi.ubah_status(StatusSewa.SELESAI)
    print(f"Status akhir: {transaksi.status.value}")

    try:
        transaksi.tambah_alat(pompa, 2)
    except TransaksiTerkunci as error:
        print(f"Penambahan setelah selesai ditolak: {error}")


def main() -> None:
    """Menjalankan aplikasi penyewaan alat tani UD Barokah."""
    daftar_alat, pompa = buat_daftar_alat()
    daftar = DaftarHarga(daftar_alat)

    print("=== PENGUJIAN KONSEP P09 ===")

    print("\n1. Pengujian Protocol Sewaan")
    for alat in daftar_alat:
        print(alat.keterangan())

    print("\n2. Pengujian biaya sewa")
    for nama, biaya in daftar.biaya_semua(2):
        print(f"{nama}: Rp{biaya:,}".replace(",", "."))

    uji_transaksi(pompa)

    print("\n4. Menjalankan menu aplikasi")
    jalankan_menu(daftar)


if __name__ == "__main__":
    main()
