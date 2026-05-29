# Praktikum KB Pertemuan 10
# Deskripsi Singkat
Kode ini memilih kombinasi barang terbaik dari daftar barang yang tersedia agar total keuntungan maksimal tanpa melebihi kapasitas berat maksimum.

# Komponen Utama Program
1. `ITEMS`
   - Daftar barang dalam bentuk dictionary.
   - Setiap barang memiliki `name`, `profit`, dan `weight`.

2. `MAX_WEIGHT`
   - Kapasitas maksimum knapsack.

3. Parameter algoritma genetika:
   - `POP_SIZE`: ukuran populasi.
   - `NUM_GENERATIONS`: jumlah generasi yang dievaluasi.
   - `CROSSOVER_RATE`: probabilitas crossover sintesis.
   - `MUTATION_RATE`: probabilitas mutasi.
   - `TOURNAMENT_SIZE`: jumlah kandidat dalam seleksi turnamen.

# Fungsi Utama
- `generate_chromosome()`
  - Membuat kromosom acak sebagai list biner.
  - Nilai `1` berarti barang dipilih, `0` berarti tidak.

- `fitness(chromosome)`
  - Menghitung total keuntungan dari kromosom.
  - Jika total berat melebihi `MAX_WEIGHT`, fitness diset `0` untuk menolak solusi tidak valid.

- `tournament_selection(population, fitnesses)`
  - Memilih beberapa individu secara acak.
  - Mengembalikan kromosom dengan fitness terbaik di antara kandidat.

- `uniform_crossover(parent1, parent2)`
  - Melakukan uniform crossover antara dua orang tua.
  - Setiap gen dipilih acak dari salah satu orang tua.

- `swap_mutation(chromosome)`
  - Mutasi dengan menukar dua posisi acak pada kromosom.
  - Dilakukan dengan probabilitas `MUTATION_RATE`.

- `genetic_algorithm(log_callback=None)`
  - Inisialisasi populasi acak.
  - Menghitung fitness tiap individu.
  - Menyimpan best dan average fitness setiap generasi.
  - Melakukan seleksi, crossover, dan mutasi untuk membentuk populasi baru.
  - Mengembalikan kromosom terbaik, nilai fitness terbaik, dan riwayat konvergensi.

- `print_result(best_chromosome, best_fit)`
  - Menampilkan hasil terbaik di terminal.
  - Menunjukkan barang yang dipilih dan total beratnya.

- `plot_convergence(best_hist, avg_hist)`
  - Menggambar grafik konvergensi fitness terbaik dan rata-rata.
  - Menyimpan hasil sebagai `konvergensi_ga.png`.

# Antarmuka Grafis

`GeneticAlgorithmGUI` menggunakan `tkinter` untuk menampilkan:
- Parameter algoritma.
- Tabel data barang.
- Tombol untuk menjalankan algoritma.
- Log proses setiap beberapa generasi.
- Ringkasan hasil akhir.

Saat tombol ditekan, algoritma genetika berjalan dan hasil terbaik ditampilkan sekaligus diplot.

# Cara Menjalankan

1. Pastikan Python terpasang.
2. Pasang dependensi `matplotlib` jika belum ada:
   ```bash
   pip install matplotlib
   ```
3. Jalankan program:
   ```bash
   python main.py
   ```
> `tkinter` biasanya sudah tersedia di instalasi Python standar pada Windows.

# Output yang Diharapkan
- Jendela GUI dengan parameter, daftar barang, dan tombol `JALANKAN ALGORITMA GENETIKA`.
- Log proses iterasi generasi.
- Ringkasan solusi terbaik di GUI.
- Grafik konvergensi yang muncul dan disimpan sebagai `konvergensi_ga.png`.

Yustinus Ergi Owen Sinaga - Shift C