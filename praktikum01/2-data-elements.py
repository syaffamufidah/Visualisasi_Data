import streamlit as st
import pandas as pd     # untuk mengolah data dalam bentuk tabel (dataframe)
import numpy as np      # untuk membuat data numerik acak
import altair as alt    # untuk membuat chart interaktif


st.header("PRAKTIKUM 1 VISUALISASI DATA")
st.subheader("Bagian 2: Data Elements")
st.markdown("""
1. Febrianscah - 0110122242
2. Jasrino Maulana Putra - 0110122297
3. Syaffa Mufidah - 0110122188
""")

# DataFrame : Struktur data berbentuk rabel (baris dan kolom) yang disediakan oleh library pandas
st.header("DataFrame")

df = pd.DataFrame(
    np.random.randn(30,10),
    columns=('col_no %d' % i for i in range (10))
)

# menampilkan data frame
st.dataframe(df)

#highlight nilai minimum
st.subheader("Highlight Minimum Value di DataFrame")

# highlight nilai terkecil disetiap kolom dataframe
# axis=0 bekerja per kolom
st.dataframe(df.style.highlight_min(axis=0))

# Tabel statis
st.subheader("Tabel Statis")

df = pd.DataFrame(
    np.random.randn(30,10),
    columns=('col_no %d' % i for i in range (10))
)

# menampilkan tabel statis
st.table(df)

# Matrics: komponen tampilan 
st.subheader("Metrics")
# Menampilkan matric tunggal (nilai utama + perubahan nilai)

# Matrics Tungggal
st.metric(label="Temperature", value="31 C", delta="1.2 C") # Kenaikan 1.2 C



# definisikan variable metric
col1, col2, col3 = st.columns(3)

#menampilkan indikator data
col1.metric("Curah Hujan", "100 cm", "10 cm")
col2.metric (label="Populasi", value="123 Miliar", delta="1 Miliar", delta_color="inverse")
col3.metric (label="Pelanggan", value=100, delta=10, delta_color="off")

#Menampilkan
st.metric(label="Speed", value=None, delta=0)

st.metric ("Trees", "91456", "-1132649")
