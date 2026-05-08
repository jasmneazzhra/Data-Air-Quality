# Proyek Analisis Data: Air Quality

## Deskripsi
Proyek ini bertujuan untuk menganalisis kualitas udara berdasarkan data PM2.5 serta faktor-faktor yang memengaruhinya seperti suhu, curah hujan, dan kecepatan angin. 

## Pertanyaan Bisnis
1. Bagaimana tren perubahan tingkat polusi udara (PM2.5) selama periode 2013-2017?
2. Faktor cuaca apa yang paling memengaruhi tingkat polusi udara?

## Insight
1. Polusi udara (PM2.5) mengalami fluktuasi dari tahun ke tahun
2. Faktor cuaca seperti suhu dan angin memiliki pengaruh terhadap tingkat polusi
3. Beberapa stasiun memiliki tingkat polusi lebih tinggi dibandingkan lainnya
4. Polusi cenderung meningkat pada periode tertentu (indikasi pola musiman)

## Struktkur Folder
├── dashboard/
│ ├── main_data.csv
│ └── dashboard.py
├── data/
├── notebook.ipynb
├── README.md
├── requirements.txt
└── url.txt

## Cara Menjalankan Dashboard
1. Install dependencies:
    pip install -r requirements.txt
2. Masuk ke folder dashboard:
    cd dashboard
3. Jalankan streamlit:
    python -m streamlit run dashboard.py
4. Buka di browser

## Akses Dashboard (Online)

Dashboard dapat diakses secara online melalui link berikut:

https://air-qualityjasmine-b6tfb6rjcbjyxdzxarbujd.streamlit.app/

Pengguna tidak perlu melakukan instalasi apapun, cukup membuka link tersebut melalui browser.

## Setup Virtual Environment

1. Buat virtual environment:
python -m venv venv

2. Aktifkan:
venv\Scripts\activate

3. Install dependencies:
pip install -r requirements.txt