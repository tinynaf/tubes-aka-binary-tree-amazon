import time
import pandas as pd
from src.binary_tree import PohonBinerKategori

UKURAN_BENCHMARK_DEFAULT = [500, 1000, 2500, 5000, 7500, 10000]


def ukur_rata_rata_ms(fungsi, ulang=10):
    fungsi()
    mulai = time.perf_counter()
    for _ in range(ulang):
        fungsi()
    return ((time.perf_counter() - mulai) * 1000.0) / ulang


def jalankan_benchmark(df_sumber, jenis_traversal, n_maks, ulang=10):
    titik_n = [u for u in UKURAN_BENCHMARK_DEFAULT if u <= n_maks]
    if not titik_n and n_maks > 0:
        titik_n = [n_maks]

    baris = []
    for u in titik_n:
        pohon = PohonBinerKategori()
        pohon.bangun_dari_dataframe(df_sumber.iloc[:u])
        baris.append(
            {
                "n": u,
                "Iteratif (ms)": ukur_rata_rata_ms(
                    lambda p=pohon, j=jenis_traversal: p.traversal_iteratif(j),
                    ulang=ulang,
                ),
                "Rekursif (ms)": ukur_rata_rata_ms(
                    lambda p=pohon, j=jenis_traversal: p.traversal_rekursif(j),
                    ulang=ulang,
                ),
            }
        )
    return pd.DataFrame(baris)
