# TUGAS IFB-206 KOMPUTASI PARALEL & SISTEM TERDISTRIBUSI AA
Nama: Bagas Ramiro Saputra
NRP:15-2024-081
# Load Balancing dengan Round Robin dan guided scheduling

Program ini menunjukkan konsep load balancing menggunakan algoritma Round Robin.

## Penjelasan

Load balancing terjadi saat sistem mendistribusikan request ke beberapa server. Pada program ini, distribusi dilakukan menggunakan algoritma Round Robin, yaitu dengan mengirim request secara bergiliran ke setiap server.

Setiap task dikerjakan hingga selesai oleh server yang menerima request tersebut, kemudian sistem kembali ke request atau task berikutnya dan mengirimkannya ke server selanjutnya. Dengan cara ini, beban kerja didistribusikan secara merata ke semua server.

## Visualisasi hasil

Berikut adalah tampilan `result.png`:

![Hasil Output Round Robin](result.png)

# Guided Scheduling

Program ini menunjukkan konsep pembagian tugas menggunakan algoritma Guided Scheduling.

## Penjelasan

Pembagian tugas pada Guided Scheduling berbeda dengan Round Robin yang dilakukan secara berurutan. Pada Guided Scheduling, tugas dibagi ke setiap processor dalam bentuk chunk yang ukurannya bergantung pada jumlah sisa pekerjaan. Nilai pembagian tugas ditentukan melalui 'chunk size', di mana jika jumlah task besar dan jumlah processor relatif sedikit, maka ukuran chunk akan besar. Seiring berkurangnya sisa task, ukuran chunk akan semakin kecil, sehingga pembagian kerja menjadi lebih efisien dan mengurangi waktu idle pada processor.

