from pathlib import Path
import html
import numpy as np
import streamlit as st
from ui import apply_rc_theme

st.set_page_config(page_title="RC Search", page_icon="🔎", layout="wide")
apply_rc_theme()

st.markdown("""
<style>
.result-card {
    padding: 1.15rem 1.2rem;
    border-radius: 22px;
    background: rgba(255,255,255,0.04);
    border: 1px solid rgba(255,255,255,0.08);
    box-shadow: 0 6px 18px rgba(0,0,0,0.18);
    margin-bottom: 1rem;
}

.result-card.best {
    background: linear-gradient(135deg, rgba(255,102,0,0.16), rgba(255,255,255,0.03));
    border: 1px solid rgba(255,102,0,0.35);
}

.result-title {
    color: white;
    font-size: 1.2rem;
    font-weight: 800;
    margin-bottom: 0.35rem;
}

.result-meta {
    color: #ffb37a;
    font-size: 0.86rem;
    font-weight: 700;
    margin-bottom: 0.6rem;
}

.result-text {
    color: #d1d5db;
    font-size: 0.98rem;
    line-height: 1.6;
}

.search-panel {
    padding: 1.2rem;
    border-radius: 22px;
    background: rgba(255,255,255,0.035);
    border: 1px solid rgba(255,255,255,0.08);
    margin-bottom: 1.2rem;
}

.small-label {
    color: #9ca3af;
    font-size: 0.9rem;
    margin-bottom: 0.35rem;
}

.example-text {
    color: #bfc5cf;
    font-size: 0.92rem;
    margin-top: 0.55rem;
}
</style>
""", unsafe_allow_html=True)

