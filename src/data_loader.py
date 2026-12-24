import pandas as pd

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
    label = str(raw_cat).strip()
    if not label or label.lower() == "nan":
        return "Umum", "Umum"
    if ":" in label:
        bagian = [b.strip() for b in label.split(":", 1)]
        return (bagian[0] or "Umum"), (bagian[1] if len(bagian) > 1 and bagian[1] else label)
    return PETA_KATEGORI_UTAMA.get(label, label), label


def muat_data_acak(path_csv, seed=42):
    df = pd.read_csv(path_csv)
    df = df.dropna(subset=["title", "category_name"]).copy()

    pasangan = df["category_name"].apply(ekstrak_hierarki_kategori)
    df["kategori_utama"] = [p[0] for p in pasangan]
    df["sub_kategori"] = [p[1] for p in pasangan]
    df["harga_num"] = pd.to_numeric(df.get("price", 0), errors="coerce").fillna(0.0)
    df["rating_num"] = pd.to_numeric(df.get("rating", 0.0), errors="coerce").fillna(0.0)

    return df.sample(frac=1.0, random_state=seed).reset_index(drop=True)
