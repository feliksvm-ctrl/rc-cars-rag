import streamlit as st

st.set_page_config(
    page_title="About Project",
    page_icon="📘",
    layout="wide"
)

st.markdown("""
<style>
    .stApp {
        background: linear-gradient(180deg, #0f1115 0%, #161a22 100%);
        color: #f5f5f5;
    }

    .about-title {
        font-size: 2.4rem;
        font-weight: 800;
        color: #ff6b00;
        margin-bottom: 0.5rem;
    }

    .about-box {
        background: rgba(255,255,255,0.04);
        border: 1px solid rgba(255,255,255,0.08);
        border-radius: 18px;
        padding: 1.2rem;
        margin-bottom: 1rem;
        box-shadow: 0 6px 20px rgba(0,0,0,0.18);
    }
</style>
""", unsafe_allow_html=True)

st.markdown('<div class="about-title">About This Project</div>', unsafe_allow_html=True)

st.markdown("""
<div class="about-box">
    <h3>Project overview</h3>
    <p>
        This web application is a Retrieval-Augmented Generation (RAG) project built with Streamlit,
        LangChain, ChromaDB, and sentence-transformer embeddings.
    </p>
    <p>
        The topic of the project is RC cars. The knowledge base includes 10 documents that cover multiple
        subtopics such as motors, batteries, suspension, radio systems, maintenance, upgrades, and beginner advice.
    </p>
</div>
""", unsafe_allow_html=True)

st.markdown("""
<div class="about-box">
    <h3>How it works</h3>
    <p>1. The documents are split into smaller chunks.</p>
    <p>2. Each chunk is converted into an embedding vector.</p>
    <p>3. The vectors are stored in ChromaDB.</p>
    <p>4. When the user asks a question, the app retrieves the most relevant chunks.</p>
    <p>5. These results are shown as semantic search matches.</p>
</div>
""", unsafe_allow_html=True)

st.markdown("""
<div class="about-box">
    <h3>Why RC cars?</h3>
    <p>
        RC cars are a broad and interesting topic with many natural subtopics. This makes them a strong fit
        for a semantic search application because users can ask a wide variety of questions using everyday language.
    </p>
</div>
""", unsafe_allow_html=True)

st.markdown("## Tools used")
st.write("- Streamlit")
st.write("- LangChain")
st.write("- ChromaDB")
st.write("- sentence-transformers")
st.write("- Python")

st.info("This page can also help you when writing your project report or presentation.")