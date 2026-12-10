import random
import sys
import time

import pandas as pd
import streamlit as st

sys.setrecursionlimit(300000)

# =============================================================
# 1. KONFIGURASI HALAMAN & IDENTITAS TIM (ANTARMUKA UTAMA)
# =============================================================
st.set_page_config(
    page_title="Traversal Pohon Biner - BigO(n) - Amazon 2023",
    layout="wide",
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


# =============================================================
# 2. LOAD & PEMETAAN KATEGORI + SUB-KATEGORI
# =============================================================
PETA_KATEGORI_UTAMA = {
    "Girls' Clothing": "Fashion & Pakaian",
    "Men's Shoes": "Fashion & Pakaian",
    "Men's Clothing": "Fashion & Pakaian",
    "Boys' Clothing": "Fashion & Pakaian",
    "Men's Accessories": "Fashion & Pakaian",
    "Boys' Watches": "Fashion & Pakaian",
    "PlayStation 4 Games, Consoles & Accessories": "Gaming & Konsol",
    "Video Games": "Gaming & Konsol",
    "Xbox 360 Games, Consoles & Accessories": "Gaming & Konsol",
    "Wii U Games, Consoles & Accessories": "Gaming & Konsol",
    "PlayStation Vita Games, Consoles & Accessories": "Gaming & Konsol",
    "Office Electronics": "Elektronik & Rumah Tangga",
    "Headphones & Earbuds": "Elektronik & Rumah Tangga",
    "Televisions & Video Products": "Elektronik & Rumah Tangga",
    "Light Bulbs": "Elektronik & Rumah Tangga",
    "Vacuum Cleaners & Floor Care": "Elektronik & Rumah Tangga",
    "Smart Home: Security Cameras and Systems": "Elektronik & Rumah Tangga",
    "Smart Home: Voice Assistants and Hubs": "Elektronik & Rumah Tangga",
    "Sports & Outdoor Play Toys": "Mainan & Hobi",
    "Slot Cars, Race Tracks & Accessories": "Mainan & Hobi",
    "Kids' Play Tractors": "Mainan & Hobi",
    "Suitcases": "Perlengkapan Perjalanan",
    "Industrial Materials": "Industri & Kerajinan",
    "Fabric Decorating": "Industri & Kerajinan",
    "Additive Manufacturing Products": "Industri & Kerajinan",
    "Shaving & Hair Removal Products": "Kesehatan & Perawatan",
    "Pregnancy & Maternity Products": "Kesehatan & Perawatan",
}


def ekstrak_hierarki_kategori(raw_cat):
    """Membentuk pasangan (Kategori Utama, Sub-Kategori) dari kolom category_name."""
    label = str(raw_cat).strip()
    if not label or label.lower() == "nan":
        return "Umum", "Umum"

    if ":" in label:
        bagian = [b.strip() for b in label.split(":", 1)]
        utama = bagian[0] if bagian[0] else "Umum"
        sub = bagian[1] if len(bagian) > 1 and bagian[1] else label
        return utama, sub

    utama = PETA_KATEGORI_UTAMA.get(label, label)
    return utama, label


@st.cache_data
def load_data(path):
    """Memuat CSV sampel, membersihkan data, dan menambahkan kolom kategori & sub-kategori."""
    df = pd.read_csv(path)
    df = df.dropna(subset=["title", "category_name"]).copy()

    pasangan = df["category_name"].apply(ekstrak_hierarki_kategori)
    df["kategori_utama"] = [p[0] for p in pasangan]
    df["sub_kategori"] = [p[1] for p in pasangan]

    df["price_num"] = pd.to_numeric(df["price"], errors="coerce").fillna(0.0)
    df["rating_num"] = pd.to_numeric(df["rating"], errors="coerce").fillna(0.0)

    df = df.sort_values(["kategori_utama", "sub_kategori", "title"]).reset_index(drop=True)
    return df


# =============================================================
# 3. STRUKTUR POHON BINER & ALGORITMA TRAVERSAL (ITERATIF & REKURSIF)
# =============================================================
class NodeProduk:
    def __init__(self, key, kategori_utama, sub_kategori, title, price, rating):
        self.key = key
        self.kategori_utama = kategori_utama
        self.sub_kategori = sub_kategori
        self.title = title
        self.price = price
        self.rating = rating
        self.left = None
        self.right = None


class PohonBinerKategori:
    def __init__(self):
        self.root = None

    def bangun_dari_dataframe(self, df_sub):
        """Menyusun node produk ke dalam pohon biner berdasarkan hierarki kategori & sub-kategori."""
        self.root = None
        for idx, row in enumerate(df_sub.itertuples(index=False)):
            kunci = (
                str(row.kategori_utama).lower(),
                str(row.sub_kategori).lower(),
                str(row.title).lower(),
                idx,
            )
            node_baru = NodeProduk(
                key=kunci,
                kategori_utama=str(row.kategori_utama),
                sub_kategori=str(row.sub_kategori),
                title=str(row.title),
                price=float(row.price_num),
                rating=float(row.rating_num),
            )
            if self.root is None:
                self.root = node_baru
                continue

            curr = self.root
            while True:
                if kunci < curr.key:
                    if curr.left is None:
                        curr.left = node_baru
                        break
                    curr = curr.left
                else:
                    if curr.right is None:
                        curr.right = node_baru
                        break
                    curr = curr.right

    @staticmethod
    def _format_node(node):
        return (
            node.kategori_utama,
            node.sub_kategori,
            node.title,
            node.price,
            node.rating,
        )

    # ---------- TRAVERSAL ITERATIF (MEMAKAI STACK EKSPLISIT) ----------
    def traversal_iteratif(self, jenis, log=None):
        hasil = []
        if self.root is None:
            return hasil

        if jenis == "Preorder":
            stack = [(self.root, 1)]
            while stack:
                node, kedalaman = stack.pop()
                if log is not None:
                    log.append((kedalaman, node.kategori_utama, node.sub_kategori, node.title[:45]))
                hasil.append(self._format_node(node))
                if node.right is not None:
                    stack.append((node.right, kedalaman + 1))
                if node.left is not None:
                    stack.append((node.left, kedalaman + 1))

        elif jenis == "Inorder":
            stack = []
            curr = self.root
            kedalaman = 1
            while curr is not None or stack:
                while curr is not None:
                    stack.append((curr, kedalaman))
                    curr = curr.left
                    kedalaman += 1
                curr, kedalaman = stack.pop()
                if log is not None:
                    log.append((kedalaman, curr.kategori_utama, curr.sub_kategori, curr.title[:45]))
                hasil.append(self._format_node(curr))
                curr = curr.right
                kedalaman += 1

        elif jenis == "Postorder":
            stack1 = [(self.root, 1)]
            stack2 = []
            while stack1:
                node, kedalaman = stack1.pop()
                stack2.append((node, kedalaman))
                if node.left is not None:
                    stack1.append((node.left, kedalaman + 1))
                if node.right is not None:
                    stack1.append((node.right, kedalaman + 1))
            while stack2:
                node, kedalaman = stack2.pop()
                if log is not None:
                    log.append((kedalaman, node.kategori_utama, node.sub_kategori, node.title[:45]))
                hasil.append(self._format_node(node))

        return hasil

    # ---------- TRAVERSAL REKURSIF ----------
    def traversal_rekursif(self, jenis, log=None):
        hasil = []

        def _preorder(node, kedalaman):
            if node is None:
                return
            if log is not None:
                log.append((kedalaman, node.kategori_utama, node.sub_kategori, node.title[:45]))
            hasil.append(self._format_node(node))
            _preorder(node.left, kedalaman + 1)
            _preorder(node.right, kedalaman + 1)

        def _inorder(node, kedalaman):
            if node is None:
                return
            _inorder(node.left, kedalaman + 1)
            if log is not None:
                log.append((kedalaman, node.kategori_utama, node.sub_kategori, node.title[:45]))
            hasil.append(self._format_node(node))
            _inorder(node.right, kedalaman + 1)

        def _postorder(node, kedalaman):
            if node is None:
                return
            _postorder(node.left, kedalaman + 1)
            _postorder(node.right, kedalaman + 1)
            if log is not None:
                log.append((kedalaman, node.kategori_utama, node.sub_kategori, node.title[:45]))
            hasil.append(self._format_node(node))

        if jenis == "Preorder":
            _preorder(self.root, 1)
        elif jenis == "Inorder":
            _inorder(self.root, 1)
        elif jenis == "Postorder":
            _postorder(self.root, 1)

        return hasil


def ukur_waktu(fungsi, ulang):
    """Mengukur total waktu eksekusi suatu fungsi dalam milidetik (ms)."""
    mulai = time.perf_counter()
    for _ in range(ulang):
        fungsi()
    return (time.perf_counter() - mulai) * 1000


# =============================================================
# 4. CALLBACK ACAK KATEGORI & INPUT PENGGUNA
# =============================================================
try:
    df = load_data("amazon_products_sample.csv")
except FileNotFoundError:
    st.error("File `amazon_products_sample.csv` tidak ditemukan di repository.")
    st.stop()

daftar_kategori = ["Semua Kategori"] + sorted(df["kategori_utama"].unique().tolist())


def acak_kategori():
    pilihan = [k for k in daftar_kategori if k != "Semua Kategori"]
    if pilihan:
        st.session_state["filter_kategori"] = random.choice(pilihan)


st.subheader("🧭 Pengaturan Navigasi & Eksperimen")

if "filter_kategori" not in st.session_state:
    st.session_state["filter_kategori"] = "Semua Kategori"

c1, c2, c3, c4 = st.columns([2.2, 1.2, 1.5, 1.3])

with c1:
    kategori_terpilih = st.selectbox(
        "Kategori Utama",
        daftar_kategori,
        key="filter_kategori",
    )

with c2:
    st.write("")
    st.write("")
    st.button("🎲 Acak Kategori", use_container_width=True, on_click=acak_kategori)

df_sumber = (
    df if kategori_terpilih == "Semua Kategori"
    else df[df["kategori_utama"] == kategori_terpilih].reset_index(drop=True)
)
maks_n = len(df_sumber)

with c3:
    opsi_n = sorted(list({min(1000, maks_n), min(5000, maks_n), min(10000, maks_n), min(25000, maks_n), maks_n}))
    opsi_n = [x for x in opsi_n if x > 0]
    n = st.selectbox("Input size (n)", opsi_n, index=len(opsi_n) - 1 if opsi_n else 0)

with c4:
    ulang = st.number_input("Pengulangan", min_value=1, max_value=200, value=20, step=5)

jenis_traversal = st.selectbox(
    "Jenis Traversal Pohon Biner",
    ["Preorder", "Inorder", "Postorder"],
)

st.caption(
    f"Total data tersedia pada cakupan ini: {maks_n:,} produk "
    "(dikelompokkan berdasarkan Kategori Utama -> Sub-Kategori -> Judul Produk)"
)

bandingkan = st.button("Bandingkan Iteratif vs Rekursif", type="primary")


# =============================================================
# 5. PROSES, PERBANDINGAN KARTU, TABEL & GRAFIK RUNNING TIME
# =============================================================
if bandingkan and n > 0:
    sub_df = df_sumber.iloc[:n]
    pohon = PohonBinerKategori()
    pohon.bangun_dari_dataframe(sub_df)

    log_it, log_re = [], []
    hasil_it = pohon.traversal_iteratif(jenis_traversal, log_it)
    hasil_re = pohon.traversal_rekursif(jenis_traversal, log_re)

    t_it = ukur_waktu(lambda p=pohon, j=jenis_traversal: p.traversal_iteratif(j), ulang)
    t_re = ukur_waktu(lambda p=pohon, j=jenis_traversal: p.traversal_rekursif(j), ulang)

    df_hasil = pd.DataFrame(
        hasil_it,
        columns=["Kategori Utama", "Sub-Kategori", "Judul Produk", "Harga", "Rating"],
    )
    rekap_kat = (
        df_hasil.groupby(["Kategori Utama", "Sub-Kategori"], as_index=False)
        .agg(Jumlah_Produk=("Judul Produk", "count"), Rata_Rata_Harga=("Harga", "mean"))
    )

    st.success(
        f"Traversal **{jenis_traversal}** selesai untuk **{n:,} node** "
        f"({df_hasil['Kategori Utama'].nunique()} kategori utama · "
        f"{df_hasil['Sub-Kategori'].nunique()} sub-kategori)."
    )

    with st.expander("🗂️ Rekap Kelompok Kategori & Sub-Kategori Hasil Traversal"):
        st.dataframe(rekap_kat, hide_index=True, use_container_width=True)

    kiri, kanan = st.columns(2)

    with kiri:
        with st.container(border=True):
            st.markdown("### 🔵 Iteratif")
            st.caption("Stack eksplisit · Kompleksitas Waktu O(n)")

            m1, m2 = st.columns(2)
            m1.metric(f"Waktu ({ulang}x)", f"{t_it:.3f} ms")
            m2.metric("Node Dikunjungi", len(hasil_it))

            st.dataframe(
                pd.DataFrame(
                    log_it[:50],
                    columns=["Kedalaman", "Kategori Utama", "Sub-Kategori", "Cuplikan Produk"],
                ),
                hide_index=True,
                use_container_width=True,
            )

    with kanan:
        with st.container(border=True):
            st.markdown("### 🟠 Rekursif")
            st.caption("Call stack rekursi · Kompleksitas Waktu O(n)")

            m1, m2 = st.columns(2)
            m1.metric(f"Waktu ({ulang}x)", f"{t_re:.3f} ms")
            m2.metric("Node Dikunjungi", len(hasil_re))

            st.dataframe(
                pd.DataFrame(
                    log_re[:50],
                    columns=["Kedalaman", "Kategori Utama", "Sub-Kategori", "Cuplikan Produk"],
                ),
                hide_index=True,
                use_container_width=True,
            )

    lebih_cepat = "Iteratif" if t_it < t_re else "Rekursif"
    selisih = abs(t_it - t_re)
    st.info(
        f"**{lebih_cepat}** lebih cepat **{selisih:.3f} ms** untuk **{ulang}x** traversal "
        f"**{jenis_traversal}** pada **{n:,} node**. Keduanya mengunjungi seluruh node tepat satu kali "
        "sehingga pertumbuhan waktunya mengikuti kompleksitas **O(n)**."
    )

    st.subheader("📈 Tabel & Grafik Running Time vs Input Size (n)")

    titik_uji = sorted(
        list(
            {
                max(10, n // 5),
                max(20, (n * 2) // 5),
                max(30, (n * 3) // 5),
                max(40, (n * 4) // 5),
                n,
            }
        )
    )
    titik_uji = [u for u in titik_uji if u <= maks_n and u > 0]

    baris_waktu = []
    for u in titik_uji:
        p_uji = PohonBinerKategori()
        p_uji.bangun_dari_dataframe(df_sumber.iloc[:u])
        baris_waktu.append(
            {
                "n": u,
                "Iteratif (ms)": ukur_waktu(
                    lambda p=p_uji, j=jenis_traversal: p.traversal_iteratif(j),
                    ulang,
                ),
                "Rekursif (ms)": ukur_waktu(
                    lambda p=p_uji, j=jenis_traversal: p.traversal_rekursif(j),
                    ulang,
                ),
            }
        )

    df_waktu = pd.DataFrame(baris_waktu)
    st.line_chart(df_waktu, x="n", y=["Iteratif (ms)", "Rekursif (ms)"])
    st.dataframe(df_waktu, hide_index=True, use_container_width=True)
