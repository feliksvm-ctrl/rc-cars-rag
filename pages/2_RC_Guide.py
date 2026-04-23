import streamlit as st

st.set_page_config(
    page_title="RC Guide",
    page_icon="🛠️",
    layout="wide"
)

st.markdown("""
<style>
    .stApp {
        background: linear-gradient(180deg, #0f1115 0%, #161a22 100%);
        color: #f5f5f5;
    }

    .guide-title {
        font-size: 2.4rem;
        font-weight: 800;
        color: #ff6b00;
        margin-bottom: 0.3rem;
    }

    .guide-card {
        background: rgba(255,255,255,0.04);
        border: 1px solid rgba(255,255,255,0.08);
        border-radius: 18px;
        padding: 1.2rem;
        margin-bottom: 1rem;
        box-shadow: 0 6px 20px rgba(0,0,0,0.18);
    }
</style>
""", unsafe_allow_html=True)

st.markdown('<div class="guide-title">RC Quick Guide</div>', unsafe_allow_html=True)
st.write("A compact reference page for beginners entering the RC car hobby.")

col1, col2 = st.columns(2)

with col1:
    st.markdown("""
    <div class="guide-card">
        <h3>🏎️ Main RC Car Types</h3>
        <p><b>On-road:</b> built for smooth surfaces and speed.</p>
        <p><b>Off-road:</b> better suspension and larger tires for rough terrain.</p>
        <p><b>Drift:</b> designed for controlled sliding.</p>
        <p><b>Crawler:</b> focused on torque, grip, and obstacle climbing.</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="guide-card">
        <h3>⚡ Motor Types</h3>
        <p><b>Brushed:</b> cheaper, simpler, good for beginners.</p>
        <p><b>Brushless:</b> stronger, more efficient, faster, and more durable.</p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="guide-card">
        <h3>🔋 Battery Types</h3>
        <p><b>NiMH:</b> safer and simpler but heavier and less powerful.</p>
        <p><b>LiPo:</b> lighter, stronger, and better performance, but needs more care.</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="guide-card">
        <h3>🧰 Beginner Buying Advice</h3>
        <p>For most beginners, an electric RTR hobby-grade RC car is the safest choice.</p>
        <p>Look for spare parts availability, good durability, and support from known brands.</p>
    </div>
    """, unsafe_allow_html=True)

st.markdown("## Recommended beginner checklist")
st.write("- Choose electric over nitro for easier maintenance")
st.write("- Start with RTR rather than a full kit")
st.write("- Check if spare parts are easy to buy")
st.write("- Learn battery safety early")
st.write("- Focus on control and reliability before speed")