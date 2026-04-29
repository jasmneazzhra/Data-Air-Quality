import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

df = pd.read_csv('dashboard/main_data.csv')

st.title("Dashboard Analisis Kualitas Udara 🌫️")

st.write("Dashboard ini menampilkan analisis kualitas udara berdasarkan data PM2.5.")

year_filter = st.selectbox("Pilih Tahun", sorted(df['year'].unique()))

filtered_df = df[df['year'] == year_filter]

st.subheader("Ringkasan Data")

col1, col2 = st.columns(2)

col1.metric("Rata-rata PM2.5", round(filtered_df['PM2.5'].mean(),2))
col2.metric("PM2.5 Maksimum", round(filtered_df['PM2.5'].max(),2))

st.subheader("Tren PM2.5 per Tahun")

pm25_trend = df.groupby('year')['PM2.5'].mean()

fig, ax = plt.subplots()
pm25_trend.plot(ax=ax)
ax.set_title("Tren PM2.5")
st.pyplot(fig)

st.subheader("Rata-rata PM2.5 per Bulan")

monthly = filtered_df.groupby('month')['PM2.5'].mean()

fig2, ax2 = plt.subplots()
monthly.plot(marker='o', ax=ax2)
st.pyplot(fig2)

st.subheader("Polusi per Stasiun")

station = filtered_df.groupby('station')['PM2.5'].mean()

fig3, ax3 = plt.subplots()
station.plot(kind='bar', ax=ax3)
st.pyplot(fig3)

st.subheader("Kategori Polusi")

def kategori(x):
    if x <= 50:
        return "Low"
    elif x <= 100:
        return "Medium"
    else:
        return "High"

df['Kategori'] = df['PM2.5'].apply(kategori)

kategori_count = df['Kategori'].value_counts()

fig4, ax4 = plt.subplots()
kategori_count.plot(kind='pie', autopct='%1.1f%%', ax=ax4)
ax4.set_ylabel("")
st.pyplot(fig4)
