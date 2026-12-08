import streamlit as st
import borsapy as bp
import pandas as pd
import numpy as np

# --- SAYFA AYARLARI ---
st.set_page_config(page_title="A Pro", page_icon="📈", layout="centered")

# --- ÖZEL CSS (ŞIK TASARIM) ---
st.markdown("""
    <style>
    .stApp {
        background-color: #0E1117;
    }
    .stButton>button {
        width: 100%;
        border-radius: 10px;
        height: 3em;
        background-color: #1f77b4;
        color: white;
        font-weight: bold;
        border: 1px solid #1f77b4;
        transition: all 0.3s;
    }
    .stButton>button:hover {
        background-color: #2ca02c;
        border-color: #2ca02c;
        transform: scale(1.02);
    }
    h1, h2, h3, p {
        color: white !important;
        text-align: center;
    }
    </style>
""", unsafe_allow_html=True)

# --- BAŞLIK ---
st.markdown("<h1>📈 A Pro</h1>", unsafe_allow_html=True)
st.markdown("<p>Trade Sistemi Komuta Merkezi</p>", unsafe_allow_html=True)
st.markdown("---")

# --- BIST 100 LİSTESİ ---
hisseler = [
    "CWENE", "THYAO", "PGSUS", "ALARK", "TOASO", "ENERY", "MPARK", "TUKAS", "CCOLA", "TCKRC",
    "TAVHL", "KCAER", "GARAN", "ALTNY", "KATMR", "EGEEN", "BIMAS", "PAHOL", "BRSAN", "BERA",
    "TRMET", "ASTOR", "ENTRA", "TRENJ", "BTCIM", "AKSA", "AHGAZ", "GUBRF", "FROTO", "ENKAI",
    "TKFEN", "TRALT", "GWIND", "ECILC", "GLRMK", "EGGUB", "TUPRS", "VAKBN", "OTKAR",
    "LMKDC", "EUREN", "CVKMD", "EREGL", "AKFYE", "ASELS", "ISDMR", "AKSEN", "KARSN", "ENJSA",
    "CIMSA", "TSKB", "OYAKC", "SNGYO", "AYGAZ", "KCHOL", "ISMEN", "ZOREN", "ISCTR",
    "KORDS", "TABGD", "TRGYO", "HALKB", "TTKOM", "AKBNK", "CANTE", "BINHO", "KRDMD", "ANSGR",
    "FENER", "BRYAT", "ANHYT", "ECZYT", "AEFES", "MGROS", "EKGYO", "SAHOL", "TCELL",
    "YKBNK", "DOHOL", "ARCLK", "VESTL", "SISE", "GLYHO", "AKCNS", "TTRAK", "MAVI", "ALBRK",
    "RGYAS", "SASA", "AGHOL", "PETKM", "DOAS", "GRSEL", "ODAS", "HEKTS", "OBAMS",
    "RYSAS", "ULKER", "TURSG", "SOKM"
]

# --- BUTONLAR ---
col1, col2, col3 = st.columns(3)

with col1:
    btn_gunluk = st.button("Günlük Tarama")
with col2:
    btn_haftalik = st.button("Haftalık Tarama")
with col3:
    btn_akilli = st.button("Akıllı Tarama")

# --- FONKSİYONLAR ---
def gunluk_tarama():
    sonuclar = []
    for h in hisseler:
        try:
            t = bp.Ticker(h)
            df = t.history(period="3mo", interval="1d")
            if df is not None and len(df) > 21:
                df['SMA'] = df['Close'].rolling(20).mean()
                df['High-Low'] = df['High'] - df['Low']
                df['High-PC'] = abs(df['High'] - df['Close'].shift(1))
                df['Low-PC'] = abs(df['Low'] - df['Close'].shift(1))
                df['TR'] = df[['High-Low', 'High-PC', 'Low-PC']].max(axis=1)
                df['ATR'] = df['TR'].rolling(14).mean()
                df['ATR_Stop'] = df['Close'] - (df['ATR'] * 1.5)
                df['Vol_SMA'] = df['Volume'].rolling(20).mean()
                
                f = df['Close'].iloc[-1]
                sma = df['SMA'].iloc[-1]
                atr_stop = df['ATR_Stop'].iloc[-1]
                hacim = df['Volume'].iloc[-1]
                vol_ort = df['Vol_SMA'].iloc[-1]
                
                if f > sma and atr_stop > sma:
                    hacim_durumu = "Hacimli" if hacim > vol_ort else "Hacimsiz"
                    sonuclar.append({"Hisse": h, "Fiyat": round(f, 2), "ATRStop": round(atr_stop, 2), "Durum": f"✅ YEŞİL OK ({hacim_durumu})"})
        except:
            continue
    return sonuclar

# --- TIKLAMA İŞLEMLERİ ---
if btn_gunluk:
    with st.spinner('Günlük veriler taranıyor...'):
        res = gunluk_tarama()
        if res:
            st.table(pd.DataFrame(res))
        else:
            st.warning("Kriterlere uyan hisse bulunamadı.")

if btn_haftalik:
    st.info("Haftalık Tarama Modülü (borsapy ile) hazırlanıyor...")
    
if btn_akilli:
    st.success("Akıllı Tarama (Günlük + Haftalık + Hacim) Modülü hazırlanıyor...")
