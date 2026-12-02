import streamlit as st
import pandas as pd

st.title("Dashboard Penjualan Kantin Per Hari")

file = st.sidebar.file_uploader(
    "Unggah CSV Penjualan Kantin",
    type="csv"
)

if file is not None:
    df = pd.read_csv(file)

    # Menghapus kolom index tambahan jika ada
    if "index" in df.columns:
        df = df.drop(columns=["index"])

    # Mengubah kolom tanggal menjadi format datetime
    df["tanggal"] = pd.to_datetime(df["tanggal"])

    # Filter berdasarkan tanggal di sidebar (ditambah opsi Semua Hari)
    daftar_tanggal = ["Semua Hari"] + df["tanggal"].dt.strftime("%Y-%m-%d").unique().tolist()
    tanggal_pilih = st.sidebar.selectbox(
        "Pilih Tanggal",
        daftar_tanggal
    )

    if tanggal_pilih == "Semua Hari":
        data = df
    else:
        data = df[df["tanggal"].dt.strftime("%Y-%m-%d") == tanggal_pilih]

    # Menghitung ringkasan penjualan sesuai filter
    total_penjualan = data["total_penjualan_rp"].sum()
    total_transaksi = data["jumlah_transaksi"].sum()
    rata_penjualan = data["total_penjualan_rp"].mean()

    # Menampilkan informasi penjualan
    kol1, kol2, kol3 = st.columns(3)

    kol1.metric(
        "Total Penjualan",
        f"Rp{total_penjualan:,.0f}"
    )

    kol2.metric(
        "Total Transaksi",
        f"{total_transaksi:,}"
    )

    kol3.metric(
        "Rata-rata Penjualan per Hari",
        f"Rp{rata_penjualan:,.0f}"
    )

    # Menampilkan data dalam tab Tabel dan Grafik
    tab1, tab2 = st.tabs(["Tabel", "Grafik"])

    with tab1:
        st.subheader("Data Penjualan")
        # Format tampilan tanggal agar bersih di tabel
        tampil_data = data.copy()
        tampil_data["tanggal"] = tampil_data["tanggal"].dt.strftime("%Y-%m-%d")
        st.dataframe(tampil_data, use_container_width=True)

    with tab2:
        st.subheader("Grafik Penjualan Kantin")
        st.bar_chart(
            df,
            x="tanggal",
            y="total_penjualan_rp"
        )

else:
    st.info("Silakan unggah file CSV penjualan kantin (penjualan_kantin_harian.csv).")