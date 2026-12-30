# Refleksi Praktikum P10

## 1. Hal yang Dipelajari

Pada praktikum P10, saya mempelajari cara membuat dan menggunakan hierarki exception khusus dalam pemrograman berorientasi objek. Saya memahami bahwa exception dapat dikelompokkan berdasarkan jenis kesalahannya sehingga penanganan kesalahan menjadi lebih terstruktur.

Saya juga mempelajari penggunaan `raise ... from` untuk mempertahankan penyebab asli suatu exception serta penggunaan context manager untuk menjaga konsistensi data ketika transaksi mengalami kegagalan.

Melalui Tugas 4, saya menerapkan kembali konsep tersebut pada kelas `Kios`, termasuk validasi data, rollback transaksi, dan penerjemahan exception menjadi pesan yang lebih mudah dipahami pemilik kios.

## 2. Kendala yang Dihadapi

Kendala yang saya hadapi adalah menentukan jenis exception yang sesuai untuk setiap kondisi kesalahan. Saya juga perlu menyesuaikan pengujian agar memeriksa exception khusus, bukan hanya exception umum seperti `ValueError`.

Selain itu, penerapan context manager membutuhkan pemahaman tentang cara menyimpan kondisi awal transaksi dan mengembalikannya ketika terjadi exception.

## 3. Cara Mengatasi Kendala

Saya mengatasi kendala dengan memeriksa kembali aturan pada panduan praktikum, menyesuaikan implementasi exception, dan menjalankan pengujian secara bertahap.

Saya juga memeriksa hasil `pytest`, `mypy`, pemeriksa disiplin PBO, dan Ruff untuk memastikan perubahan tidak menimbulkan masalah pada bagian lain program.

Ketika ditemukan kekurangan pada pengujian, saya memperbaikinya agar pengujian benar-benar memastikan exception yang diharapkan terjadi.

## 4. Hasil dan Pemahaman

Setelah menyelesaikan praktikum, saya lebih memahami pentingnya penanganan exception yang terstruktur. Penggunaan exception khusus membuat jenis kesalahan lebih mudah dibedakan, sedangkan context manager membantu menjaga agar transaksi tidak meninggalkan perubahan sebagian ketika terjadi kegagalan.

Saya juga memahami bahwa exception chaining berguna untuk mempertahankan informasi penyebab kesalahan asli. Selain itu, penerjemah exception membantu menyampaikan kesalahan teknis dengan pesan yang lebih mudah dipahami pengguna.

Saya menyadari bahwa pengujian perlu memastikan bukan hanya program berhasil berjalan, tetapi juga bahwa program menangani kesalahan sesuai aturan yang ditentukan.

## 5. Kesimpulan

Praktikum P10 membantu saya memahami bahwa penanganan kesalahan merupakan bagian penting dari perancangan perangkat lunak. Hierarki exception, exception chaining, dan context manager membuat program lebih terstruktur serta lebih aman dalam mengelola kegagalan.

Melalui praktikum dan Tugas 4, saya memperoleh pemahaman lebih baik tentang penerapan konsep tersebut pada sistem penyewaan alat dan pengelolaan kios.