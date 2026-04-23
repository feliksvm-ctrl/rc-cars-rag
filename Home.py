from pathlib import Path
import random
import streamlit as st
from ui import apply_rc_theme

st.set_page_config(page_title="RC Cars Home", page_icon="🏎️", layout="wide")
apply_rc_theme()

tips = [
    "Brushless motors give more speed and punch, but brushed setups are great for beginners.",
    "Tires can completely change how an RC car feels on the track.",
    "A good charger is just as important as a good battery.",
    "For beginners, RTR models are usually the easiest and most fun starting point.",
]

st.markdown("""
<div class="hero-box">
    <div class="hero-title">🏎️ RC Cars Knowledge Base</div>
    <div class="hero-subtitle">
        Explore the world of RC cars in a fun, beginner-friendly way — from motors and batteries
        to tires, upgrades, and buying advice.
    </div>
    <span class="rc-badge">Beginner friendly</span>
    <span class="rc-badge">Semantic search</span>
    <span class="rc-badge">RC garage vibes</span>
    <span class="rc-badge">Fast & fun</span>
</div>
""", unsafe_allow_html=True)

BASE_DIR = Path(__file__).resolve().parent
ASSETS_DIR = BASE_DIR / "assets"
img_path = ASSETS_DIR / "rc_banner.jpg"

if img_path.exists():
    st.image(str(img_path), use_container_width=True)
else:
    st.error("Slike ne najdem.")

st.markdown('<div class="section-title">🔥 Explore the garage</div>', unsafe_allow_html=True)

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div class="rc-card">
        <h3>🔎 Search</h3>
        <p>Ask natural-language questions like a real beginner or enthusiast and get the most relevant RC knowledge back.</p>
    </div>
    """, unsafe_allow_html=True)
    st.page_link("pages/1_Search.py", label="Go to Search", icon="🏁")

with col2:
    st.markdown("""
    <div class="rc-card">
        <h3>📘 RC Guide</h3>
        <p>A quick beginner guide to the main RC topics: motors, batteries, drivetrains, tires, and more.</p>
    </div>
    """, unsafe_allow_html=True)
    st.page_link("pages/2_RC_Guide.py", label="Open RC Guide", icon="🧭")

with col3:
    st.markdown("""
    <div class="rc-card">
        <h3>🖼️ Gallery</h3>
        <p>Browse visual inspiration: off-road beasts, drift builds, crawlers, and colorful track machines.</p>
    </div>
    """, unsafe_allow_html=True)
    st.page_link("pages/4_Gallery.py", label="Open Gallery", icon="📸")

st.markdown('<div class="section-title">⚡ Pit stop stats</div>', unsafe_allow_html=True)

m1, m2, m3 = st.columns(3)
m1.metric("Garage mood", "Fun")
m2.metric("Learning mode", "On")
m3.metric("Speed level", "Fast")

st.markdown(f"""
<div class="fun-box">
    <strong>💡 Tip of the day:</strong><br>
    {random.choice(tips)}
</div>
""", unsafe_allow_html=True)

st.markdown('<div class="section-title">🎯 Try these questions</div>', unsafe_allow_html=True)

q1, q2 = st.columns(2)

with q1:
    st.markdown("""
    - Which RC car is best for a beginner?
    - What is the difference between brushed and brushless motors?
    - Are LiPo batteries worth it?
    """)

with q2:
    st.markdown("""
    - Which tires are best for off-road driving?
    - What upgrades improve handling the most?
    - RTR or kit: what should I buy first?
    """)

st.caption("Built for curious beginners and RC enthusiasts alike.")