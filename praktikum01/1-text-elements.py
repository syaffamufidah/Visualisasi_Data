# import library yang dibutuhkan
import streamlit as st

# Bagian 1: Text Element
# header - untuk membuat tulisan header
st.header("Ini header") # untuk membuat header
st.subheader("Ini subheader") #untuk membuat subjudul yang lebih kecil
st.text("Ini teks biasa tanpa format") # untuk membuat teks polos tanpa format
st.markdown("""
- ini baris
- ini baris
1. ini baris
1. ini baris
* ini baris
* ini baris 
""")

st.markdown("**Ini teks bold** dan *Ini teks italic*") # untuk membuat teks tebal atau miring
st.caption("Ini caption") # teks kecil dibawah element (untuk penjelasan)

# coba mandiri
# tuliskan
# 1. judul praktikum pakai judul
# 2. bagian praktikum pakai subheader
# 3. nama lengkap anggota - nim pakai markdown multi baris

st.header("PRAKTIKUM 1 VISUALISASI DATA")
st.subheader("Bagian 1: Text Elements")
st.markdown("""
1. Febrianscah - 0110122242
2. Jasrino Maulana Putra - 0110122297
3. Syaffa Mufidah - 0110122188
""")

# Bagian 2: Menampilkan rumus (LaTex)
st.header("Displaying LaTex")
st.latex(r''' \cos^2\theta = 1-2\sin^2\theta ''') #rumus trigonometri
st.latex(r''' (a+b)^2 = a^2 +b^2 + 3ab ''') #rumus kuadrat binominal

# Bagian 3: Menampilkan Kode Program
st.header("Display Code")
st.subheader("Python Code")

# Simpan ke variable
code = '''
def hello ():
    print("Hello, Streamlit!)
'''

#st.code() untuk menampilkan kode dengan format rapi dan syntax highlighting
st.code(code, language='python')

st.subheader("Java Code")
st.code("""
        public class GFG {
            public static void main(String arg[]) {
                System.out.printIn("Hello World1);
            }
        }
""", language='Java')
# Fungsi st.code () bisa digunakan untuk bahasa pemograman lain seperti java, javasript, C++, HTML, dll

st.subheader("Java Code")
st.code("""
<script>
try {
    addalert("Welcome guest!); // kesalahan ketik (addalert)
    sengaja dibuat untuk menimbulkan error
}
catch(err) {
    document.getElementById("demo").InnetHTML = err.message; //
    menampilkan pesan error di elemen HTML dengan id 'demo'
}
</script>
        """, language='javasript')
# kode ini menunjukan contoh bagaimana menangani error (exception) di Javasript
# Hasilnya tidak dijalankan di streamlit, tapi ditampilkan sebagai contoh kode