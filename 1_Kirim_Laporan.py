import streamlit as st
import pandas as pd
from datetime import datetime
from utils import terapkan_css, muat_data, simpan_data, buat_id_baru, DAFTAR_HALTE_DEPOK

terapkan_css()

st.header("Kirim Laporan Kerusakan Halte Depok")
st.write("Sampaikan kondisi kerusakan fasilitas halte di wilayah Kota Depok agar segera ditindaklanjuti.")
st.divider()

df_laporan = muat_data()

with st.form("form_laporan_baru", clear_on_submit=True):
    col1, col2 = st.columns(2)
    with col1:
        nama_pelapor = st.text_input("Nama Pelapor", placeholder="Contoh: Budi Santoso")
        halte_pilihan = st.selectbox("Pilih Halte (Area Kota Depok)", DAFTAR_HALTE_DEPOK)
        halte_custom = st.text_input(
            "Keterangan Nama Halte Lainnya (Opsional)",
            placeholder="Isi jika memilih 'Halte Lainnya (Area Kota Depok)'"
        )
    with col2:
        kategori = st.selectbox(
            "Kategori Kerusakan",
            [
                "Atap / Kanopi Rusak",
                "Tempat Duduk Rusak / Hilang",
                "Lampu Penerangan Mati",
                "Papan Informasi / Rute Rusak",
                "Lantai / Akses Difabel Rusak",
                "Kebersihan / Vandalisme",
                "Lainnya"
            ]
        )
        urgensi = st.selectbox(
            "Tingkat Urgensi",
            ["Rendah", "Sedang", "Tinggi (Membahayakan Pengguna)"]
        )

    deskripsi = st.text_area(
        "Detail Kondisi Kerusakan",
        placeholder="Jelaskan kondisi kerusakan secara spesifik agar petugas mudah melakukan pengecekan...",
        height=130
    )

    submit_btn = st.form_submit_button("Kirim Laporan")

    if submit_btn:
        if halte_pilihan == "Halte Lainnya (Area Kota Depok)":
            nama_halte_final = halte_custom.strip()
        else:
            nama_halte_final = halte_pilihan

        if not nama_pelapor.strip() or not nama_halte_final or not deskripsi.strip():
            st.warning("Harap lengkapi Nama Pelapor, Nama Halte di area Depok, dan Detail Kondisi Kerusakan.")
        else:
            id_baru = buat_id_baru(df_laporan)
            waktu_sekarang = datetime.now().strftime("%Y-%m-%d %H:%M")

            baris_baru = pd.DataFrame([{
                "ID": id_baru,
                "Tanggal": waktu_sekarang,
                "Nama Pelapor": nama_pelapor.strip(),
                "Nama Halte": nama_halte_final,
                "Kategori Kerusakan": kategori,
                "Tingkat Urgensi": urgensi,
                "Deskripsi": deskripsi.strip(),
                "Status": "Menunggu Verifikasi"
            }])

            df_laporan = pd.concat([df_laporan, baris_baru], ignore_index=True)
            simpan_data(df_laporan)
            st.success(f"Laporan terkirim dengan Nomor Tiket: {id_baru}")
            st.info("Simpan nomor tiket di atas untuk memantau perkembangan perbaikan pada menu Cek Status.")
