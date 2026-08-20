import streamlit as st
import os
from gizibot_engine import GiziBotEngine

st.set_page_config(
    page_title="GiziBot — Asisten AI Posyandu & Gizi Anak",
    page_icon="👶",
    layout="wide"
)

# Inisialisasi Engine GiziBot (cached agar cepat)
@st.cache_resource
def get_bot_engine():
    return GiziBotEngine()

bot_engine = get_bot_engine()

# Sidebar Info
st.sidebar.title("👶 GiziBot AI Module")
st.sidebar.markdown("**Asisten Pintar Posyandu & Gizi Anak**")
st.sidebar.info("Modul AI & Data Research berbasis Google Gemini API & Panduan Resmi Kemenkes RI.")

st.sidebar.markdown("---")
st.sidebar.subheader("STATUS SISTEM:")
if bot_engine.is_connected:
    st.sidebar.success("Gemini API: Terhubung 🟢")
else:
    st.sidebar.warning("Mode: Offline Smart Engine 🟡")

st.sidebar.markdown("---")
st.sidebar.subheader("💡 Pertanyaan Cepat (Quick Prompts):")

sample_prompts = [
    "Berapa takaran protein ikan untuk bayi 8 bulan?",
    "Bagaimana 5 pilar utama mencegah stunting?",
    "Tekstur MPASI yang pas untuk bayi 10 bulan?",
    "Kapan balita harus segera dirujuk ke Puskesmas?"
]

selected_prompt = None
for p in sample_prompts:
    if st.sidebar.button(p):
        selected_prompt = p

# Header Utama
st.title("💬 GiziBot — Asisten AI Posyandu & Gizi Balita")
st.caption("Konsultasi Gizi Anak, Panduan MPASI, Dosis Protein Ikan, & Pencegahan Stunting secara Instan")

# Inisialisasi Riwayat Chat
if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "assistant", "content": "Halo Kader Posyandu! Saya **GiziBot**, asisten AI yang siap membantu konsultasi gizi balita, dosis bubuk protein ikan, dan panduan stunting. Ada yang bisa saya bantu hari ini?"}
    ]

# Tampilkan Riwayat Chat
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# Tangani input user (dari tombol sidebar atau kolom text chat)
user_input = selected_prompt or st.chat_input("Ketik pertanyaan seputar gizi anak / posyandu di sini...")

if user_input:
    # Tampilkan pesan user
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.markdown(user_input)

    # Dapatkan respon dari GiziBot Engine
    with st.spinner("GiziBot sedang berpikir dan mencocokkan panduan resmi..."):
        result = bot_engine.generate_response(user_input, session_id="streamlit_session")
        response_text = result["response"]

    # Tampilkan respon bot
    st.session_state.messages.append({"role": "assistant", "content": response_text})
    with st.chat_message("assistant"):
        st.markdown(response_text)
