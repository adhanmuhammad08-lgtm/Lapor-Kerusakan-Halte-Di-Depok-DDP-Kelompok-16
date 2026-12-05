import streamlit as st
from datetime import datetime
from utils import terapkan_css, muat_data, simpan_data, ADMIN_PIN

terapkan_css()

if "is_admin" not in st.session_state:
    st.session_state.is_admin = False

st.header("Panel Petugas - Dishub / Pengelola Halte Depok")
st.write("Akses khusus pengelola untuk verifikasi, pembaruan status, dan rekapitulasi laporan.")
st.divider()

if not st.session_state.is_admin:
    col_pin, col_btn = st.columns([2, 1])
    with col_pin:
        pin_input = st.text_input("PIN Petugas", type="password", placeholder="Masukkan PIN...")
    with col_btn:
        st.write("")
        st.write("")
        if st.button("Masuk", use_container_width=True):
            if pin_input == ADMIN_PIN:
                st.session_state.is_admin = True
                st.rerun()
            else:
                st.error("PIN tidak sesuai.")
else:
    col_info, col_logout = st.columns([4, 1])
    with col_info:
        st.caption("Sesi Aktif: Petugas Pengelola Halte Kota Depok")
    with col_logout:
        if st.button("Keluar", use_container_width=True):
            st.session_state.is_admin = False
            st.rerun()

    st.divider()
    df_laporan = muat_data()

    if df_laporan.empty:
        st.info("Belum ada laporan yang masuk.")
    else:
        st.subheader("Tindak Lanjut Laporan")
        col_pilih, col_detail = st.columns([1, 2])

        with col_pilih:
            daftar_id = df_laporan["ID"].tolist()
            id_terpilih = st.selectbox("Pilih Nomor Tiket", daftar_id)

        data_terpilih = df_laporan[df_laporan["ID"] == id_terpilih].iloc[0]

        with col_detail:
            st.write(f"**Lokasi Halte:** {data_terpilih['Nama Halte']} | **Pelapor:** {data_terpilih['Nama Pelapor']}")
            st.write(f"**Kategori:** {data_terpilih['Kategori Kerusakan']} ({data_terpilih['Tingkat Urgensi']})")
            st.write(f"**Keterangan:** {data_terpilih['Deskripsi']}")

        col_status, col_simpan, col_hapus = st.columns([2, 1, 1])
        opsi_status = ["Menunggu Verifikasi", "Sedang Diproses", "Selesai"]
        idx_saat_ini = opsi_status.index(data_terpilih["Status"]) if data_terpilih["Status"] in opsi_status else 0

        with col_status:
            status_baru = st.selectbox("Perbarui Status", opsi_status, index=idx_saat_ini)
        with col_simpan:
            st.write("")
            st.write("")
            if st.button("Simpan", use_container_width=True):
                df_laporan.loc[df_laporan["ID"] == id_terpilih, "Status"] = status_baru
                simpan_data(df_laporan)
                st.success(f"Status {id_terpilih} diperbarui menjadi '{status_baru}'.")
                st.rerun()
        with col_hapus:
            st.write("")
            st.write("")
            if st.button("Hapus", use_container_width=True):
                df_laporan = df_laporan[df_laporan["ID"] != id_terpilih]
                simpan_data(df_laporan)
                st.warning(f"Laporan {id_terpilih} dihapus.")
                st.rerun()

        st.divider()
        st.subheader("Data Laporan Masuk")
        st.dataframe(df_laporan, use_container_width=True, hide_index=True)

        st.divider()
        col_rekap, col_unduh = st.columns([2, 1])
        with col_rekap:
            st.subheader("Rekapitulasi Kategori")
            rekap = df_laporan["Kategori Kerusakan"].value_counts().reset_index()
            rekap.columns = ["Kategori Kerusakan", "Jumlah"]
            st.table(rekap)
        with col_unduh:
            st.subheader("Unduh Arsip")
            csv_data = df_laporan.to_csv(index=False).encode("utf-8")
            st.download_button(
                label="Ekspor CSV",
                data=csv_data,
                file_name=f"rekap_halte_depok_{datetime.now().strftime('%Y%m%d')}.csv",
                mime="text/csv",
                use_container_width=True
            )
