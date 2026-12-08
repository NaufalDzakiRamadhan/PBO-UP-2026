# REFLEKSI P09

## 1. Hal yang Dipelajari

Pada praktikum P09, saya mempelajari penerapan konsep Abstract Class, Abstract Method, Protocol, dan Enum dalam pemrograman berorientasi objek menggunakan Python.

Saya memahami bahwa Abstract Class digunakan sebagai kelas dasar yang memiliki aturan bagi kelas turunannya. Protocol digunakan untuk menentukan bentuk perilaku yang harus dimiliki suatu objek tanpa mengharuskan objek tersebut berasal dari kelas yang sama. Sementara itu, Enum digunakan untuk mengelola pilihan status transaksi agar lebih terstruktur.

## 2. Penerapan pada Program

Konsep tersebut saya terapkan pada sistem penyewaan alat tani UD Barokah. Kelas AlatTani dijadikan Abstract Class, sedangkan Traktor, PompaAir, dan Perontok menjadi kelas turunannya.

Saya juga menerapkan Protocol Sewaan agar objek GerobakDorong dapat digunakan dalam DaftarHarga meskipun tidak mewarisi kelas AlatTani.

Selain itu, saya membuat StatusSewa menggunakan Enum untuk mengatur status transaksi, seperti dipesan, berjalan, selesai, dan batal.

## 3. Kendala yang Dihadapi

Selama pengerjaan, saya mengalami beberapa kendala, terutama saat menyesuaikan struktur program dengan konsep P09, memperbaiki format file Python yang mengandung karakter BOM, serta mengatur konfigurasi Mypy agar pemeriksaan otomatis dapat berjalan.

Saya menyelesaikan kendala tersebut dengan melakukan pemeriksaan secara bertahap menggunakan pytest, Mypy, Ruff, dan pemeriksa disiplin PBO.

## 4. Kesimpulan

Melalui praktikum ini, saya menjadi lebih memahami penerapan konsep pemrograman berorientasi objek, khususnya Abstract Class, Protocol, dan Enum. Saya juga belajar bahwa pengujian dan pemeriksaan kode sangat penting untuk memastikan program berjalan sesuai dengan ketentuan.
