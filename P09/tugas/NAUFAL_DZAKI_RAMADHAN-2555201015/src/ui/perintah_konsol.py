"""Penerjemah perintah konsol aplikasi UD Barokah."""

from src.model.daftar_harga import DaftarHarga


class PerintahKonsol:
    """Menerjemahkan teks perintah untuk aplikasi UD Barokah."""

    def __init__(self, daftar: DaftarHarga) -> None:
        self._daftar = daftar

    def jalankan(self, perintah: str) -> str:
        """Menjalankan perintah dan mengembalikan hasil teks."""
        bagian = perintah.strip().lower().split()

        match bagian:
            case []:
                hasil = "Perintah tidak boleh kosong."
            case ["bantuan"] | ["?"]:
                hasil = self._bantuan()
            case ["daftar", hari]:
                hasil = self._tampilkan_daftar(hari)
            case ["harga", kode, hari]:
                hasil = self._harga(kode, hari)
            case ["termurah", hari]:
                hasil = self._termurah(hari)
            case ["keluar"]:
                hasil = "Terima kasih telah menggunakan aplikasi UD Barokah."
            case _:
                hasil = f"Perintah tidak dikenal: {bagian[0]}"

        return hasil

    def _bantuan(self) -> str:
        """Menampilkan daftar perintah."""
        return (
            "Daftar perintah:\n"
            "bantuan\n"
            "daftar <hari>\n"
            "harga <kode> <hari>\n"
            "termurah <hari>\n"
            "keluar"
        )

    def _tampilkan_daftar(self, hari: str) -> str:
        """Menampilkan harga seluruh alat."""
        if not hari.isdigit() or int(hari) <= 0:
            return "Jumlah hari harus berupa bilangan bulat positif."

        hasil = self._daftar.biaya_semua(int(hari))
        baris = [
            f"{nama}: Rp{biaya:,}".replace(",", ".")
            for nama, biaya in hasil
        ]
        return "DAFTAR HARGA SEWA\n" + "\n".join(baris)

    def _harga(self, kode: str, hari: str) -> str:
        """Menampilkan harga berdasarkan kode alat."""
        if not hari.isdigit() or int(hari) <= 0:
            return "Jumlah hari harus berupa bilangan bulat positif."

        try:
            nama, biaya = self._daftar.biaya_berdasarkan_kode(
                kode.upper(),
                int(hari),
            )
            return (
                f"Nama alat: {nama}\n"
                f"Biaya sewa: Rp{biaya:,}".replace(",", ".")
            )
        except KeyError:
            return f"Kode alat {kode.upper()} tidak ditemukan."

    def _termurah(self, hari: str) -> str:
        """Menampilkan alat dengan biaya sewa termurah."""
        if not hari.isdigit() or int(hari) <= 0:
            return "Jumlah hari harus berupa bilangan bulat positif."

        alat = self._daftar.termurah(int(hari))
        biaya = alat.biaya_sewa(int(hari))

        return (
            f"Alat termurah: {alat.nama}\n"
            f"Biaya sewa: Rp{biaya:,}".replace(",", ".")
        )


def jalankan_menu(daftar: DaftarHarga) -> None:
    """Memperagakan beberapa perintah tanpa input keyboard."""
    penerjemah = PerintahKonsol(daftar)

    print("=== SISTEM ADMINISTRASI UD BAROKAH ===")

    for perintah in (
        "bantuan",
        "daftar 2",
        "harga PA-01 2",
        "termurah 2",
        "keluar",
    ):
        print(f"\n> {perintah}")
        print(penerjemah.jalankan(perintah))
