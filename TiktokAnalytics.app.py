import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="TikTok Analytics",
    page_icon="📊",
    layout="wide"
)

st.title("📊 TikTok Analytics")
st.caption("Personal Social Media Performance Dashboard")

st.sidebar.title("⚙️ Pengaturan Akun")
st.sidebar.header("📂 Upload Data Excel")

file_excel = st.sidebar.file_uploader(
    "Pilih file Excel",
    type=["xlsx"]
)

if file_excel is not None:
    df_excel = pd.read_excel(file_excel)
    st.success("Data Excel berhasil dibaca!")
    st.dataframe(df_excel, use_container_width=True)


followers = st.sidebar.number_input(
    "Total Followers",
    min_value=0,
    value=0
)

jumlah_video = st.sidebar.number_input(
    "Jumlah Video",
    min_value=1,
    max_value=50,
    value=3
)

data = []

for i in range(int(jumlah_video)):
    st.subheader(f"🎬 Video {i+1}")

    nama = st.text_input(
        "Nama Video",
        key=f"nama{i}"
    )

    views = st.number_input(
        "Views",
        min_value=0,
        key=f"views{i}"
    )

    likes = st.number_input(
        "Likes",
        min_value=0,
        key=f"likes{i}"
    )

    komentar = st.number_input(
        "Komentar",
        min_value=0,
        key=f"komentar{i}"
    )

    share = st.number_input(
        "Share",
        min_value=0,
        key=f"share{i}"
    )

    data.append({
        "Video": nama or f"Video {i+1}",
        "Views": views,
        "Likes": likes,
        "Komentar": komentar,
        "Share": share
    })

df = pd.DataFrame(data)

total_views = df["Views"].sum()
total_likes = df["Likes"].sum()
total_komentar = df["Komentar"].sum()
total_share = df["Share"].sum()

interaksi = total_likes + total_komentar + total_share

engagement = (
    interaksi / total_views * 100
    if total_views > 0 else 0
)

st.divider()
st.header("📈 Ringkasan Performa")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Followers", f"{followers:,}")
col2.metric("Total Views", f"{total_views:,}")
col3.metric("Total Likes", f"{total_likes:,}")
col4.metric("Engagement Rate", f"{engagement:.2f}%")

st.divider()
st.header("📊 Grafik Performa Video")

fig = px.bar(
    df,
    x="Video",
    y="Views",
    title="Views Setiap Video",
    template="plotly_dark"
)

st.plotly_chart(fig, use_container_width=True)

st.header("🏆 Video Terbaik")

if not df.empty:
    terbaik = df.loc[df["Views"].idxmax()]
    st.success(
        f"{terbaik['Video']} — {terbaik['Views']:,} Views"
    )

st.header("📋 Data Lengkap")
st.dataframe(df, use_container_width=True)
