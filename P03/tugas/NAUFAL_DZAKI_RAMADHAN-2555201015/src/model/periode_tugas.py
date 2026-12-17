"""Value object untuk menyimpan periode tugas petugas."""

from dataclasses import dataclass
from datetime import date


@dataclass(frozen=True)
class PeriodeTugas:
    """Mewakili periode aktif seorang petugas."""

    tanggal_mulai: date
    tanggal_selesai: date

    def __post_init__(self) -> None:
        """Memastikan urutan tanggal periode tugas benar."""
        if self.tanggal_selesai < self.tanggal_mulai:
            raise ValueError(
                "Tanggal selesai tidak boleh sebelum tanggal mulai"
            )
