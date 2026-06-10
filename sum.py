from streamlit_extras.let_it_rain import rain
import streamlit as st
import time

# Sayfa ayarları (Telefona uygun başlık ve ikon)
st.set_page_config(page_title="20 OLDUNN!!! 🎉", page_icon="🎂", layout="centered")

# Arkadaşının ismi ve mesajın (Buraları dilediğin gibi değiştirebilirsin!)
arkadas_ismi = "Sümmmm <3" 

# CSS ile arka planı tatlı bir pastel pembe/mor yapalım ve yazıları güzelleştirelim
st.markdown("""
    <style>
    .stApp {
        background: linear-gradient(135deg, #ffe5ec 0%, #ffc2d1 100%);
        text-align: center;
    }
    .ana-baslik {
        color: #ff4d6d;
        font-family: 'Arial', sans-serif;
        font-size: 2.5rem;
        font-weight: bold;
        margin-top: 20px;
    }
    .mesaj {
        color: #4a4a4a;
        font-size: 1.2rem;
        line-height: 1.6;
        padding: 10px;
        background-color: rgba(255, 255, 255, 0.6);
        border-radius: 15px;
    }
    </style>
""", unsafe_allow_html=True)

# Başlık
st.markdown('<p class="ana-baslik">İYİ Kİ DOĞDUN Bİ TANEMMM!!! 🥳🎂</p>', unsafe_allow_html=True)

# İlk başta mumlar yanık bir pasta gösterelim
st.write("")
pasta_alani = st.empty()
pasta_alani.markdown("<h1 style='font-size: 100px; margin: 0;'>🎂</h1>", unsafe_allow_html=True)

st.write("")

# Mumları üfleme butonu
if 'ufledi' not in st.session_state:
    st.session_state.ufledi = False

if not st.session_state.ufledi:
    st.write("✨ Bir dilek tut ve mumları üfle! ✨")
    if st.button("💨 MUMLARI ÜFLE!"):
        st.session_state.ufledi = True
        st.balloons() # Ekrandan yukarı balonlar uçuran Streamlit sihri 🎈
        st.toast("NE DİLEDİYSEN GERÇEK OLSUN BİZ HEP SENİNLEYİZZ ✨")
        time.sleep(0.5)

# Mumlar üflendikten sonra çıkacak ekran
if st.session_state.ufledi:
    # Pastayı mumsuz/dilim pasta yapalım :)
    pasta_alani.markdown("<h1 style='font-size: 100px; margin: 0;'>🍰✨</h1>", unsafe_allow_html=True)
    
    # Doğum Günü Mesajın
    st.markdown(f"""
    <div class="mesaj">
        💝 Canım bi tanem Süm'üm, 20. yaşına her ne kadar ailenden ve bizden uzak girsen de her zaman yanında olduğumuzu bil diye doğum gününü böyle kutlamak istedim
        umarım çooooook beğenirsin. NEYSE yeni yaşın kutlu çoook mutlu, sağlıklı, başarılı ve bol aşklı geçsinnn!! seni çooook seviyorummm iyi ki varsınnn!!!🥂✨
    </div>
    """, unsafe_allow_html=True)
    
    # Buraya istersen ikinizin bir fotoğrafını ekleyebilirsin:
    # st.image("fotografiniz.jpg", caption="Unutulmaz bir anı ❤️", use_container_width=True)
    
    # Kutlama konfetileri
    rain(emoji="✨", font_size=35, falling_speed=4, animation_length="infinite")
