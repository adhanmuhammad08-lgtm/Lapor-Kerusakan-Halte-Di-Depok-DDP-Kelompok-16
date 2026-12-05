import os
import pandas as pd
import streamlit as st

FILE_CSV = "laporan_halte.csv"
ADMIN_PIN = "admin123"

KOLOM_DATA = [
    "ID",
    "Tanggal",
    "Nama Pelapor",
    "Nama Halte",
    "Kategori Kerusakan",
    "Tingkat Urgensi",
    "Deskripsi",
    "Status"
]

DAFTAR_HALTE_DEPOK = [
    "Halte Terminal Depok (Margonda)",
    "Halte Balai Kota Depok",
    "Halte ITC Depok",
    "Halte Ramanda",
    "Halte Pesona Khayangan",
    "Halte Juanda (Margonda)",
    "Halte Stasiun Pondok Cina",
    "Halte Margo City / Detos",
    "Halte Universitas Indonesia (UI)",
    "Halte Universitas Gunadarma (Kelapa Dua)",
    "Halte Kelapa Dua (Akses UI)",
    "Halte RTM / Tugu Cimanggis",
    "Halte Simpang Depok (Bogor Raya)",
    "Halte Jatijajar",
    "Halte Sawangan / Bojongsari",
    "Halte Cinere Mall",
    "Halte Stasiun Depok Baru",
    "Halte Stasiun Depok Lama",
    "Halte Lainnya (Area Kota Depok)"
]

def terapkan_css():
    st.markdown("""
        <style>
            .block-container {
                padding-top: 2rem;
                padding-bottom: 2rem;
                max-width: 1000px;
            }
            h1, h2, h3 {
                font-weight: 600;
                letter-spacing: -0.02em;
            }
            .stButton > button {
                border-radius: 4px;
                font-weight: 500;
            }
            div[data-testid="stMetricValue"] {
                font-size: 1.8rem;
                font-weight: 600;
            }
        </style>
    """, unsafe_allow_html=True)

def muat_data():
    if not os.path.exists(FILE_CSV) or os.stat(FILE_CSV).st_size == 0:
        df_awal = pd.DataFrame(columns=KOLOM_DATA)
        df_awal.to_csv(FILE_CSV, index=False)
        return df_awal
    try:
        df = pd.read_csv(FILE_CSV)
        for col in KOLOM_DATA:
            if col not in df.columns:
                df[col] = "-"
        return df[KOLOM_DATA]
    except Exception:
        return pd.DataFrame(columns=KOLOM_DATA)

def simpan_data(df):
    df.to_csv(FILE_CSV, index=False)

def buat_id_baru(df):
    if df.empty:
        return "LPR-001"
    angka_id = []
    for item in df["ID"]:
        try:
            angka_id.append(int(str(item).split("-")[1]))
        except Exception:
            pass
    nomor_baru = (max(angka_id) + 1) if angka_id else (len(df) + 1)
    return f"LPR-{nomor_baru:03d}"
