import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv('dashboard/main_data.csv')

st.title("Dashboard Analisis Kualitas Udara Jakarta (2013–2017)")

st.write("Statistik PM2.5 Pertahun")
year_filter = st.selectbox("Pilih Tahun", sorted(df['year'].unique()))
filtered_df = df[df['year'] == year_filter]

st.subheader("Tren Rata-rata PM2.5 (2013–2017)")

pm25_trend = df.groupby('year')['PM2.5'].mean()

fig1, ax1 = plt.subplots()

ax1.fill_between(
    pm25_trend.index,
    pm25_trend.values,
    alpha=0.5
)

ax1.plot(
    pm25_trend.index,
    pm25_trend.values,
    marker='o'
)

ax1.set_title("Tren PM2.5 Tahunan")
ax1.set_xlabel("Tahun")
ax1.set_ylabel("PM2.5")

st.pyplot(fig1)

ax1.set_title("Rata-rata PM2.5 per Tahun")
ax1.set_xlabel("Tahun")
ax1.set_ylabel("PM2.5")

st.pyplot(fig1)

st.write("""
Insight:
- Konsentrasi PM2.5 mengalami perubahan selama periode pengamatan.
- Beberapa faktor cuaca memiliki hubungan terhadap tingkat polusi udara.
- Terdapat stasiun dengan tingkat polusi lebih tinggi dibanding lainnya.    
""")

st.subheader("Korelasi Faktor Cuaca dengan PM2.5")

corr = df[['PM2.5','TEMP','RAIN','WSPM']].corr()

fig2, ax2 = plt.subplots()
sns.heatmap(corr, annot=True, cmap='coolwarm', ax=ax2)

ax2.set_title("Korelasi Faktor Cuaca dengan PM2.5")

st.pyplot(fig2)

st.subheader("Polusi per Stasiun")

station = filtered_df.groupby('station')['PM2.5'].mean()

fig3, ax3 = plt.subplots()
fig3, ax3 = plt.subplots()

station.sort_values().plot(
    kind='barh',
    ax=ax3
)

ax3.set_title("PM2.5 Berdasarkan Stasiun")
ax3.set_xlabel("Rata-rata PM2.5")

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

st.subheader("Ringkasan Data PM2.5")

col1, col2 = st.columns(2)
col1.metric("Rata-rata PM2.5", round(filtered_df['PM2.5'].mean(), 2))
col2.metric("PM2.5 Maksimum", round(filtered_df['PM2.5'].max(), 2))
