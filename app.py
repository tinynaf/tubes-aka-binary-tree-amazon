import random
import sys
from pathlib import Path

import pandas as pd
import streamlit as st

from src.benchmark import jalankan_benchmark, ukur_rata_rata_ms
from src.binary_tree import PohonBinerKategori
from src.data_loader import muat_data_acak

sys.setrecursionlimit(100000)
BATAS_N_MAKS = 10000
DATA_PATH = Path(__file__).resolve().parent / "amazon_products_sample.csv"

st.set_page_config(
    page_title="Traversal Pohon Biner - O(n)",
    page_icon="🌳",
    layout="wide",
)

st.markdown(
    """
    <style>
        .block-container {
            max-width: 96%;
            padding-top: 2rem;
            padding-bottom: 2.5rem;
        }
        div[data-testid="stVerticalBlockBorderWrapper"] {
            border-radius: 10px;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

st.title("🌳 Traversal Pohon Biner: Iteratif vs Rekursif")
st.caption(
    "Studi kasus: menyusun struktur hierarki kategori & sub-kategori produk "
    "sebagai pohon biner lalu menelusurinya (Preorder, Inorder, Postorder) "
    "pada dataset Amazon Products 2023 dengan kompleksitas waktu O(n)"
)

st.markdown(
    """
**Tim Pengembang:**
- **Nafidhiya Alistiani** (`103012500134`)
- **Najwa Calista Aqilah** (`103012500213`)
- **Raynisa Zahra** (`103012500122`)
"""
)


@st.cache_data
def get_data():
    return muat_data_acak(DATA_PATH, seed=42)


try:
    df = get_data()
except FileNotFoundError:
    st.error("File `amazon_products_sample.csv` tidak ditemukan.")
    st.stop()

daftar_kategori = ["Semua Kategori"] + sorted(df["kategori_utama"].unique().tolist())
if "filter_kategori" not in st.session_state:
    st.session_state["filter_kategori"] = "Semua Kategori"


def acak_kategori():
    pilihan = [k for k in daftar_kategori if k != "Semua Kategori"]
    if pilihan:
        st.session_state["filter_kategori"] = random.choice(pilihan)


c1, c2, c3, c4 = st.columns([2.4, 1.0, 1.2, 1.2], vertical_alignment="bottom")
with c1:
    kategori_terpilih = st.selectbox("Kategori Utama", daftar_kategori, key="filter_kategori")
with c2:
    st.button("Acak Kategori", use_container_width=True, on_click=acak_kategori)

df_sumber = (
    df
    if kategori_terpilih == "Semua Kategori"
    else df[df["kategori_utama"] == kategori_terpilih].reset_index(drop=True)
)
maks_n = min(BATAS_N_MAKS, len(df_sumber))
opsi_n = sorted({x for x in [500, 1000, 2500, 5000, 7500, 10000] if x <= maks_n})
if not opsi_n and maks_n > 0:
    opsi_n = [maks_n]

with c3:
    default_idx = opsi_n.index(2500) if 2500 in opsi_n else len(opsi_n) - 1
    n = st.selectbox("Input size (n)", opsi_n, index=default_idx)
with c4:
    ulang = st.number_input("Pengulangan", min_value=5, max_value=50, value=10, step=5)

jenis_traversal = st.selectbox("Jenis Traversal", ["Preorder", "Inorder", "Postorder"])

if st.button("Bandingkan Iteratif vs Rekursif", type="primary") and n > 0:
    pohon = PohonBinerKategori()
    pohon.bangun_dari_dataframe(df_sumber.iloc[:n])

    log_it, log_re = [], []
    hasil_it = pohon.traversal_iteratif(jenis_traversal, log_it)
    hasil_re = pohon.traversal_rekursif(jenis_traversal, log_re)

    t_it = ukur_rata_rata_ms(lambda: pohon.traversal_iteratif(jenis_traversal), ulang=ulang)
    t_re = ukur_rata_rata_ms(lambda: pohon.traversal_rekursif(jenis_traversal), ulang=ulang)

    kiri, kanan = st.columns(2)
    with kiri:
        with st.container(border=True):
            st.markdown("### Iteratif")
            st.caption("Stack eksplisit · Waktu O(n)")
            m1, m2 = st.columns(2)
            m1.metric("Rata-rata Waktu", f"{t_it:.3f} ms")
            m2.metric("Node Dikunjungi", len(hasil_it))
            st.dataframe(
                pd.DataFrame(log_it[:30], columns=["Kedalaman", "Kategori", "Sub-Kategori", "Judul"]),
                hide_index=True,
                use_container_width=True,
            )
            st.caption("Tabel 1. Cuplikan 30 langkah traversal iteratif.")

    with kanan:
        with st.container(border=True):
            st.markdown("### Rekursif")
            st.caption("Call stack rekursi · Waktu O(n)")
            m1, m2 = st.columns(2)
            m1.metric("Rata-rata Waktu", f"{t_re:.3f} ms")
            m2.metric("Node Dikunjungi", len(hasil_re))
            st.dataframe(
                pd.DataFrame(log_re[:30], columns=["Kedalaman", "Kategori", "Sub-Kategori", "Judul"]),
                hide_index=True,
                use_container_width=True,
            )
            st.caption("Tabel 2. Cuplikan 30 langkah traversal rekursif.")

    df_waktu = jalankan_benchmark(df_sumber, jenis_traversal, n_maks=n, ulang=ulang)
    st.subheader("Perbandingan Running Time vs Input Size (n)")
    st.line_chart(df_waktu, x="n", y=["Iteratif (ms)", "Rekursif (ms)"])
    st.caption("Gambar 1. Grafik rata-rata waktu traversal (ms) terhadap jumlah node (n).")
    st.dataframe(df_waktu, hide_index=True, use_container_width=True)
    st.caption("Tabel 3. Rekap rata-rata waktu eksekusi iteratif dan rekursif per ukuran n.")
