import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# data jumlah mahasiswa per jurusan selama 5 tahun
tahun = ['2019','2020','2021','2022','2023']
data = {
    'Ilmu Komputer': [100,110,120,130,140],
    'Teknik Informatika': [120,125,135,145,160],
    'Sistem Informasi': [90,95,100,105,110],
    'Data Science': [70,75,80,85,90]
}

# membuat dataframe untuk visualisasi
df = pd.Dataframe(data)

# streamlit app
st.title('Visualisasi Tren jumlah Mahasiswa Memilih Jurusan Komputer (5 Tahun Terakhir)')

# menambahkan filter tahu
                                        