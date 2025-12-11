import streamlit as st
import base64
from PIL import Image

st.header("PRAKTIKUM 1 VISUALISASI DATA")
st.subheader("Bagian 3: Data and Media Elements")
st.markdown("""
1. Febrianscah - 0110122242
2. Jasrino Maulana Putra - 0110122297
3. Syaffa Mufidah - 0110122188
""")


st.header("Images")

st.write("Displaying an Images")
# Displaying Image by specifying path
st.image("Gambar/landak.jpg") 
# Image Courtesy by unplash
st.write("Image Courtesy: unsplash") 

# Image Courtesy
st.write("Displaying Multiple Images")
# Listing out animal images
animal_images = [
    'Gambar/landak.jpg',
    'Gambar/singa.jpg',
    'Gambar/landak.jpg',
    'Gambar/singa.jpg',
]
# Displaying Multiple images with width 150
st.image(animal_images, width=150)
# Image Courtesy
st.write("Image Courtesy: unsplash")


st.header("Background Image")

# Function to set Image as Background
# Function to set Image as Background
def add_local_background_image(image_path):
    with open(image_path, "rb") as img_file:
        encoded_string = base64.b64encode(img_file.read()).decode()

    st.write("Image Courtesy: Local File")

    st.markdown(
        f"""
        <style>
        .stApp {{
            background-image: url("data:image/jpg;base64,{encoded_string}");
            background-size: cover;
            background-repeat: no-repeat;
            background-attachment: fixed;
        }}
        </style>
        """,
        unsafe_allow_html=True
    )

st.write("Displaying Background Image")

# Call the function dengan lokasi gambar singa
add_local_background_image("Gambar/background.jpg")


st.header("Resizing an Image")

original_image = Image.open("Gambar/singa.jpg")
# Displaying Original Image
st.title("Original Image")
st.image(original_image)
# Resizing Image to 600*400
resized_image = original_image.resize((600, 400))
# Displaying Resized Image
st.title("Resized Image")
st.image(resized_image)