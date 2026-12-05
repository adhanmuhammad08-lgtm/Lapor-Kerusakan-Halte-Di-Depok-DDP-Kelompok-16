import streamlit as st
from utils import terapkan_css, muat_data

st.set_page_config(
    page_title="LaporHalte Depok",
    layout="wide"
)

def halaman_beranda():
    terapkan_css()
    st.title("LaporHalte Depok")
    st.caption("Sistem Informasi Pelaporan dan Pemantauan Kerusakan Fasilitas Halte Wilayah Kota Depok")
    st.divider()

    df = muat_data()

    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Total Laporan", len(df))
    col2.metric("Menunggu Verifikasi", len(df[df["Status"] == "Menunggu Verifikasi"]))
    col3.metric("Sedang Diproses", len(df[df["Status"] == "Sedang Diproses"]))
    col4.metric("Selesai Diperbaiki", len(df[df["Status"] == "Selesai"]))

    st.divider()

    col_kiri, col_kanan = st.columns(2)
    with col_kiri:
        st.subheader("Cara Melapor")
        st.write(
            "1. Pilih menu **Kirim Laporan** di sebelah kiri.\n"
            "2. Isi nama pelapor, pilih halte di wilayah Kota Depok, dan rincian kerusakan.\n"
            "3. Simpan nomor tiket yang muncul setelah laporan dikirim.\n"
            "4. Pantau progres perbaikan melalui menu **Cek Status**."
        )
    with col_kanan:
        st.subheader("Wilayah Layanan & Fasilitas")
        st.write(
            "- Khusus halte transportasi umum di area **Kota Depok** (Koridor Margonda, Juanda, Kelapa Dua, Sawangan, Cinere, dll.)\n"
            "- Atap, kanopi, dan tiang penyangga halte\n"
            "- Tempat duduk dan area tunggu penumpang\n"
            "- Lampu penerangan, papan rute, serta lantai akses difabel"
        )

    st.divider()
    st.caption("Kelompok 16 - Dasar-Dasar Pemrograman")

navigasi = st.navigation([
    st.Page(halaman_beranda, title="Beranda", default=True),
    st.Page("pages/1_Kirim_Laporan.py", title="Kirim Laporan"),
    st.Page("pages/2_Cek_Status.py", title="Cek Status"),
    st.Page("pages/3_Panel_Petugas.py", title="Panel Petugas"),
])
navigasi.run()
