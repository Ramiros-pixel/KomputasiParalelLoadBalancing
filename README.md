# TUGAS IFB-206 KOMPUTASI PARALEL & SISTEM TERDISTRIBUSI AA
Nama: Bagas Ramiro Saputra
NRP:15-2024-081
# Load Balancing dengan Round Robin dan guided scheduling

Program ini menunjukkan konsep load balancing menggunakan algoritma Round Robin.

## Penjelasan

Load balancing terjadi saat sistem mendistribusikan request ke beberapa server. Pada program ini, distribusi dilakukan menggunakan algoritma Round Robin, yaitu dengan mengirim request secara bergiliran ke setiap server.

Setiap task dikerjakan hingga selesai oleh server yang menerima request tersebut, kemudian sistem kembali ke request atau task berikutnya dan mengirimkannya ke server selanjutnya. Dengan cara ini, beban kerja didistribusikan secara merata ke semua server.

## Bagaimana program bekerja

- `LoadBalancer` menyimpan daftar server.
- Metode `get_next_server()` memilih server berikutnya secara berurutan.
- Setelah mencapai server terakhir, algoritma kembali ke server pertama.
- Proses ini berulang untuk setiap request.

## Contoh output

Program mencetak server penerima dalam urutan giliran:

```text
Request 1 -> Server A
Request 2 -> Server B
Request 3 -> Server C
Request 4 -> Server A
... dan seterusnya
```

## Visualisasi hasil

Berikut adalah tampilan `result.png`:

![Hasil Output Round Robin](result.png)

# Guided Scheduling

Program ini menunjukkan konsep pembagian tugas menggunakan algoritma Guided Scheduling.

## Penjelasan

Pembagian tugas pada Guided Scheduling berbeda dengan Round Robin yang dilakukan secara berurutan. Pada Guided Scheduling, tugas dibagi ke setiap processor dalam bentuk chunk yang ukurannya bergantung pada jumlah sisa pekerjaan. Nilai pembagian tugas ditentukan melalui 'chunk size', di mana jika jumlah task besar dan jumlah processor relatif sedikit, maka ukuran chunk akan besar. Seiring berkurangnya sisa task, ukuran chunk akan semakin kecil, sehingga pembagian kerja menjadi lebih efisien dan mengurangi waktu idle pada processor.

## Bagaimana program bekerja

- `GuidedScheduler` menyimpan jumlah total tugas dan jumlah processor.
- Metode `distribute()` menghitung ukuran chunk berdasarkan sisa tugas dibagi jumlah processor.
- Setiap processor mendapat chunk tugas, dan sisa tugas dikurangi.
- Proses berulang hingga semua tugas habis, dengan chunk size menurun.

## Contoh output

Program mencetak distribusi tugas per langkah:

```
Step 1: Remaining Tasks = 20
Chunk size = 2
Processor P1 gets 2 tasks
Processor P2 gets 2 tasks
...
Step 2: Remaining Tasks = 16
Chunk size = 1
Processor P1 gets 1 tasks
...
```

## Cara menjalankan

```bash
python guidedSchedule.py
```

## File

- `guidedSchedule.py`: kode Python implementasi Guided Scheduling.
