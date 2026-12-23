
import streamlit as st
import os

st.set_page_config(
    page_title="Happy Birthday!",
    page_icon="🎂",
    layout="wide"
)

# ===== Beddli hna =====
NAME = "Bestie"

MESSAGE = """Happy birthday, my dear!
May your year be full of joy,
as much as you bring into my life.
You are not just my friend, you are my sister."""
# ======================

st.markdown(
    """
    <style>
    .stApp {
        background: linear-gradient(135deg, #ffe0ec, #e8d9ff);
    }
    </style>
    """,
    unsafe_allow_html=True
)

st.markdown(
    f"<h1 style='text-align:center;color:#d63384;'>🎂 Happy Birthday {NAME}! 🎂</h1>",
    unsafe_allow_html=True
)

st.markdown(
    f"<h3 style='text-align:center;color:#8e44ad;'>{MESSAGE}</h3>",
    unsafe_allow_html=True
)

st.markdown("---")

# Photos
folder = "static/photos"

if os.path.exists(folder):
    photos = sorted(
        f for f in os.listdir(folder)
        if f.lower().endswith((".jpg", ".jpeg", ".png", ".webp", ".gif"))
    )

    st.markdown(
        "<h2 style='text-align:center;'>📸 Our Memories</h2>",
        unsafe_allow_html=True
    )

    cols = st.columns(3)

    for i, photo in enumerate(photos):
        with cols[i % 3]:
            st.image(os.path.join(folder, photo), use_container_width=True)

# Music
song = "static/song.mp3"

if os.path.exists(song):
    st.markdown("### 🎵 A special song for you")
    with open(song, "rb") as audio:
        st.audio(audio.read(), format="audio/mp3")

st.markdown(
    "<h3 style='text-align:center;color:#d63384;'>Made with love ❤️</h3>",
    unsafe_allow_html=True
)
