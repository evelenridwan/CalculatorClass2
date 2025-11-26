import streamlit as st

st.title("Kalkulator Sederhana")

# Input angka
num1 = st.number_input("Masukkan angka pertama:", value=0.0)
num2 = st.number_input("Masukkan angka kedua:", value=0.0)

# Pilih operasi
operation = st.selectbox(
    "Pilih operasi:",
    ("Tambah (+)", "Kurang (-)", "Kali (×)", "Bagi (÷)")
)

# Hitung hasil
if operation == "Tambah (+)":
    result = num1 + num2
elif operation == "Kurang (-)":
    result = num1 - num2
elif operation == "Kali (×)":
    result = num1 * num2
elif operation == "Bagi (÷)":
    if num2 != 0:
        result = num1 / num2
    else:
        result = "Error: Tidak bisa membagi dengan nol!"

# Tampilkan hasil
st.write("### Hasil:")
st.success(result)
