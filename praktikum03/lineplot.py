import streamlit as st
import matplotlib.pyplot as plt

# buat data sample
months = ["jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Ags", "Sep", "Oct", "Nov", "Dec"]
product_A_sales = [10,20,15,25,30,45,40,50,60,55,65,70]
product_B_sales = [5,10,8,15,18,20,22,30,25,35,40,45]

# streamlit layout
st.title("Visualisasi Penjualan Produk")
st.sidebar.header("Pengaturan Grafik")
option = st.sidebar.selectbox("Pilih Tipe Visualisasi", ("Single Line Plot",
                                                                           "Multiple & Customizations",
                                                                           "Jenis Garis untuk Menunjukan Tren",
                                                                           "Subplot"))

st.subheader("Praktikum 03 - Matplotlib Line Chart")
st.write("Kelompok: 17")
st.markdown("""
1. Febrianscah - 0110122242
2. Jasrino Maulana Putra - 0110122297
3. Syaffa Mufidah - 0110122188
""")

# single line plot
def line_plot():
    fig, ax = plt.subplots()
    ax.plot(months, product_A_sales, label='Product A')
    ax.set_title('Penjualan Poduk A Per Bulan')
    ax.set_xlabel('Bulan')
    ax.set_ylabel('Penjualan')
    ax.legend()
    st.pyplot(fig)

# multiple line plot & customization
def customize_line_plot():
    fig, ax = plt.subplots()
    ax.plot(months, product_A_sales, label='Product A', linestyle='--', marker='o', color='blue')
    ax.plot(months, product_B_sales, label='Product B', linestyle='--', marker='x', color='red')
    ax.set_title('Penjualan Poduk Per Bulan')
    ax.set_xlabel('Bulan')
    ax.set_ylabel('Jumlah Penjualan')
    ax.legend()
    ax.grid(True)
    st.pyplot(fig)

# Data sample tambahan
product_C_sales = [18,22,25,28,32,38,42,45,48,52,56,60]
product_D_sales = [7,9,11,13,16,18,20,23,25,28,30,33]
def tren_line_plot():
    fig, axs = plt.subplots()
    axs.plot(months, product_C_sales, label='Product C', linestyle=':', color='green')
    axs.plot(months, product_D_sales, label='Product D', linestyle='-.', color='purple')
    axs.set_title('Penjualan Poduk Per Bulan')
    axs.set_xlabel('Bulan')
    axs.set_ylabel('Jumlah Penjualan')
    axs.legend()
    axs.grid(True)
    st.pyplot(fig)

# subplot
def subplots():
    fig, axs = plt.subplots(2, 1, figsize=(10,8))

    # plot pertama untuk Product C
    axs[0].plot(months, product_C_sales, label='Product C', color='green', marker='d')
    axs[0].set_title('Penjualan Product C per Bulan')
    axs[0].set_xlabel('Bulan')
    axs[0].set_ylabel('Jumlah Penjualan')
    axs[0].legend()
    axs[0].grid(True)

# plot pertama untuk Product D
    axs[1].plot(months, product_D_sales, label='Product C', color='purple', marker='s')
    axs[1].set_title('Penjualan Product C per Bulan')
    axs[1].set_xlabel('Bulan')
    axs[1].set_ylabel('Jumlah Penjualan')
    axs[1].legend()
    axs[1].grid(True)

    plt.tight_layout()
    st.pyplot(fig)
#Logika untuk menampilkan visualisasi sesuai menu
if option == 'Single Line Plot':
    line_plot()
elif option == 'Multiple & Customizations':
    customize_line_plot()
elif option == "Jenis Garis untuk Menunjukan Tren":
    tren_line_plot()
elif option == "Subplot":
    subplots()



