### Refleksi Praktikum P03

Setelah menyelesaikan praktikum P03, saya memahami bahwa enkapsulasi merupakan salah satu konsep penting dalam pemrograman berorientasi objek. Enkapsulasi digunakan untuk menjaga data agar tidak dapat diubah secara sembarangan dari luar kelas.

Pada praktikum ini, saya belajar menggunakan `@property` untuk mengatur akses terhadap atribut, serta setter untuk memberikan validasi sebelum suatu nilai disimpan. Saya juga memahami bahwa pemberian tanda underscore pada atribut bukan berarti data benar-benar aman jika konstruktor masih memberikan nilai secara langsung tanpa melalui validasi.

Selain itu, saya belajar membuat objek `Alamat` menggunakan dataclass dengan sifat `frozen=True`, sehingga data alamat tidak dapat diubah setelah objek dibuat. Saya juga mempelajari validasi NIK dan nomor telepon pada kelas `Penyewa`.

Selama pengerjaan, saya menemukan beberapa kendala, terutama ketika pemeriksa PBO menemukan atribut yang belum terlindungi dengan baik. Saya mengatasinya dengan memperbaiki struktur kelas, menambahkan property, dan menjalankan kembali pengujian sampai seluruh 24 pengujian berhasil.

Menurut saya, praktikum ini membuat saya lebih memahami pentingnya menjaga data dalam sebuah program. Ke depannya, saya akan lebih memperhatikan penggunaan enkapsulasi dan validasi agar program yang dibuat lebih aman, teratur, dan mudah dikembangkan.