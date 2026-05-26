import streamlit as st
import pickle
import pandas as pd

# --- KONFIGURASI HALAMAN ---
st.set_page_config(page_title="Website Interaktifku", page_icon="🚀")

# --- MEMUAT MODEL AI (Sama seperti kemarin) ---
@st.cache_resource
def load_model():
    # Pastikan file model_rumah.pkl ada di folder yang sama ya
    with open('model_rumah.pkl', 'rb') as file:
        return pickle.load(file)

model_ai = load_model()


# --- 1. MEMBUAT NAVIGASI SIDEBAR (MENU DI SAMPING) ---
# st.sidebar membuat komponen muncul di sebelah kiri website
st.sidebar.title("🧭 Navigasi")
menu_pilihan = st.sidebar.radio(
    "Pilih Halaman:",
    ["🏠 Beranda", "🤖 AI Prediksi Harga Rumah"]
)


# --- 2. LOGIKA PERPINDAHAN HALAMAN ---
# Jika user memilih menu Beranda
if menu_pilihan == "🏠 Beranda":
    st.title("Selamat Datang di Website Pertamaku! 🚀")
    st.subheader("Belajar Web Python itu Seru dan Mudah")
    st.write("Ini adalah halaman utama website-ku. Silakan pilih menu di samping kiri untuk mencoba fitur AI!")
    
    # Input nama yang kita buat tadi
    nama_user = st.text_input("Siapa nama kamu?", placeholder="Ketik namamu di sini...")
    if nama_user:
        st.write(f"Halo **{nama_user}**, selamat datang!")

# Jika user memilih menu AI Prediksi Harga Rumah
elif menu_pilihan == "🤖 AI Prediksi Harga Rumah":
    st.title("🤖 Aplikasi AI Prediksi Harga Rumah")
    st.write("Halaman ini terhubung langsung dengan model Machine Learning yang sudah kamu latih kemarin.")
    
    st.subheader("Masukkan Spesifikasi Rumah:")
    
    # Form input angka untuk AI
    lot_area = st.number_input("Luas Tanah (LotArea)", min_value=100, max_value=100000, value=8000, step=100)
    year_built = st.number_input("Tahun Rumah Dibangun (YearBuilt)", min_value=1800, max_value=2026, value=2015, step=1)
    bedroom = st.number_input("Jumlah Kamar Tidur (BedroomAbvGr)", min_value=1, max_value=10, value=3, step=1)
    
    # Tombol "if" untuk memicu prediksi AI
    if st.button("Hitung Estimasi Harga"):
        # Membungkus data inputan menjadi DataFrame
        data_input = pd.DataFrame([{
            'LotArea': lot_area,
            'YearBuilt': year_built,
            'BedroomAbvGr': bedroom
        }])
        
        # AI menghitung prediksi
        prediksi_harga = model_ai.predict(data_input)
        
        # Menampilkan hasil prediksi ke layar web
        st.success(f"### 💵 Estimasi Harga Rumah: ${prediksi_harga[0]:,.2f}")