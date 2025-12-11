import streamlit as st
import matplotlib.pyplot as plt
import pandas as pd

# dataset utama
suhu = [20,22,24,26,28,30,32,34,36]
penjualan = [50,60,70,90,100,110,130,150,180]

# dataset tambahan
penjualan_weekdays = [50,60,70,80,90,100,110,120,130]
penjualan_weekend = [60,70,80,100,110,120,140,160,200]

# data untuk analisis
data = {
    'suhu' : [20,22,24,26,28,30,32,34,36],
    'penjualan' : [50,60,70,90,100,110,130,150,180],
    'penjualan_weekdays' : [50,60,70,80,90,100,110,120,130],
    'penjualan_weekend' : [60,70,80,100,110,120,140,160,200]
}

# konversi data ke Dataframe
df = pd.DataFrame(data)

#Judul aplikasi
st.title('Visualisasi Hubungan Penjualan Es Krim dengan Suhu')
st.sidebar.header('Pengaturan Visualisasi')

# Menu di sidebar
option = st.sidebar.selectbox(
    'Pilih contoh scatter plot',
    (
        'Basic Scatter Plot',
        'Kustomisasi Scatter Plot',
        'Multiple Scatter Plot',
        'Analisis Scatter Plot'
    )
)

# 1. Basic
def basic_scatter():
    st.subheader('1. Basic Scatter Plot')
    fig, ax=plt.subplots()
    ax.scatter(suhu,penjualan)
    ax.set_title('Hubungan Penjualan Es Kri dan Suhu')
    ax.set_xlabel('Suhu')
    ax.set_ylabel('Penjualan Es Krim')
    st.pyplot(fig)

# 2. Kustomisasi
def custom_scatter():
    st.subheader('2. Kustomisasi Scatter Plot')
    fig, ax=plt.subplots()
    ax.scatter(suhu,penjualan, color='orange', s=100, edgecolor='black', alpha=0.7)
    ax.set_title('Hubungan Penjualan Es Kri dan Suhu')
    ax.set_xlabel('Suhu')
    ax.set_ylabel('Penjualan Es Krim')
    ax.grid(True)
    st.pyplot(fig)

# 3. Multiple 
def multi_scatter():
    st.subheader('3. Multiple Scatter Plot')
    fig, ax=plt.subplots()
    ax.scatter(suhu, penjualan_weekdays, color='green', label='Hari Kerja', s=80)
    ax.scatter(suhu, penjualan_weekend, color='purple', label='Akhir Pekan', s=80)
    ax.set_title('Hubungan Penjualan Es Krim dan Suhu')
    ax.set_xlabel('Suhu')
    ax.set_ylabel('Penjualan Es Krim')
    ax.grid(True)
    st.pyplot(fig)

#4. Analisis dengan Scatter Plot
def scatter_3_variabel():
    st.subheader('3. Multiple Scatter Plot')
    jenis_eskrim = st.selectbox('Pilih Jenis Es Krim:', ['Cokelat', 'Vanila', 'Stroberi'])

# Logika 
    if jenis_eskrim == 'Cokelat':
        penjualan = df['Penjualan_Cokelat']
    elif jenis_eskrim == 'Vanila':
        penjualan = df['Penjualan_Vanila']
    else:
         penjualan = df['Penjualan_Stroberi']

    st.subheader('Data Penjualan dan Suhu')
    st.dataframe(df)

# Membuat Scatter
    fig, ax=plt.subplots()
    scatter = ax.scatter(df['Suhu'], penjualan, c=df['Kelembapan'], s=100, cmap='coolwarm', alpha=0.7)


    ax.set_title(f'Hasil Penjualan{jenis_eskrim} vs Suhu dan Kelembapan')
    ax.set_xlabel('Suhu')
    ax.set_ylabel(f'Penjualan Es Krim {jenis_eskrim}')
    fig.colorbar(scatter, label='Kelembapan(%)')
    st.pyplot(fig)
    st.subheader('Analisis Hubungan')
    st.write(f'Grafik menunjukan hubungan antara suhu, kelembapan dan penjualan es krim jenis **{jenis_eskrim}**.')