# AI Usage Report — Praktikum P10

## 1. Penggunaan AI

AI digunakan sebagai alat bantu selama pengerjaan Praktikum P10 dan Tugas 4 untuk memahami materi, membantu implementasi, meninjau kode, serta memperbaiki kesalahan.

## 2. Bentuk Bantuan AI

Bantuan AI digunakan untuk:

1. Memahami konsep hierarki exception dan pewarisan kelas exception.
2. Merancang hierarki exception khusus SIPALA, termasuk cabang `DataTidakValid` dan `AturanUsahaDilanggar`.
3. Mengidentifikasi penggunaan `ValueError` yang perlu diganti dengan exception khusus.
4. Membantu penerapan `raise ... from` untuk mempertahankan penyebab asli exception.
5. Membantu penerapan context manager pada transaksi penyewaan agar perubahan dapat dibatalkan ketika terjadi kegagalan.
6. Meninjau dan menyesuaikan pengujian agar memeriksa jenis exception yang tepat.
7. Membantu pengembangan kelas `Kios`, termasuk validasi data dan mekanisme rollback transaksi.
8. Membantu pembuatan penerjemah exception menjadi pesan yang mudah dipahami pemilik kios.
9. Membantu menganalisis hasil pemeriksaan `pytest`, `mypy`, pemeriksa PBO, dan Ruff.

## 3. Verifikasi dan Tanggung Jawab

Kode yang dibantu AI tidak langsung dianggap benar. Hasil implementasi diperiksa dan diuji kembali menggunakan perintah pengujian proyek.

Seluruh keputusan akhir mengenai perubahan kode dan penerimaan hasil pengujian dilakukan oleh mahasiswa.

## 4. Hasil Validasi Terakhir

| Pemeriksaan | Hasil |
|---|---|
| `python -m pytest` | 145 passed |
| `python periksa_pbo.py src --profil p10` | LOLOS, 26 berkas dan 32 kelas |
| `python -m mypy` | Success, 38 source files |
| `python -m src.main` | Berjalan tanpa error |
| `python -m ruff check src tests` | Tersisa 2 temuan N818 |

Dua temuan N818 berkaitan dengan nama `DataTidakValid` dan `AturanUsahaDilanggar`. Kedua nama tersebut dipertahankan agar sesuai dengan rancangan hierarki exception yang digunakan dalam praktikum.

## 5. Pernyataan

AI digunakan sebagai pendamping pembelajaran dan pengembangan kode, bukan sebagai pengganti proses pemahaman, pemeriksaan, dan pengujian oleh mahasiswa.