DOCUMENTS = [
    {
        "title": "RC Car Basics",
        "content": """
RC cars are miniature vehicles controlled remotely by a transmitter and receiver system.
Most RC cars have a chassis, motor, steering servo, battery, wheels, suspension, and drivetrain.
Beginner models are often ready-to-run, also called RTR, which means they come assembled and usually include electronics.
More advanced users often prefer kits because they allow better customization and a deeper understanding of how the car works.
A beginner should first think about where the car will be driven: pavement, dirt, grass, jumps, or crawling terrain.
That choice affects everything else, especially tires, suspension travel, drivetrain setup, and ride height.
        """
    },
    {
        "title": "On-Road, Off-Road, Drift, and Crawlers",
        "content": """
On-road RC cars are made for smooth surfaces and usually sit lower for stability and cornering.
Off-road buggies and trucks are built for dirt, gravel, jumps, and rougher conditions.
Drift cars are specialized for controlled sliding and usually use hard tires on smooth surfaces.
Crawlers are very different from racing models because they focus on torque, traction, articulation, and slow precision over rocks and obstacles.
If a user wants speed and racing feel, on-road or buggy platforms are usually a better fit.
If the goal is technical driving and realism, crawlers are often the most satisfying.
        """
    },
    {
        "title": "Brushed vs Brushless Motors",
        "content": """
Brushed motors are simpler, cheaper, and often easier for beginners because power delivery is gentler.
They are common in entry-level RC cars and are easier on batteries and drivetrains.
Brushless motors are more efficient, faster, and require less maintenance because they have no brushes wearing out.
They usually provide more acceleration, more top speed, and more performance overall.
However, brushless systems are often more expensive and may be too powerful for a complete beginner if the car is small or lightly built.
A beginner who wants maximum control and lower cost can start with brushed.
A user who wants stronger performance, better efficiency, and upgrade potential usually prefers brushless.
        """
    },
    {
        "title": "Batteries, Chargers, and LiPo Safety",
        "content": """
Two common battery types in RC are NiMH and LiPo.
NiMH batteries are usually simpler and more forgiving, which makes them beginner friendly.
LiPo batteries are lighter, more powerful, and deliver stronger acceleration, but they require more care.
LiPo batteries should not be over-discharged, punctured, or charged without a balance charger.
They should ideally be stored at storage voltage when not in use for longer periods.
A good charger matters because safe charging helps battery life and reduces risk.
If someone wants easy and low-stress use, NiMH is fine.
If someone wants more punch, better performance, and lower weight, LiPo is often the better choice.
        """
    },
    {
        "title": "Radio Systems, Receivers, and Servos",
        "content": """
The radio system connects the driver to the RC car.
A transmitter in the hand sends inputs to a receiver inside the vehicle.
The steering servo turns the wheels, while the ESC and motor handle throttle.
A good radio system should feel responsive and reliable, and many hobby-grade systems use 2.4 GHz technology.
For beginners, almost any decent included radio works, but serious users often upgrade for better feel, more settings, and improved reliability.
A stronger servo with better speed and torque can make steering more precise, especially on heavier cars or crawlers with big tires.
        """
    },
    {
        "title": "Chassis, Drivetrain, and Handling",
        "content": """
The chassis is the platform that holds all major components.
The drivetrain transfers power from the motor to the wheels.
Two-wheel drive cars are often lighter, simpler, and cheaper, but they may have less traction on loose surfaces.
Four-wheel drive cars usually offer better acceleration and stability, especially off-road, but they cost more and add complexity.
Weight distribution, ride height, and drivetrain layout all influence handling.
A stable beginner car often benefits from predictable steering, balanced weight, and enough traction rather than extreme speed.
        """
    },
    {
        "title": "Suspension, Tires, and Grip",
        "content": """
Tires are one of the biggest factors in RC car performance.
A powerful motor cannot compensate for the wrong tires on the wrong surface.
Off-road tires need tread for loose terrain, while on-road and drift setups use very different compounds and hardness.
Suspension tuning affects grip, stability, and how the car behaves under braking, acceleration, and cornering.
Softer suspension can improve grip on uneven terrain, while stiffer setups may feel sharper on smooth surfaces.
For many users, the first useful upgrade is not more motor power but better tires matched to the actual driving surface.
        """
    },
    {
        "title": "RTR Kits and Beginner Buying Advice",
        "content": """
RTR means ready-to-run and is usually the best starting point for a beginner.
It reduces setup difficulty and lets the user drive sooner.
A good beginner RC car should be durable, easy to maintain, and supported by spare parts.
Buying the fastest model immediately is usually not the smartest choice because beginners benefit more from control and reliability than from raw speed.
A brushed RTR or a mild brushless RTR with training settings is often ideal.
Before buying, the user should think about budget, battery type, available space to drive, and spare part availability.
        """
    },
    {
        "title": "Maintenance and Common Problems",
        "content": """
Regular maintenance keeps an RC car reliable and saves money over time.
After driving, it is good to clean dirt, check wheel nuts, inspect suspension arms, and make sure no wires are loose.
Common issues include stripped gears, worn tires, weak steering from servo problems, overheating electronics, and battery neglect.
Brushless systems usually need less motor maintenance, but bearings, drivetrains, and suspension parts still wear out.
A car that suddenly feels slow may have battery issues, drivetrain resistance, or motor overheating.
Preventive care matters more than many beginners expect.
        """
    },
    {
        "title": "Racing, Bashing, and Upgrades",
        "content": """
Bashing means casual fun driving with jumps, rough landings, and general abuse.
Racing is more about consistency, lap times, control, and fine tuning.
The best upgrade depends on the goal.
For a beginner basher, durability upgrades and better tires often matter more than raw power.
For a racer, setup changes, suspension tuning, and consistent electronics can be more important.
A very fast upgrade path can make a car harder to control if the rest of the setup is not ready for it.
Many users are happiest when they improve handling first and power second.
        """
    },
]

def split_text(text: str, chunk_size: int = 300, overlap: int = 90):
    text = " ".join(text.split())
    chunks = []
    start = 0

    while start < len(text):
        end = start + chunk_size
        chunk = text[start:end]
        chunks.append(chunk)

        if end >= len(text):
            break

        start = end - overlap

    return chunks

@st.cache_resource(show_spinner=False)
def load_model():
    from sentence_transformers import SentenceTransformer
    return SentenceTransformer("all-MiniLM-L6-v2")

