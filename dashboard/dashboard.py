import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv('dashboard/main_data.csv')

st.title("Dashboard Analisis Kualitas Udara 🌫️")

st.write("Analisis tren PM2.5 dan faktor cuaca yang memengaruhinya.")

year_filter = st.selectbox("Pilih Tahun", sorted(df['year'].unique()))
filtered_df = df[df['year'] == year_filter]

st.subheader("Ringkasan Data")

col1, col2 = st.columns(2)
col1.metric("Rata-rata PM2.5", round(filtered_df['PM2.5'].mean(), 2))
col2.metric("PM2.5 Maksimum", round(filtered_df['PM2.5'].max(), 2))

st.subheader("Tren Rata-rata PM2.5 (2013–2017)")

pm25_trend = df.groupby('year')['PM2.5'].mean()

fig1, ax1 = plt.subplots()
pm25_trend.plot(marker='o', ax=ax1)

ax1.set_title("Rata-rata PM2.5 per Tahun")
ax1.set_xlabel("Tahun")
ax1.set_ylabel("PM2.5")

st.pyplot(fig1)

st.write("""
Insight:
- PM2.5 mengalami fluktuasi dari tahun ke tahun
- Terdapat perubahan yang menunjukkan dinamika kualitas udara
""")

st.subheader("Korelasi Faktor Cuaca dengan PM2.5")

corr = df[['PM2.5','TEMP','RAIN','WSPM']].corr()

fig2, ax2 = plt.subplots()
sns.heatmap(corr, annot=True, cmap='coolwarm', ax=ax2)

ax2.set_title("Korelasi Faktor Cuaca dengan PM2.5")

st.pyplot(fig2)

st.write("""
Insight:
- Kecepatan angin (WSPM) memiliki korelasi negatif dengan PM2.5
- Artinya angin membantu mengurangi polusi
- Suhu dan curah hujan memiliki pengaruh yang lebih kecil
""")
