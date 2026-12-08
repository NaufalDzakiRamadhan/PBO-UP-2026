
from functools import singledispatch


@singledispatch
def sebagai_teks(nilai: object) -> str:
    """Mengubah nilai menjadi teks berdasarkan tipe datanya."""
    return str(nilai)


@sebagai_teks.register(int)
def _bilangan_bulat(nilai: int) -> str:
    """Mengubah bilangan bulat menjadi format Rupiah."""
    return "Rp" + f"{nilai:,}".replace(",", ".")


@sebagai_teks.register(float)
def _bilangan_pecahan(nilai: float) -> str:
    """Mengubah bilangan pecahan menjadi persentase."""
    return f"{nilai * 100:.1f}%"


@sebagai_teks.register(list)
def _daftar(nilai: list[object]) -> str:
    """Mengubah isi daftar menjadi teks secara berulang."""
    return ", ".join(sebagai_teks(butir) for butir in nilai)
