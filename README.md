# Analisis Traversal Pohon Biner (Amazon Products 2023)

Aplikasi web Streamlit untuk membandingkan waktu eksekusi traversal pohon biner (**Preorder**, **Inorder**, **Postorder**) secara **Iteratif** dan **Rekursif** pada dataset **Amazon Products 2023**.

## Tautan
- **Live Streamlit App:** https://tubes-aka-binary-tree-amazon-ehljk3wcxdns5ew7aug3bh.streamlit.app/
- **Repositori GitHub:** https://github.com/tinynaf/tubes-aka-binary-tree-amazon

## Anggota Kelompok
- **Nafidhiya Alistiani** (`103012500134`)
- **Najwa Calista Aqilah** (`103012500213`)
- **Raynisa Zahra** (`103012500122`)

## Struktur Repositori
- `app.py` — Antarmuka utama Streamlit, kontrol parameter, dan visualisasi.
- `amazon_products_sample.csv` — Dataset sampel produk Amazon 2023.
- `requirements.txt` — Dependensi utama (`streamlit`, `pandas`).
- `archive/` — Arsip skrip versi awal.
- `src/`
  - `__init__.py` — Penanda paket Python.
  - `data_loader.py` — Pemuatan data dan pengacakan deterministik (`seed=42`).
  - `binary_tree.py` — Struktur `NodeProduk`, pembangunan BST, serta traversal iteratif & rekursif.
  - `benchmark.py` — Pengukuran rata-rata waktu eksekusi (dengan *warmup*).

## Cara Menjalankan
1. *Clone* repositori dan masuk ke foldernya:
   ```bash
   git clone [https://github.com/tinynaf/tubes-aka-binary-tree-amazon.git](https://github.com/tinynaf/tubes-aka-binary-tree-amazon.git)
   cd tubes-aka-binary-tree-amazon
