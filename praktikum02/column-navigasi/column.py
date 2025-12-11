import streamlit as st

st.title("Column")

st.write("Kelompok: 17")
st.markdown("""
1. Febrianscah - 0110122242
2. Jasrino Maulana Putra - 0110122297
3. Syaffa Mufidah - 0110122188
""")

col1, col2 = st.columns(2)

col1.write("Ini adalah kolom pertama")
col1.image("../../praktikum01/gambar/singa.jpg")
col2.write("Ini adalah kolom kedua")