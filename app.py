import streamlit as st
import re

def is_valid(number_str):
    # Hanya proses jika panjangnya 3 atau 4 digit
    if len(number_str) not in [3, 4]:
        return False
        
    digits = [int(d) for d in number_str if d.isdigit()]
    kecil = [0, 1, 2, 3, 4]
    besar = [5, 6, 7, 8, 9]
    
    semua_kecil = all(d in kecil for d in digits)
    semua_besar = all(d in besar for d in digits)
    semua_genap = all(d % 2 == 0 for d in digits)
    semua_ganjil = all(d % 2 != 0 for d in digits)
    
    # Angka valid jika TIDAK memenuhi salah satu kriteria homogen
    return not (semua_kecil or semua_besar or semua_genap or semua_ganjil)

# UI Streamlit
st.set_page_config(page_title="Filter Angka Campuran", page_icon="🔢")
st.title("🔢 Penyaring Angka Bebas Format")

st.write("""
Masukkan angka 3D atau 4D di bawah ini. 
Format input bebas (bisa pakai spasi, koma, atau bintang).
""")

# Input Area
input_data = st.text_area("Masukkan Angka:", placeholder="Contoh: 1234, 5678*1256 0987", height=200)

if st.button("Saring Angka"):
    if input_data:
        # Regex untuk mengambil hanya angka dari format apapun (spasi, koma, bintang, dll)
        # Mencari deretan angka (3 atau 4 digit)
        raw_numbers = re.findall(r'\d+', input_data)
        
        hasil = []
        for num in raw_numbers:
            if is_valid(num):
                hasil.append(num)
        
        if hasil:
            st.success(f"Ditemukan {len(hasil)} angka yang sesuai kriteria.")
            # Gabungkan dengan tanda bintang di antara angka dan di akhir
            output_text = "*".join(hasil) + "*"
            st.text_area("Hasil Saringan (Copy-Paste):", value=output_text, height=200)
        else:
            st.warning("Tidak ada angka yang lolos saringan.")
    else:
        st.error("Silahkan masukkan angka terlebih dahulu.")

st.info("Kriteria Saring: Bukan ganjil semua, bukan genap semua, bukan kecil semua (0-4), dan bukan besar semua (5-9).")
