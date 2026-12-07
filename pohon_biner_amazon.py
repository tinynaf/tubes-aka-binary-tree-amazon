import time
import matplotlib.pyplot as plt
import pandas as pd
import streamlit as st

st.set_page_config(
    page_title="Traversal Pohon Biner - BigO(n) - Amazon 2023",
    layout="wide",
)

st.title("🌳 Traversal Pohon Biner: Preorder, Inorder & Postorder")
st.caption("Studi kasus: Penelusuran katalog produk dan analisis kompleksitas waktu BigO (n) pada dataset Amazon Products 2023")

st.markdown("**Tim Pengembang:**")
st.markdown(
    """
    - **Nafidhiya Alistiani** (`103012500134`)
    - **Najwa Calista Aqila** (`103012500213`)
    - **Raynisa Zahra** (`103012500122`)
    """
)
st.divider()

DATA_FILE = "amazon_products_sample.csv"

class NodeProduk:
    def __init__(self, key, title, category, price, rating):
        self.key = key
        self.title = title
        self.category = category
        self.price = price
        self.rating = rating
        self.left = None
        self.right = None


class BinarySearchTree:
    def __init__(self):
        self.root = None

    def insert(self, key, title, category, price, rating):
        new_node = NodeProduk(key, title, category, price, rating)
        if self.root is None:
            self.root = new_node
            return

        current = self.root
        while True:
            if key < current.key:
                if current.left is None:
                    current.left = new_node
                    return
                current = current.left
            else:
                if current.right is None:
                    current.right = new_node
                    return
                current = current.right

    def preorder(self, node, hasil):
        if node is None:
            return
        hasil.append((node.key, node.title, node.category, node.price, node.rating))
        self.preorder(node.left, hasil)
        self.preorder(node.right, hasil)

    def inorder(self, node, hasil):
        if node is None:
            return
        self.inorder(node.left, hasil)
        hasil.append((node.key, node.title, node.category, node.price, node.rating))
        self.inorder(node.right, hasil)

    def postorder(self, node, hasil):
        if node is None:
            return
        self.postorder(node.left, hasil)
        self.postorder(node.right, hasil)
        hasil.append((node.key, node.title, node.category, node.price, node.rating))


@st.cache_data(show_spinner="Memuat data sampel katalog Amazon...")
def muat_data(path_csv):
    df = pd.read_csv(path_csv)
    df = df.dropna(subset=["title", "price"]).copy()
    df["price_num"] = pd.to_numeric(df["price"], errors="coerce")
    df = df.dropna(subset=["price_num"])
    df["category_name"] = df.get("category_name", pd.Series(["Umum"] * len(df))).fillna("Umum")
    df["rating_val"] = df.get("rating", pd.Series([0.0] * len(df))).fillna(0.0)
    return df.reset_index(drop=True)


def bangun_bst(df_subset, basis_kunci):
    bst = BinarySearchTree()
    for idx, row in df_subset.iterrows():
        if basis_kunci == "Harga (Price)":
            key = (float(row["price_num"]), int(idx))
        else:
            key = (str(row["title"]).lower(), int(idx))

        bst.insert(
            key=key,
            title=str(row["title"]),
            category=str(row["category_name"]),
            price=float(row["price_num"]),
            rating=row["rating_val"],
        )
    return bst


def jalankan_traversal(bst, jenis):
    hasil = []
    mulai = time.perf_counter()
    if jenis == "Preorder":
        bst.preorder(bst.root, hasil)
    elif jenis == "Inorder":
        bst.inorder(bst.root, hasil)
    elif jenis == "Postorder":
        bst.postorder(bst.root, hasil)
    durasi_ms = (time.perf_counter() - mulai) * 1000
    return hasil, durasi_ms


st.title("Traversal Pohon Biner *Preorder*, *Inorder*, & *Postorder* — Amazon Products 2023")
st.caption("Analisis algoritma dan kompleksitas waktu traversal BigO(n) menggunakan data sampel CSV.")

try:
    df = muat_data(DATA_FILE)
