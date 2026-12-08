
"""Modul perintah konsol UD Barokah."""

from src.model.daftar_harga import DaftarHarga


class PerintahKonsol:
    """Mengelola perintah pengguna."""

    def __init__(self, daftar: DaftarHarga) -> None:
        self._daftar = daftar

    def jalankan(self, perintah: str) -> str:
        """Menjalankan perintah pengguna."""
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
                hasil = (
                    "Terima kasih telah menggunakan aplikasi UD Barokah."
                )
            case _:
                hasil = "Perintah tidak dikenal."

        return hasil

    def _bantuan(self) -> str:
        """Menampilkan bantuan perintah."""
        return (
            "Daftar perintah:\n"
            "bantuan\n"
            "daftar <hari>\n"
            "harga <kode> <hari>\n"
            "termurah <hari>\n"
            "keluar"
        )

    def _tampilkan_daftar(self, hari: str) -> str:
        """Menampilkan seluruh daftar harga."""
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
                kode.upper(), int(hari)
            )
            return (
                f"Nama alat: {nama}\n"
                f"Biaya sewa: Rp{biaya:,}".replace(",", ".")
            )
        except KeyError:
            return f"Kode alat {kode.upper()} tidak ditemukan."

    def _termurah(self, hari: str) -> str:
        """Menampilkan alat dengan harga termurah."""
        if not hari.isdigit() or int(hari) <= 0:
            return "Jumlah hari harus berupa bilangan bulat positif."

        nama, biaya = self._daftar.termurah(int(hari))

        return (
            f"Alat termurah: {nama}\n"
            f"Biaya sewa: Rp{biaya:,}".replace(",", ".")
        )


def jalankan_menu(daftar: DaftarHarga) -> None:
    """Menjalankan aplikasi melalui konsol."""
    penerjemah = PerintahKonsol(daftar)

    print("=== SISTEM ADMINISTRASI UD BAROKAH ===")
    print("Ketik 'bantuan' untuk melihat daftar perintah.")

    while True:
        try:
            perintah = input("\nMasukkan perintah: ")
        except EOFError:
            print("\nInput tidak tersedia. Program dihentikan.")
            break

        print(penerjemah.jalankan(perintah))

        if perintah.strip().lower() == "keluar":
            break