@st.cache_resource
def build_search_index():
    model = load_model()
    chunk_records = []

    for doc in DOCUMENTS:
        chunks = split_text(doc["content"])
        for i, chunk in enumerate(chunks):
            chunk_records.append(
                {
                    "title": doc["title"],
                    "chunk_id": i + 1,
                    "text": chunk,
                    "full_document": doc["content"].strip(),
                }
            )

    texts = [item["text"] for item in chunk_records]

    embeddings = model.encode(
        texts,
        normalize_embeddings=True,
        convert_to_numpy=True,
        show_progress_bar=False,
    )

    return chunk_records, embeddings

def search_documents(query: str, top_k: int = 3):
    model = load_model()
    chunk_records, embeddings = build_search_index()

    query_embedding = model.encode(
        [query],
        normalize_embeddings=True,
        convert_to_numpy=True,
        show_progress_bar=False,
    )[0]

    similarities = embeddings @ query_embedding
    ranked_indices = np.argsort(similarities)[::-1]

    unique_results = []
    seen_titles = set()

    for idx in ranked_indices:
        record = chunk_records[idx]

        if record["title"] not in seen_titles:
            seen_titles.add(record["title"])
            record = record.copy()
            record["similarity"] = float(similarities[idx])
            unique_results.append(record)

        if len(unique_results) == top_k:
            break

    return unique_results

def render_result_card(title, label, text, similarity=None, best=False):
    safe_title = html.escape(title)
    safe_label = html.escape(label)
    safe_text = html.escape(text).replace("\n", "<br>")

    sim_html = ""
    if similarity is not None:
        sim_percent = round(max(0.0, min(1.0, similarity)) * 100)
        sim_html = f" • Match score: {sim_percent}%"

    card_class = "result-card best" if best else "result-card"

    st.markdown(
        f"""
        <div class="{card_class}">
            <div class="result-title">{safe_title}</div>
            <div class="result-meta">{safe_label}{sim_html}</div>
            <div class="result-text">{safe_text}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

if "search_query" not in st.session_state:
    st.session_state.search_query = ""

st.markdown("""
<div class="hero-box">
    <div class="hero-title">🔎 Semantic Search Garage</div>
    <div class="hero-subtitle">
        Ask natural questions and retrieve the most relevant RC car knowledge in a clean and simple way.
    </div>
    <span class="rc-badge">Best match first</span>
    <span class="rc-badge">Related sources</span>
    <span class="rc-badge">Semantic retrieval</span>
</div>
""", unsafe_allow_html=True)

with st.form("search_form"):
    st.markdown('<div class="small-label">Ask a question about RC cars</div>', unsafe_allow_html=True)

    query = st.text_input(
        "Ask a question about RC cars",
        value=st.session_state.search_query,
        label_visibility="collapsed",
        placeholder="Example: What is the difference between brushed and brushless motors?",
    )

   

    search_clicked = st.form_submit_button("Search", use_container_width=True)
    st.markdown("</div>", unsafe_allow_html=True)

if search_clicked:
    st.session_state.search_query = query

if search_clicked and query.strip():
    with st.spinner("Searching the garage..."):
        results = search_documents(query.strip(), top_k=3)

    if results:
        st.markdown('<div class="section-title">🏁 Best match</div>', unsafe_allow_html=True)

        best = results[0]
        render_result_card(
            title=best["title"],
            label=f"Top result • Chunk {best['chunk_id']}",
            text=best["text"],
            similarity=best.get("similarity"),
            best=True,
        )

        with st.expander("Show full top document"):
            st.write(best["full_document"])

        if len(results) > 1:
            st.markdown('<div class="section-title">📚 Other useful matches</div>', unsafe_allow_html=True)

            for i, result in enumerate(results[1:], start=2):
                render_result_card(
                    title=result["title"],
                    label=f"Related result #{i} • Chunk {result['chunk_id']}",
                    text=result["text"],
                    similarity=result.get("similarity"),
                    best=False,
                )

                with st.expander(f"Show full document: {result['title']}"):
                    st.write(result["full_document"])

    else:
        st.warning("No matches found.")

elif search_clicked and not query.strip():
    st.warning("Please enter a question first.")