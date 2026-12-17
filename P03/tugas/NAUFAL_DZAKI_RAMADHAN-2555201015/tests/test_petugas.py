"""Pengujian untuk kelas Petugas dan PeriodeTugas."""

from datetime import date

import pytest

from src.model.petugas import Petugas
from src.model.periode_tugas import PeriodeTugas


def test_petugas_berhasil_dibuat() -> None:
    petugas = Petugas("PT-001", "Andi", "Operator")
    assert petugas.nip == "PT-001"
    assert petugas.nama == "Andi"
    assert petugas.jabatan == "Operator"


def test_nip_tidak_bisa_diubah() -> None:
    petugas = Petugas("PT-001", "Andi", "Operator")
    with pytest.raises(AttributeError):
        petugas.nip = "PT-002"  # type: ignore[misc]


def test_nama_tidak_bisa_diubah() -> None:
    petugas = Petugas("PT-001", "Andi", "Operator")
    with pytest.raises(AttributeError):
        petugas.nama = "Budi"  # type: ignore[misc]


def test_nip_kosong_ditolak() -> None:
    with pytest.raises(ValueError):
        Petugas("", "Andi", "Operator")


def test_nama_kosong_ditolak() -> None:
    with pytest.raises(ValueError):
        Petugas("PT-001", "", "Operator")


def test_telepon_bisa_diubah() -> None:
    petugas = Petugas("PT-001", "Andi", "Operator")
    petugas.nomor_telepon = "081234567890"
    assert petugas.nomor_telepon == "081234567890"


def test_telepon_tidak_valid_ditolak() -> None:
    petugas = Petugas("PT-001", "Andi", "Operator")
    with pytest.raises(ValueError):
        petugas.nomor_telepon = "abc"


def test_telepon_tidak_valid_saat_dibuat() -> None:
    with pytest.raises(ValueError):
        Petugas("PT-001", "Andi", "Operator", "123")


def test_periode_tugas_berhasil_dibuat() -> None:
    periode = PeriodeTugas(
        date(2026, 1, 1),
        date(2026, 12, 31),
    )
    assert periode.tanggal_mulai == date(2026, 1, 1)
    assert periode.tanggal_selesai == date(2026, 12, 31)


def test_periode_tidak_bisa_diubah() -> None:
    periode = PeriodeTugas(
        date(2026, 1, 1),
        date(2026, 12, 31),
    )
    with pytest.raises(AttributeError):
        periode.tanggal_mulai = date(2026, 2, 1)  # type: ignore[misc]


def test_tanggal_selesai_sebelum_mulai_ditolak() -> None:
    with pytest.raises(ValueError):
        PeriodeTugas(
            date(2026, 12, 31),
            date(2026, 1, 1),
        )


def test_identitas_petugas() -> None:
    petugas = Petugas("PT-001", "Andi", "Operator")
    assert petugas.identitas() == "Andi (PT-001) - Operator"


def test_kontak_petugas() -> None:
    petugas = Petugas(
        "PT-001", "Andi", "Operator", "081234567890"
    )
    assert petugas.kontak() == (
        "Andi dapat dihubungi di 081234567890"
    )
