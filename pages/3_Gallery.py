from pathlib import Path
import streamlit as st
from ui import apply_rc_theme

st.set_page_config(page_title="RC Gallery", page_icon="📸", layout="wide")
apply_rc_theme()

st.markdown("""
<div class="hero-box">
    <div class="hero-title">📸 RC Gallery</div>
    <div class="hero-subtitle">
        A more playful visual page for the app — a small RC showroom with different styles and moods.
    </div>
    <span class="rc-badge">Showroom</span>
    <span class="rc-badge">Visual inspiration</span>
    <span class="rc-badge">More playful UI</span>
</div>
""", unsafe_allow_html=True)

st.markdown('<div class="section-title">🏁 RC styles</div>', unsafe_allow_html=True)

tab1, tab2, tab3 = st.tabs(["Off-road", "Drift", "Crawlers"])

with tab1:
    c1, c2 = st.columns(2)
    with c1:
        path = Path("assets/offroad_1.jpg")
        if path.exists():
            st.image(str(path), caption="Off-road buggy", use_container_width=True)
        else:
            st.info("Dodaj `assets/offroad_1.jpg`")
    with c2:
        path = Path("assets/offroad_2.jpg")
        if path.exists():
            st.image(str(path), caption="Short course truck", use_container_width=True)
        else:
            st.info("Dodaj `assets/offroad_2.jpg`")

    st.markdown("""
    <div class="fun-box">
        <strong>Off-road vibe:</strong><br>
        Dirt, jumps, grip, suspension travel, and a lot of chaotic fun.
    </div>
    """, unsafe_allow_html=True)

with tab2:
    c1, c2 = st.columns(2)
    with c1:
        path = Path("assets/drift_1.jpg")
        if path.exists():
            st.image(str(path), caption="Street drift build", use_container_width=True)
        else:
            st.info("Dodaj `assets/drift_1.jpg`")
    with c2:
        path = Path("assets/drift_2.jpg")
        if path.exists():
            st.image(str(path), caption="Track drift car", use_container_width=True)
        else:
            st.info("Dodaj `assets/drift_2.jpg`")

    st.markdown("""
    <div class="fun-box">
        <strong>Drift vibe:</strong><br>
        Style, control, smooth slides, and a lot of visual personality.
    </div>
    """, unsafe_allow_html=True)

with tab3:
    c1, c2 = st.columns(2)
    with c1:
        path = Path("assets/crawler_1.jpg")
        if path.exists():
            st.image(str(path), caption="Rock crawler", use_container_width=True)
        else:
            st.info("Dodaj `assets/crawler_1.jpg`")
    with c2:
        path = Path("assets/crawler_2.jpg")
        if path.exists():
            st.image(str(path), caption="Trail crawler", use_container_width=True)
        else:
            st.info("Dodaj `assets/crawler_2.jpg`")

    st.markdown("""
    <div class="fun-box">
        <strong>Crawler vibe:</strong><br>
        Less speed, more precision, climbing, and technical terrain.
    </div>
    """, unsafe_allow_html=True)

st.markdown('<div class="section-title">✨ Mini showroom cards</div>', unsafe_allow_html=True)

a, b, c = st.columns(3)
with a:
    st.markdown("""
    <div class="rc-card">
        <h3>💥 Bashers</h3>
        <p>Built for rough fun, jumps, and durability. Perfect for pure excitement.</p>
    </div>
    """, unsafe_allow_html=True)

with b:
    st.markdown("""
    <div class="rc-card">
        <h3>🎯 Racers</h3>
        <p>Focused on lap times, consistency, and precision handling.</p>
    </div>
    """, unsafe_allow_html=True)

with c:
    st.markdown("""
    <div class="rc-card">
        <h3>🧗 Crawlers</h3>
        <p>Slow, technical, and satisfying — more about lines than speed.</p>
    </div>
    """, unsafe_allow_html=True)