
"""Contoh perbaikan pencacah atribut kelas."""


class AlatTani:
    """Alat pertanian dengan pencacah jumlah objek."""

    _jumlah_terdaftar: int = 0

    def __init__(self, kode: str) -> None:
        self._kode = kode
        AlatTani._jumlah_terdaftar += 1

    def laporan(self) -> str:
        return (
            f"{self._kode} melaporkan jumlah = "
            f"{AlatTani._jumlah_terdaftar}"
        )


def main() -> None:
    """Menjalankan contoh pencacah alat tani."""
    a = AlatTani("TR-01")
    b = AlatTani("TR-02")
    c = AlatTani("PA-01")

    print(a.laporan())
    print(b.laporan())
    print(c.laporan())
    print("Pencacah milik kelas :", AlatTani._jumlah_terdaftar)
    print("Isi objek a          :", list(vars(a)))


if __name__ == "__main__":
    main()
