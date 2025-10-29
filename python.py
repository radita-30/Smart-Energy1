"""
SMART ENERGY PROJECT - STREAMLIT VERSION
Aplikasi Web Penghitung Energi Listrik Modern
Dibuat dengan Python + Streamlit
"""

import streamlit as st
from datetime import datetime

# ========== KONFIGURASI PAGE ==========
st.set_page_config(
    page_title="Smart Energy Project",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ========== CUSTOM CSS ==========
st.markdown("""
<style>
    /* Import Font */
    @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@400;600;700&display=swap');
    
    /* Global Style */
    * {
        font-family: 'Poppins', sans-serif;
    }
    
    /* Hide Streamlit Elements */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    
    /* Header Styling */
    .main-header {
        background: linear-gradient(135deg, #E3F2FD 0%, #BBDEFB 100%);
        padding: 30px;
        border-radius: 0px;
        text-align: center;
        margin-bottom: 30px;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
    }
    
    .main-title {
        font-size: 42px;
        font-weight: 700;
        color: #1976D2;
        margin: 0;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.1);
    }
    
    .subtitle {
        font-size: 16px;
        color: #424242;
        margin-top: 10px;
    }
    
    /* Section Headers */
    .section-header {
        font-size: 24px;
        font-weight: 700;
        color: #1976D2;
        margin-bottom: 20px;
        padding: 15px;
        background: linear-gradient(135deg, #E3F2FD 0%, #BBDEFB 100%);
        border-radius: 10px;
        text-align: center;
    }
    
    /* Info Boxes */
    .info-box {
        padding: 20px;
        border-radius: 12px;
        text-align: center;
        box-shadow: 0 4px 8px rgba(0,0,0,0.1);
        margin: 10px 0;
        min-height: 150px;
    }
    
    .info-box-blue {
        background: linear-gradient(135deg, #E3F2FD 0%, #BBDEFB 100%);
    }
    
    .info-box-orange {
        background: linear-gradient(135deg, #FFF3E0 0%, #FFE0B2 100%);
    }
    
    .info-box-green {
        background: linear-gradient(135deg, #E8F5E9 0%, #C8E6C9 100%);
    }
    
    .info-box-title {
        font-size: 18px;
        font-weight: 700;
        margin-bottom: 15px;
    }
    
    .info-box-value {
        font-size: 28px;
        font-weight: 700;
        margin: 10px 0;
    }
    
    .info-box-detail {
        font-size: 12px;
        color: #757575;
        margin-top: 5px;
    }
    
    /* Saran Box */
    .saran-box {
        background: linear-gradient(135deg, #FFF9C4 0%, #FFF59D 100%);
        padding: 25px;
        border-radius: 12px;
        margin: 20px 0;
        box-shadow: 0 4px 8px rgba(0,0,0,0.1);
    }
    
    .saran-title {
        font-size: 20px;
        font-weight: 700;
        color: #F57F17;
        text-align: center;
        margin-bottom: 15px;
    }
    
    .saran-text {
        font-size: 14px;
        color: #424242;
        text-align: center;
        line-height: 1.6;
    }
    
    /* Button Styling */
    .stButton>button {
        width: 100%;
        height: 50px;
        font-size: 16px;
        font-weight: 700;
        border-radius: 10px;
        border: none;
        transition: all 0.3s;
    }
    
    /* Input Labels */
    .stSelectbox label, .stNumberInput label {
        font-weight: 600;
        color: #1976D2;
        font-size: 14px;
    }
    
    /* Footer */
    .footer-text {
        text-align: center;
        color: #757575;
        font-size: 12px;
        margin-top: 20px;
        padding: 10px;
    }
</style>
""", unsafe_allow_html=True)


# ========== CLASS KALKULATOR ENERGI ==========
class EnergyCalculator:
    """Class untuk menghitung energi dan biaya listrik"""
    
    @staticmethod
    def hitung_energi(daya_watt, jumlah_alat, jam_per_hari, periode):
        """Menghitung energi listrik (kWh)"""
        daya_kw = daya_watt / 1000
        energi_per_hari = daya_kw * jumlah_alat * jam_per_hari
        
        if periode == "Harian":
            return energi_per_hari
        elif periode == "Bulanan":
            return energi_per_hari * 30
        elif periode == "Tahunan":
            return energi_per_hari * 365
        return 0
    
    @staticmethod
    def hitung_biaya(energi_kwh, harga_per_kwh):
        """Menghitung total biaya listrik"""
        return energi_kwh * harga_per_kwh
    
    @staticmethod
    def saran_penghematan(kategori, nama_alat):
        """Memberikan saran penghematan energi"""
        saran_dict = {
            "Dapur": {
                "Kulkas": "Jangan terlalu sering membuka kulkas dan pastikan pintu tertutup rapat.",
                "Rice Cooker": "Gunakan mode 'warm' hanya saat diperlukan, cabut setelah nasi matang.",
                "Kompor Listrik": "Gunakan panci yang sesuai ukuran dengan kompor untuk efisiensi maksimal.",
                "Microwave": "Panaskan makanan sekaligus untuk menghemat energi.",
                "Mesin Cuci": "Cuci dengan beban penuh dan gunakan air dingin jika memungkinkan."
            },
            "Hiburan": {
                "Televisi": "Matikan TV saat tidak ditonton, jangan biarkan dalam mode standby.",
                "Konsol Game": "Matikan konsol setelah bermain, jangan biarkan dalam mode standby.",
                "Laptop": "Gunakan mode hemat baterai dan matikan saat tidak digunakan.",
                "Komputer": "Matikan monitor saat tidak digunakan lebih dari 15 menit."
            },
            "Pendingin": {
                "AC": "Set suhu 24-25°C, bersihkan filter secara rutin, dan matikan saat ruangan kosong.",
                "Kipas Angin": "Gunakan kipas angin sebagai alternatif AC untuk menghemat energi.",
                "Heater": "Gunakan timer dan set suhu yang tidak terlalu tinggi."
            },
            "Kantor": {
                "Printer": "Gunakan mode eco/draft untuk pencetakan biasa dan matikan saat tidak digunakan.",
                "Modem": "Matikan modem saat tidur atau tidak digunakan dalam waktu lama.",
                "Charger": "Cabut charger setelah baterai penuh."
            },
            "Kamar Mandi": {
                "Water Heater": "Gunakan timer dan set suhu yang tepat, jangan terlalu panas.",
                "Hair Dryer": "Gunakan seperlunya dan keringkan rambut dengan handuk terlebih dahulu."
            }
        }
        
        if kategori in saran_dict:
            for key, value in saran_dict[kategori].items():
                if key.lower() in nama_alat.lower():
                    return f"💡 {value}"
        
        return "💡 Matikan alat elektronik saat tidak digunakan dan cabut dari stop kontak untuk menghemat energi."


# ========== INISIALISASI SESSION STATE ==========
if 'hasil_dihitung' not in st.session_state:
    st.session_state.hasil_dihitung = False
if 'energi' not in st.session_state:
    st.session_state.energi = 0
if 'biaya' not in st.session_state:
    st.session_state.biaya = 0
if 'saran' not in st.session_state:
    st.session_state.saran = ""
if 'detail' not in st.session_state:
    st.session_state.detail = {"kategori": "-", "alat": "-", "periode": "-"}
if 'waktu_hitung' not in st.session_state:
    st.session_state.waktu_hitung = ""


# ========== DATA KATEGORI ==========
kategori_alat = {
    "Dapur": ["Kompor Listrik", "Oven Listrik", "Microwave", "Blender", 
              "Mixer", "Juicer", "Toaster", "Coffee Maker", 
              "Kulkas", "Rice Cooker", "Mesin Cuci"],
    "Hiburan": ["Televisi", "Speaker", "Radio", "DVD Player", 
                "Konsol Game", "Laptop", "Komputer"],
    "Pendingin": ["Kipas Angin", "AC", "Heater"],
    "Kantor": ["Printer", "Modem", "Charger HP", "Charger Laptop", "Lampu Meja"],
    "Kamar Mandi": ["Water Heater", "Hair Dryer", "Shaver"]
}


# ========== HEADER ==========
st.markdown("""
<div class="main-header">
    <h1 class="main-title">⚡ SMART ENERGY</h1>
    <p class="subtitle">Hitung Energi & Biaya Listrik dengan Cerdas</p>
</div>
""", unsafe_allow_html=True)


# ========== INPUT SECTION ==========
st.markdown('<div class="section-header">📝 Input Data Alat Elektronik</div>', unsafe_allow_html=True)

# Layout 2 kolom untuk input
col1, col2 = st.columns(2)

with col1:
    kategori = st.selectbox(
        "Kategori Alat:",
        options=list(kategori_alat.keys()),
        key="kategori_select"
    )
    
    nama_alat = st.selectbox(
        "Nama Alat:",
        options=kategori_alat[kategori],
        key="alat_select"
    )
    
    daya = st.number_input(
        "Daya Alat (Watt):",
        min_value=0.0,
        value=0.0,
        step=1.0,
        format="%.1f",
        help="Contoh: 60"
    )
    
    jumlah = st.number_input(
        "Jumlah Alat:",
        min_value=0,
        value=0,
        step=1,
        help="Contoh: 2"
    )

with col2:
    jam = st.number_input(
        "Lama Penggunaan (Jam/Hari):",
        min_value=0.0,
        value=0.0,
        step=0.5,
        format="%.1f",
        help="Contoh: 5"
    )
    
    harga = st.number_input(
        "Harga per kWh (Rp):",
        min_value=0.0,
        value=0.0,
        step=100.0,
        format="%.0f",
        help="Contoh: 1500"
    )
    
    periode = st.selectbox(
        "Periode Perhitungan:",
        options=["Harian", "Bulanan", "Tahunan"],
        key="periode_select"
    )

# Tombol Hitung dan Reset
st.markdown("<br>", unsafe_allow_html=True)
btn_col1, btn_col2, btn_col3 = st.columns([1, 1, 2])

with btn_col1:
    if st.button("⚡ Hitung Energi & Biaya", type="primary", use_container_width=True):
        if daya <= 0 or jumlah <= 0 or jam <= 0 or harga <= 0:
            st.error("❌ Semua nilai harus lebih besar dari 0!")
        else:
            calc = EnergyCalculator()
            energi = calc.hitung_energi(daya, jumlah, jam, periode)
            biaya = calc.hitung_biaya(energi, harga)
            saran = calc.saran_penghematan(kategori, nama_alat)
            
            # Simpan ke session state
            st.session_state.energi = energi
            st.session_state.biaya = biaya
            st.session_state.saran = saran
            st.session_state.detail = {
                "kategori": kategori,
                "alat": nama_alat,
                "periode": periode
            }
            st.session_state.waktu_hitung = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
            st.session_state.hasil_dihitung = True
            
            st.success(f"✅ Perhitungan selesai! Energi: {energi:.2f} kWh | Biaya: Rp {biaya:,.0f}")
            st.rerun()

with btn_col2:
    if st.button("🔄 Reset", use_container_width=True):
        st.session_state.hasil_dihitung = False
        st.session_state.energi = 0
        st.session_state.biaya = 0
        st.session_state.saran = ""
        st.session_state.detail = {"kategori": "-", "alat": "-", "periode": "-"}
        st.session_state.waktu_hitung = ""
        st.success("✅ Form berhasil direset!")
        st.rerun()


# ========== HASIL SECTION ==========
st.markdown("<br>", unsafe_allow_html=True)
st.markdown('<div class="section-header">📊 Hasil Perhitungan</div>', unsafe_allow_html=True)

# Info Boxes - 3 kolom
result_col1, result_col2, result_col3 = st.columns(3)

with result_col1:
    st.markdown(f"""
    <div class="info-box info-box-blue">
        <div class="info-box-title">📋 Detail Alat</div>
        <div style="font-size: 14px; margin-top: 10px;">
            <strong>Kategori:</strong> {st.session_state.detail['kategori']}<br>
            <strong>Alat:</strong> {st.session_state.detail['alat']}<br>
            <strong>Periode:</strong> {st.session_state.detail['periode']}
        </div>
    </div>
    """, unsafe_allow_html=True)

with result_col2:
    energi_display = f"{st.session_state.energi:.2f}" if st.session_state.hasil_dihitung else "-"
    st.markdown(f"""
    <div class="info-box info-box-orange">
        <div class="info-box-title" style="color: #F57C00;">⚡ Energi Terpakai</div>
        <div class="info-box-value" style="color: #E65100;">{energi_display} kWh</div>
        <div class="info-box-detail">Per periode yang dipilih</div>
    </div>
    """, unsafe_allow_html=True)

with result_col3:
    biaya_display = f"Rp {st.session_state.biaya:,.0f}" if st.session_state.hasil_dihitung else "Rp -"
    st.markdown(f"""
    <div class="info-box info-box-green">
        <div class="info-box-title" style="color: #388E3C;">💰 Total Biaya</div>
        <div class="info-box-value" style="color: #2E7D32;">{biaya_display}</div>
        <div class="info-box-detail">Estimasi pembayaran</div>
    </div>
    """, unsafe_allow_html=True)

# Separator
st.markdown("<hr style='margin: 30px 0; border: 1px solid #E0E0E0;'>", unsafe_allow_html=True)

# Saran Penghematan
saran_text = st.session_state.saran if st.session_state.hasil_dihitung else "Klik 'Hitung Energi & Biaya' untuk melihat saran penghematan yang sesuai dengan alat elektronik Anda."

st.markdown(f"""
<div class="saran-box">
    <div class="saran-title">💡 Saran Penghematan Energi</div>
    <div class="saran-text">{saran_text}</div>
</div>
""", unsafe_allow_html=True)

# Footer dengan waktu perhitungan
if st.session_state.waktu_hitung:
    st.markdown(f"""
    <div class="footer-text">
        Dihitung pada: {st.session_state.waktu_hitung}
    </div>
    """, unsafe_allow_html=True)
else:
    st.markdown("""
    <div class="footer-text">
        Smart Energy Project © 2025 - Aplikasi Penghitung Energi Listrik
    </div>
    """, unsafe_allow_html=True)
