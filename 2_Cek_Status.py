import streamlit as st
from utils import terapkan_css, muat_data

terapkan_css()

st.header("Cek Status Laporan")
st.write("Pantau perkembangan penanganan laporan kerusakan halte wilayah Kota Depok.")
st.divider()

df_laporan = muat_data()

col_cari, col_status, col_urgensi = st.columns([2, 1, 1])
with col_cari:
    kata_kunci = st.text_input("Cari Nomor Tiket atau Nama Halte", placeholder="Contoh: LPR-001 atau Margonda...")
with col_status:
    filter_status = st.selectbox("Status", ["Semua", "Menunggu Verifikasi", "Sedang Diproses", "Selesai"])
with col_urgensi:
    filter_urgensi = st.selectbox("Urgensi", ["Semua", "Rendah", "Sedang", "Tinggi (Membahayakan Pengguna)"])

df_tampil = df_laporan.copy()

if kata_kunci:
    df_tampil = df_tampil[
        df_tampil["ID"].str.contains(kata_kunci, case=False, na=False) |
        df_tampil["Nama Halte"].str.contains(kata_kunci, case=False, na=False)
    ]

if filter_status != "Semua":
    df_tampil = df_tampil[df_tampil["Status"] == filter_status]

if filter_urgensi != "Semua":
    df_tampil = df_tampil[df_tampil["Tingkat Urgensi"] == filter_urgensi]

st.divider()

if df_tampil.empty:
    st.info("Belum ada data laporan yang sesuai dengan pencarian.")
else:
    kolom_publik = ["ID", "Tanggal", "Nama Halte", "Kategori Kerusakan", "Tingkat Urgensi", "Deskripsi", "Status"]
    st.dataframe(df_tampil[kolom_publik], use_container_width=True, hide_index=True)