except FileNotFoundError:
    st.error(f"File `{DATA_FILE}` tidak ditemukan di repository. Pastikan file CSV sudah di-upload.")
    st.stop()

total_tersedia = len(df)
if total_tersedia == 0:
    st.warning("Data sampel kosong setelah pembersihan.")
    st.stop()

st.sidebar.header("Pengaturan Eksperimen")
max_slider = min(150000, total_tersedia)
min_slider = min(100, max_slider)
default_n = min(10000, max_slider)

n_data = st.sidebar.slider(
    "Jumlah data produk (n)",
    min_value=min_slider,
    max_value=max_slider,
    value=default_n,
    step=500 if max_slider >= 500 else 1,
)

basis_kunci = st.sidebar.selectbox(
    "Kunci urutan pohon biner",
    ["Harga (Price)", "Judul Produk (Title)"],
)

jenis_traversal = st.sidebar.selectbox(
    "Jenis traversal",
    ["Preorder", "Inorder", "Postorder"],
)

df_aktif = df.iloc[:n_data]
bst_aktif = bangun_bst(df_aktif, basis_kunci)
hasil_traversal, waktu_ms = jalankan_traversal(bst_aktif, jenis_traversal)

col1, col2, col3 = st.columns(3)
col1.metric("Jumlah Node (n)", f"{len(hasil_traversal):,}")
col2.metric("Waktu Traversal", f"{waktu_ms:.3f} ms")
col3.metric("Kompleksitas Waktu", "O(n)")

st.subheader(f"Cuplikan Hasil Traversal {jenis_traversal} (25 Node Pertama)")
df_hasil = pd.DataFrame(
    [
        {
            "Urutan": i + 1,
            "Kategori": item[2],
            "Judul Produk": item[1],
            "Harga": item[3],
            "Rating": item[4],
        }
        for i, item in enumerate(hasil_traversal[:25])
    ]
)
st.dataframe(df_hasil, use_container_width=True)

st.divider()
st.subheader("Benchmark Kompleksitas Waktu Traversal $O(n)$")
st.write(
    "Traversal pohon biner mengunjungi setiap node tepat satu kali sehingga pertumbuhan waktunya "
    "mengikuti orde linear BigO (n) terhadap jumlah data."
)

if st.button("Jalankan Benchmark"):
    titik_n = sorted(
        list(
            {
                max(50, max_slider // 10),
                max(100, (max_slider * 2) // 10),
                max(150, (max_slider * 4) // 10),
                max(200, (max_slider * 7) // 10),
                max_slider,
            }
        )
    )

    data_grafik = {"n": titik_n, "Preorder (ms)": [], "Inorder (ms)": [], "Postorder (ms)": []}

    with st.spinner("Menghitung waktu eksekusi traversal untuk berbagai ukuran n..."):
        for ukuran in titik_n:
            bst_uji = bangun_bst(df.iloc[:ukuran], basis_kunci)
            _, t_pre = jalankan_traversal(bst_uji, "Preorder")
            _, t_in = jalankan_traversal(bst_uji, "Inorder")
            _, t_post = jalankan_traversal(bst_uji, "Postorder")
            data_grafik["Preorder (ms)"].append(t_pre)
            data_grafik["Inorder (ms)"].append(t_in)
            data_grafik["Postorder (ms)"].append(t_post)

    df_bench = pd.DataFrame(data_grafik)
    st.dataframe(df_bench, use_container_width=True)

    fig, ax = plt.subplots(figsize=(8, 4))
    ax.plot(df_bench["n"], df_bench["Preorder (ms)"], marker="o", label="Preorder")
    ax.plot(df_bench["n"], df_bench["Inorder (ms)"], marker="s", label="Inorder")
    ax.plot(df_bench["n"], df_bench["Postorder (ms)"], marker="^", label="Postorder")
    ax.set_title("Perbandingan Waktu Traversal terhadap Jumlah Node (n)")
    ax.set_xlabel("Jumlah Node (n)")
    ax.set_ylabel("Waktu Eksekusi (ms)")
    ax.legend()
    ax.grid(True, linestyle="--", alpha=0.5)
    st.pyplot(fig)
