import streamlit as st

def apply_rc_theme():
    st.markdown("""
    <style>
        .stApp {
            background: linear-gradient(180deg, #0b0f14 0%, #111827 100%);
        }

        [data-testid="stSidebar"] {
            background: linear-gradient(180deg, #111111 0%, #1f2937 100%);
            border-right: 1px solid rgba(255,255,255,0.06);
        }

        .block-container {
            padding-top: 2rem;
            padding-bottom: 2rem;
            max-width: 1200px;
        }

        .hero-box {
            padding: 2.2rem;
            border-radius: 24px;
            background: linear-gradient(135deg, rgba(255,102,0,0.18), rgba(255,255,255,0.03));
            border: 1px solid rgba(255,255,255,0.08);
            box-shadow: 0 10px 30px rgba(0,0,0,0.25);
            margin-bottom: 1.2rem;
        }

        .hero-title {
            font-size: 2.7rem;
            font-weight: 800;
            line-height: 1.1;
            margin-bottom: 0.6rem;
            color: white;
        }

        .hero-subtitle {
            font-size: 1.05rem;
            color: #d1d5db;
            margin-bottom: 1rem;
        }

        .rc-badge {
            display: inline-block;
            padding: 0.35rem 0.75rem;
            margin-right: 0.45rem;
            margin-bottom: 0.45rem;
            border-radius: 999px;
            background: rgba(255,102,0,0.16);
            border: 1px solid rgba(255,102,0,0.32);
            color: #ffd6b3;
            font-size: 0.85rem;
            font-weight: 600;
        }

        .rc-card {
            padding: 1.2rem;
            border-radius: 22px;
            background: rgba(255,255,255,0.04);
            border: 1px solid rgba(255,255,255,0.08);
            box-shadow: 0 6px 18px rgba(0,0,0,0.18);
            transition: 0.25s ease;
            min-height: 190px;
        }

        .rc-card:hover {
            transform: translateY(-4px);
            border-color: rgba(255,102,0,0.45);
            box-shadow: 0 14px 30px rgba(0,0,0,0.22);
        }

        .rc-card h3 {
            color: white;
            margin-bottom: 0.55rem;
        }

        .rc-card p {
            color: #d1d5db;
            font-size: 0.97rem;
        }

        .fun-box {
            padding: 1rem 1.1rem;
            border-radius: 18px;
            background: rgba(255, 173, 51, 0.10);
            border-left: 4px solid #ff7a18;
            margin-top: 0.8rem;
            margin-bottom: 0.8rem;
        }

        .fun-box strong {
            color: white;
        }

        .section-title {
            font-size: 1.4rem;
            font-weight: 800;
            color: white;
            margin-top: 1.2rem;
            margin-bottom: 0.8rem;
        }

        div[data-testid="stMetric"] {
            background: rgba(255,255,255,0.04);
            border: 1px solid rgba(255,255,255,0.08);
            padding: 0.8rem;
            border-radius: 18px;
        }

        .small-muted {
            color: #9ca3af;
            font-size: 0.9rem;
        }
    </style>
    """, unsafe_allow_html=True)