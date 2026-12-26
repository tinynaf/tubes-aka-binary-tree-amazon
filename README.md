# Analisis Traversal Pohon Biner (Amazon Products 2023)

Aplikasi web sederhana menggunakan **streamlit** untuk membandingkan kecepatan dua cara menelusuri pohon biner (**Iteratif** vs **Rekursif**) pada tiga jenis penelusuran: **Preorder**, **Inorder**, dan **Postorder**.

## Anggota Kelompok
- **Nafidhiya Alistiani** (`103012500134`)
- **Najwa Calista Aqilah** (`103012500213`)
- **Raynisa Zahra** (`103012500122`)

## Isi Setiap Folder 
- `app.py` — Halaman utama aplikasi web Streamlit.
- `amazon_products_sample.csv` — Data contoh produk Amazon 2023 dari kagle yang diberikan.
- `requirements.txt` — Daftar paket Python yang wajib di-*install*.
- `archive/pohon_biner_amazon.py` — Versi kode lama yang disimpan sebagai arsip.
- `src/` — Kumpulan modul inti program:
  - `__init__.py` — Penanda paket Python supaya file di dalam `src/` bisa di-*import* rapi.
  - `data_loader.py` — Membaca data CSV dan mengacak urutannya secara konsisten (`seed=42`).
  - `binary_tree.py` — Menyusun data ke pohon biner dan menjalankan traversal iteratif serta rekursif.
  - `benchmark.py` — Menghitung rata-rata waktu proses (dengan *warmup* dulu biar angka awalnya nggak loncat).

## Cara Kerja Singkat
- Data tidak diurutkan dulu sebelum masuk pohon, tetapi diacak menggunakan `seed=42` agar bentuk pohonnya lebih seimbang dan hasilnya selalu sama saat diulang
- Batas jumlah data maksimal **10.000** (defaultnya **2.500**)
- Waktu yang ditampilkan adalah **rata-rata per 1 kali jalan** (defaultnya 10 kali ulangan setelah 1 kali pemanasan/*warmup*)

## Cara Menjalankan

### Di Laptop / Komputer
1. *Clone* atau *download* repo ini, lalu masuk ke foldernya.
2. *Install* kebutuhan paket:
   ```bash
   pip install -r requirements.txt
