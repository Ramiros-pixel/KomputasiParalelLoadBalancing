# Load Balancing dengan Round Robin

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
