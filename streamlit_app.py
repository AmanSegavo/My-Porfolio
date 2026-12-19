"""
Abdurrahman Assegaf - Portfolio
Isi portfolio ini mengikuti "CV - Abdurrahman Assegaf.pdf".
Untuk mengubah konten, edit blok data (ME, EXPERIENCE, PROJECTS, SKILLS, CERTS) di bawah,
bukan kode tampilannya.
"""

import base64
import html
import io
import os
import time
from collections import deque
from pathlib import Path

import matplotlib.colors as mcolors
import matplotlib.pyplot as plt
import numpy as np
import streamlit as st

BASE = Path(__file__).parent
CV_PDF = BASE / "00_CV_dan_Surat_Lamaran" / "CV - Abdurrahman Assegaf.pdf"
PHOTO = BASE / "profile.png"

# ======================================================================
# DATA (sumber kebenaran: CV)
# ======================================================================
ME = {
    "name": "Abdurrahman Assegaf",
    "alias": "Aman Segavo",
    "headline": "Data Scientist · AI Researcher · Software Developer",
    "location": "Palembang, Indonesia",
    "email": "amanshop328@gmail.com",
    "phone": "+62 851 1187 4245",
    "whatsapp": "https://wa.me/6285111874245",
    "availability": "Available for full-time on-site, hybrid or remote roles",
    "summary": (
        "Data science practitioner, AI researcher (neuro-symbolic and LLM evaluation) and software "
        "developer focused on solving complex problems. Bachelor's student in Data Science "
        "(Semester 5, Universitas Terbuka Palembang) and participant in the Hacktiv8 Data Science & AI "
        "Machine Learning program. Experienced with domain-specific languages (DSL), AI-based program "
        "synthesis for ARC-AGI, LLM benchmark evaluation (Kaggle Benchmarks SDK), predictive machine "
        "learning and interactive dashboards (Streamlit/Laravel). Also dedicated to IT support, "
        "systems management and user education."
    ),
}

LINKS = [
    ("GitHub", "https://github.com/AmanSegavo"),
    ("LinkedIn", "https://www.linkedin.com/in/abdurrahman-assegaf-bba50834a/"),
    ("Kaggle", "https://www.kaggle.com/amansegavo"),
    ("Email", f"mailto:{ME['email']}"),
]

EXPERIENCE = [
    {
        "title": "Founder",
        "org": "Jostru Techsolution",
        "period": "Present",
        "place": "Palembang, Indonesia",
        "points": [
            "Founded and lead Jostru Techsolution, designing web platforms and automated data systems.",
            "Build web platforms with Laravel and analyze data with Python.",
        ],
    },
    {
        "title": "Teacher & IT Support",
        "org": "Pondok Pesantren Adz-Dzikro, Palembang",
        "period": "Sep 2025 – Jul 2026",
        "place": "Banyuasin 2, South Sumatra, Indonesia",
        "points": [
            "Managed daily IT operations (LAN/Wi-Fi, troubleshooting) and integrated data administration.",
            "Designed a structured curriculum and ran periodic evaluations.",
        ],
    },
]

EDUCATION = [
    {
        "title": "Data Science & AI Machine Learning Program",
        "org": "Hacktiv8",
        "period": "Jan 2026 – Present",
        "place": "Online, Indonesia",
        "points": [],
    },
    {
        "title": "Bachelor of Data Science",
        "org": "Universitas Terbuka, Palembang",
        "period": "2023 – Present",
        "place": "Palembang, Indonesia",
        "points": [],
    },
]

TABLEAU_URL = (
    "https://public.tableau.com/app/profile/abdurrahman.assegaf/viz/"
    "P0M1_Abdurrahman_Assegaf_Oil_Well_Anomaly_Dashboard/ExecutiveOverviewDataVisualization"
)

PROJECTS = [
    # ---- Proyek yang tercantum di CV ----
    {
        "group": "cv",
        "title": "Static Grid Reasoning: Neuro-Symbolic Approach for ARC-AGI Solvers",
        "period": "2024 – Present",
        "blurb": (
            "Independent research (AI Researcher & Lead Developer) for the ARC Prize 2026 Paper Track: "
            "\"Static Grid Reasoning: Dual-System Neuro-Symbolic Approach for ARC-AGI Solvers.\""
        ),
        "points": [
            "Designed the research architecture, combining the visual intuition of an LLM (System 1) "
            "with a deterministic DSL code executor and automated verifier (System 2).",
            "Integrated an automated model testing module using the Kaggle Benchmarks SDK/CLI "
            "(kaggle-benchmarks) and published research notebooks on Kaggle and GitHub.",
            "Built an interactive reasoning dashboard (Streamlit + HTML5/CSS) for real-time visualization "
            "of 2D matrix object decomposition.",
        ],
        "stack": ["LLM", "Domain-Specific Language (DSL)", "Kaggle Benchmarks SDK", "Streamlit", "HTML5", "CSS", "GitHub"],
        "links": [("Repository", "https://github.com/AmanSegavo/arc-prize-2026-paper-track")],
    },
    {
        "group": "cv",
        "title": "Oil Well Anomaly Detection: Industrial IoT Analysis (Hacktiv8 Milestone 1)",
        "period": "2026",
        "blurb": (
            "Analyzed sensor data from Petrobras' 3W Dataset to compare normal and anomalous oil well "
            "conditions and recommend an early warning approach."
        ),
        "points": [
            "Cleaned a 20,000-row, 30-column sensor sample, removing extreme missing values and sensor "
            "error codes to produce a 15,370-row analysis-ready dataset.",
            "Mean tubing pressure (P-TPT) was 12.19 MPa in normal operation vs 16.36 MPa during anomalies; "
            "temperature (T-TPT) dropped from a stable 118.2 °C to 89.3 °C.",
            "Built a 2-page interactive Tableau dashboard (Executive Overview and Statistical "
            "Analysis/Business Insights) and published code and documentation on GitHub.",
        ],
        "stack": ["Python", "Pandas", "NumPy", "SciPy", "Matplotlib", "Seaborn", "Tableau Public", "Git"],
        "links": [
            ("Repository", "https://github.com/AmanSegavo/Oil-Well-Sensor-Anomaly-Analysis"),
            ("Tableau dashboard", TABLEAU_URL),
        ],
    },
    {
        "group": "cv",
        "title": "Adzdzikro: Academic Information System",
        "period": "",
        "blurb": "Academic information system platform for Pondok Pesantren Adz-Dzikro, built with Laravel.",
        "points": [],
        "stack": ["Laravel", "PHP", "Blade"],
        "links": [],
    },
    {
        "group": "cv",
        "title": "Sentiment Analysis of YouTube Comments on the Iran–Israel Conflict",
        "period": "",
        "blurb": "NLP sentiment analysis on YouTube comment datasets related to the Iran–Israel conflict.",
        "points": [],
        "stack": ["Python", "Jupyter Notebook"],
        "links": [],
    },
    # ---- Proyek bootcamp Hacktiv8 (dari README repo, belum ada di CV) ----
    {
        "group": "bootcamp",
        "title": "Mortgage Loan Approval Prediction, Oregon 2023",
        "period": "Hacktiv8",
        "blurb": "Binary classification on 44,945 HMDA home-purchase applications (about 11.5% denied).",
        "points": [
            "Compared five classifiers with stratified 5-fold cross-validation; selected HistGradientBoosting, "
            "tuned with RandomizedSearchCV, with the decision threshold chosen from out-of-fold predictions.",
            "Test set: PR-AUC 0.720, ROC-AUC 0.890, precision 0.742, recall 0.616, F1 0.673.",
            "Delivered as a Streamlit app with an EDA page and a prediction page (form or CSV upload).",
        ],
        "stack": ["Python", "scikit-learn", "Streamlit"],
        "links": [
            ("Repository", "https://github.com/AmanSegavo/Mortgage-Loan-Approval-Analysis-and-Prediction-Oregon-2023"),
            ("Live app", "https://pnilbb6bpsgpywly3zue2r.streamlit.app/"),
        ],
    },
    {
        "group": "bootcamp",
        "title": "GTA VI Metacritic: Sentiment Analysis and Rating Prediction",
        "period": "Hacktiv8",
        "blurb": "NLP model that predicts a review's rating (0-10 scale) from its content.",
        "points": [
            "Compared baseline, Conv1D, BiGRU and multi-branch neural networks built with TensorFlow/Keras.",
            "The deployed multi-branch model reaches a test MAE of 1.533 points, versus 4.141 for a "
            "predict-the-mean baseline.",
        ],
        "stack": ["TensorFlow", "Keras", "NLP", "Streamlit"],
        "links": [("Repository", "https://github.com/AmanSegavo/GTA-VI-Metacritic-Sentiment-Analysis-Rating-Prediction")],
    },
    {
        "group": "bootcamp",
        "title": "Electric Vehicle Population ETL Pipeline",
        "period": "Hacktiv8",
        "blurb": "Batch data pipeline for 304,258 Washington State EV registrations.",
        "points": [
            "PostgreSQL, then an Apache Airflow DAG (fetch, clean, index), then Elasticsearch and a Kibana "
            "dashboard. Runs locally with Docker Compose.",
            "Seven Great Expectations data-quality checks, all passing. Indexing is idempotent by vehicle ID.",
        ],
        "stack": ["PostgreSQL", "Airflow", "Great Expectations", "Elasticsearch", "Kibana", "Docker Compose"],
        "links": [("Repository", "https://github.com/AmanSegavo/Electric-Vehicle-Population-ETL-Pipeline")],
    },
]

OTHER_WORK = [
    ("House price regression (Ames Housing)", "https://github.com/AmanSegavo/Prediksi_Harga_Rumah_Regresi-"),
    ("Kaggle Playground S6E8: smartphone addiction classification", "https://github.com/AmanSegavo/Kaggle-S6E8-Smartphone-Addiction"),
    ("Kaggle Playground S6E7: student health baseline", "https://github.com/AmanSegavo/S6E7_StudentHealth_Baseline"),
]

SKILLS = {
    "Languages": ["SQL", "Python", "PHP", "Java", "JavaScript", "HTML", "Bash"],
    "Visualization / BI": ["Tableau", "Power BI", "Looker"],
    "Libraries": ["Pandas", "NumPy", "Matplotlib", "Seaborn", "OpenCV", "TensorFlow", "Scikit-learn"],
    "Frameworks": ["Laravel", "Blade", "Bootstrap", "Tailwind CSS", "Streamlit"],
    "Databases": ["PostgreSQL", "MySQL", "BigQuery", "NoSQL"],
    "Data engineering": ["Apache Airflow", "Docker Compose", "Elasticsearch/Kibana", "Great Expectations"],
    "Tools": ["Git", "GitHub", "Jupyter Notebook", "VS Code"],
    "Cybersecurity / Cloud": ["Linux", "Google Cloud", "AWS"],
    "Techniques": ["Data cleaning", "Exploratory data analysis", "Data visualization", "A/B testing", "Statistical analysis"],
}

COURSERA = "https://coursera.org/verify/"
DICODING = "https://dicoding.com/certificates/"
CERTS = [
    ("Data Analytics Professional Certificate", "Google · Mar 2026", ""),
    ("Python for Data Science, AI & Development", "IBM", COURSERA + "O8F4ZROGJSH0"),
    ("What is Data Science?", "IBM", COURSERA + "SEV06F1TUCAD"),
    ("Introduction to Data Analysis Using Excel", "Rice University", COURSERA + "F8D1H6MGA98P"),
    ("Tools of the Trade: Linux and SQL", "Google", COURSERA + "AMUS1WDDC9HK"),
    ("Stay Ahead of the AI Curve", "Google", COURSERA + "85LVQWY4AHMF"),
    ("Learn the Basics of Cloud and Gen AI on AWS", "Dicoding & AWS", DICODING + "EYX4Q447JPDL"),
    ("Foundations of Cybersecurity", "Google", COURSERA + "NEX8JMGB7VC8"),
    ("Play It Safe: Manage Security Risks", "Google", COURSERA + "ILX81GZNA3PC"),
    ("Connect and Protect: Networks and Network Security", "Google", COURSERA + "KD1HL280OQ03"),
    ("Spec-Driven Development with Kiro", "Dicoding", DICODING + "N9ZONWNG8XG5"),
]

# ======================================================================
# PAGE + STYLE
# ======================================================================
st.set_page_config(page_title=f"{ME['name']} | Portfolio", page_icon="🧠", layout="wide")

st.markdown(
    """
<style>
  @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;600;700;800&display=swap');
  html, body, [class*="css"] { font-family: 'Plus Jakarta Sans', sans-serif; }
  .stApp { background: #0b1020; color: #e5e7eb; }
  .card { background: rgba(255,255,255,.04); border: 1px solid rgba(255,255,255,.09);
          border-radius: 14px; padding: 18px 20px; margin-bottom: 14px; }
  .card h4 { margin: 0 0 2px; color: #fff; font-size: 1.02rem; }
  .card .meta { color: #94a3b8; font-size: .82rem; margin-bottom: 8px; }
  .card .blurb { color: #cbd5e1; font-size: .88rem; margin-bottom: 6px; }
  .card ul { margin: 0 0 10px; padding-left: 18px; color: #cbd5e1; font-size: .87rem; line-height: 1.55; }
  .tag { display: inline-block; margin: 0 6px 6px 0; padding: 2px 9px; border-radius: 999px;
         background: rgba(56,189,248,.12); border: 1px solid rgba(56,189,248,.3); color: #7dd3fc; font-size: .74rem; }
  .lk a { color: #38bdf8; text-decoration: none; font-size: .84rem; font-weight: 600; margin-right: 14px; }
  .pill { display: inline-block; padding: 5px 14px; border-radius: 999px; font-size: .82rem; font-weight: 700;
          background: rgba(16,185,129,.12); border: 1px solid rgba(16,185,129,.3); color: #34d399; margin-bottom: 10px; }
  .avatar { width: 170px; height: 170px; border-radius: 50%; object-fit: cover;
            border: 3px solid #38bdf8; box-shadow: 0 0 28px rgba(56,189,248,.3); }
  .grad { background: linear-gradient(135deg,#3b82f6,#06b6d4,#8b5cf6); -webkit-background-clip: text;
          -webkit-text-fill-color: transparent; }
</style>
""",
    unsafe_allow_html=True,
)


def esc(text):
    return html.escape(str(text))


def card(title, meta="", blurb="", points=(), tags=(), links=()):
    parts = [f"<div class='card'><h4>{esc(title)}</h4>"]
    if meta:
        parts.append(f"<div class='meta'>{esc(meta)}</div>")
    if blurb:
        parts.append(f"<div class='blurb'>{esc(blurb)}</div>")
    if points:
        parts.append("<ul>" + "".join(f"<li>{esc(p)}</li>" for p in points) + "</ul>")
    if tags:
        parts.append("<div>" + "".join(f"<span class='tag'>{esc(t)}</span>" for t in tags) + "</div>")
    if links:
        parts.append(
            "<div class='lk'>"
            + "".join(f"<a href='{esc(u)}' target='_blank'>{esc(l)} ↗</a>" for l, u in links)
            + "</div>"
        )
    parts.append("</div>")
    st.markdown("".join(parts), unsafe_allow_html=True)


@st.cache_resource
def photo_b64():
    if not PHOTO.exists():
        return ""
    from PIL import Image

    img = Image.open(PHOTO).convert("RGB")
    img.thumbnail((360, 360))
    buf = io.BytesIO()
    img.save(buf, "JPEG", quality=88)
    return base64.b64encode(buf.getvalue()).decode()


# ======================================================================
# HERO
# ======================================================================
col_photo, col_text = st.columns([1, 4])
with col_photo:
    b64 = photo_b64()
    if b64:
        st.markdown(f"<img class='avatar' src='data:image/jpeg;base64,{b64}' alt='{esc(ME['name'])}'>", unsafe_allow_html=True)
with col_text:
    st.markdown(
        f"<div class='pill'>● {esc(ME['availability'])}</div>"
        f"<h1 style='margin:0 0 4px;font-weight:800;'>{esc(ME['name'])}</h1>"
        f"<div class='grad' style='font-size:1.15rem;font-weight:700;margin-bottom:8px;'>{esc(ME['headline'])}</div>"
        f"<div style='color:#94a3b8;font-size:.85rem;margin-bottom:10px;'>📍 {esc(ME['location'])}</div>"
        f"<div style='color:#cbd5e1;font-size:.93rem;line-height:1.6;max-width:62rem;'>{esc(ME['summary'])}</div>",
        unsafe_allow_html=True,
    )

btn_cols = st.columns(len(LINKS) + 2)
for col, (label, url) in zip(btn_cols, LINKS):
    col.link_button(label, url, use_container_width=True)
btn_cols[len(LINKS)].link_button("WhatsApp", ME["whatsapp"], use_container_width=True)
if CV_PDF.exists():
    btn_cols[len(LINKS) + 1].download_button(
        "Download CV (PDF)", CV_PDF.read_bytes(), file_name=CV_PDF.name, mime="application/pdf", use_container_width=True
    )

st.write("")
tab_about, tab_projects, tab_skills, tab_lab, tab_ai = st.tabs(
    ["About", "Projects", "Skills & Certifications", "ARC Lab", "Ask AI"]
)

# ======================================================================
# ABOUT
# ======================================================================
with tab_about:
    c1, c2 = st.columns(2)
    with c1:
        st.subheader("Work experience")
        for e in EXPERIENCE:
            card(e["title"], f"{e['org']} · {e['period']} · {e['place']}", points=e["points"])
    with c2:
        st.subheader("Education")
        for e in EDUCATION:
            card(e["title"], f"{e['org']} · {e['period']} · {e['place']}")
        st.subheader("Contact")
        card("Get in touch", f"{ME['email']} · {ME['phone']}", links=[("WhatsApp", ME["whatsapp"])] + LINKS[:3])

# ======================================================================
# PROJECTS
# ======================================================================
def render_projects(group):
    left, right = st.columns(2)
    for i, p in enumerate(x for x in PROJECTS if x["group"] == group):
        with (left if i % 2 == 0 else right):
            card(p["title"], p["period"], p["blurb"], p["points"], p["stack"], p["links"])


with tab_projects:
    st.subheader("Featured projects")
    render_projects("cv")
    st.subheader("Hacktiv8 bootcamp projects")
    render_projects("bootcamp")
    with st.expander("Other work"):
        for label, url in OTHER_WORK:
            st.markdown(f"- [{label}]({url})")

# ======================================================================
# SKILLS & CERTIFICATIONS
# ======================================================================
with tab_skills:
    st.subheader("Skills")
    for group, items in SKILLS.items():
        st.markdown(
            f"<div style='margin-bottom:6px;'><span style='display:inline-block;min-width:11rem;color:#94a3b8;"
            f"font-size:.85rem;font-weight:700;'>{esc(group)}</span>"
            + "".join(f"<span class='tag'>{esc(i)}</span>" for i in items)
            + "</div>",
            unsafe_allow_html=True,
        )
    st.subheader("Certifications")
    cl, cr = st.columns(2)
    for i, (title, issuer, url) in enumerate(CERTS):
        with (cl if i % 2 == 0 else cr):
            card(title, issuer, links=[("Verify", url)] if url else [])

# ======================================================================
# ARC LAB: demo kecil primitif ala DSL (bukan solver penuh)
# ======================================================================
ARC_CMAP = mcolors.ListedColormap(
    ["#000000", "#0074D9", "#FF4136", "#2ECC40", "#FFDC00", "#AAAAAA", "#F012BE", "#FF851B", "#7FDBFF", "#870C25"]
)
ARC_NORM = mcolors.BoundaryNorm(list(range(11)), 10)


def apply_gravity(g):
    out = np.zeros_like(g)
    for c in range(g.shape[1]):
        vals = g[:, c][g[:, c] != 0]
        if len(vals):
            out[g.shape[0] - len(vals):, c] = vals
    return out


def fill_enclosed_regions(g, color=3):
    h, w = g.shape
    outside = np.zeros_like(g, dtype=bool)
    queue = deque((r, c) for r in range(h) for c in range(w) if (r in (0, h - 1) or c in (0, w - 1)) and g[r, c] == 0)
    for r, c in queue:
        outside[r, c] = True
    while queue:
        r, c = queue.popleft()
        for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
            if 0 <= nr < h and 0 <= nc < w and g[nr, nc] == 0 and not outside[nr, nc]:
                outside[nr, nc] = True
                queue.append((nr, nc))
    out = g.copy()
    out[(g == 0) & ~outside] = color
    return out


def reflect_symmetry(g):
    out = g.copy()
    w = g.shape[1]
    for c in range(w // 2):
        out[:, w - 1 - c] = g[:, c]
    return out


def crop_max_object(g):
    rows, cols = np.nonzero(g)
    return g[rows.min(): rows.max() + 1, cols.min(): cols.max() + 1]


ARC_PRESETS = {
    "apply_gravity": (
        apply_gravity,
        np.array([[0, 2, 0, 0, 0, 1], [0, 0, 0, 0, 0, 0], [0, 2, 0, 4, 0, 0], [0, 0, 0, 0, 0, 1], [0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0]]),
        "Every colored cell falls to the bottom of its column.",
    ),
    "fill_enclosed_regions": (
        fill_enclosed_regions,
        np.array([[0, 0, 0, 0, 0, 0], [0, 2, 2, 2, 2, 0], [0, 2, 0, 0, 2, 0], [0, 2, 0, 0, 2, 0], [0, 2, 2, 2, 2, 0], [0, 0, 0, 0, 0, 0]]),
        "Flood-fill from the border; empty cells that the fill cannot reach are enclosed and get filled with green.",
    ),
    "reflect_symmetry": (
        reflect_symmetry,
        np.array([[1, 0, 0, 0, 0, 0], [1, 2, 0, 0, 0, 0], [1, 2, 4, 0, 0, 0], [1, 2, 0, 0, 0, 0], [1, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0]]),
        "The left half of the grid is mirrored onto the right half.",
    ),
    "crop_max_object": (
        crop_max_object,
        np.array([[0, 0, 0, 0, 0, 0, 0], [0, 0, 6, 6, 6, 0, 0], [0, 0, 6, 4, 6, 0, 0], [0, 0, 6, 6, 6, 0, 0], [0, 0, 0, 0, 0, 0, 0]]),
        "Crop the grid to the bounding box of the non-empty cells.",
    ),
}


def draw_grid(grid, title):
    fig, ax = plt.subplots(figsize=(3, 3))
    h, w = grid.shape
    ax.imshow(grid, cmap=ARC_CMAP, norm=ARC_NORM, interpolation="nearest")
    ax.set_xticks(np.arange(-0.5, w, 1), minor=True)
    ax.set_yticks(np.arange(-0.5, h, 1), minor=True)
    ax.grid(which="minor", color="#334155", linewidth=1.2)
    ax.tick_params(which="both", bottom=False, left=False, labelbottom=False, labelleft=False)
    ax.set_title(f"{title} ({h}x{w})", fontsize=10, color="#f8fafc")
    fig.patch.set_facecolor("#0b1020")
    fig.tight_layout()
    return fig


with tab_lab:
    st.subheader("ARC Lab")
    st.caption(
        "A small illustration of DSL-style grid primitives like those used in the ARC Prize research. "
        "It is a demo of the idea, not the full dual-system solver."
    )
    name = st.selectbox("DSL primitive", list(ARC_PRESETS))
    fn, grid_in, rule = ARC_PRESETS[name]
    start = time.perf_counter()
    grid_out = fn(grid_in)
    elapsed_ms = (time.perf_counter() - start) * 1000
    g1, g2 = st.columns(2)
    for col, g, title in ((g1, grid_in, "Input"), (g2, grid_out, "Output")):
        with col:
            fig = draw_grid(g, title)
            st.pyplot(fig)
            plt.close(fig)
    st.markdown(f"**Rule:** {rule}")
    st.caption(f"`{name}` ran in {elapsed_ms:.2f} ms.")
    st.markdown("[Full research repository ↗](https://github.com/AmanSegavo/arc-prize-2026-paper-track)")

# ======================================================================
# ASK AI (Gemini bila ada API key, jika tidak jawaban dari data di atas)
# ======================================================================
GEMINI_MODELS = ["gemini-3.6-flash", "gemini-3.5-flash-lite", "gemini-2.5-flash"]
SUGGESTIONS = [
    "Is Abdurrahman available for full-time work?",
    "What is the ARC Prize research about?",
    "What is his tech stack?",
    "Tell me about his work experience",
]


def _secret(name, default=None):
    try:
        if name in st.secrets:
            return st.secrets[name]
        if "gemini" in st.secrets and name in st.secrets["gemini"]:
            return st.secrets["gemini"][name]
    except Exception:
        pass
    return os.environ.get(name, default)


def profile_context():
    lines = [f"{ME['name']} ({ME['alias']}), {ME['headline']}, {ME['location']}. {ME['availability']}.", ME["summary"], "", "EXPERIENCE:"]
    for e in EXPERIENCE:
        lines.append(f"- {e['title']}, {e['org']} ({e['period']}): " + " ".join(e["points"]))
    lines += ["", "EDUCATION:"] + [f"- {e['title']}, {e['org']} ({e['period']})" for e in EDUCATION]
    lines += ["", "PROJECTS:"]
    for p in PROJECTS:
        lines.append(f"- {p['title']} {p['period']}: {p['blurb']} " + " ".join(p["points"]) + f" Stack: {', '.join(p['stack'])}.")
    lines += ["", "SKILLS:"] + [f"- {k}: {', '.join(v)}" for k, v in SKILLS.items()]
    lines += ["", "CERTIFICATIONS:"] + [f"- {t} ({i})" for t, i, _ in CERTS]
    lines += ["", f"CONTACT: {ME['email']}, {ME['phone']}"]
    return "\n".join(lines)


def ask_gemini(history):
    api_key = _secret("GEMINI_API_KEY")
    if not api_key:
        return None
    try:
        from google import genai
        from google.genai import types
    except ImportError:
        return None
    system = (
        f"You are the assistant on {ME['name']}'s portfolio. Answer briefly and politely, in the same language "
        "as the user. Use ONLY the CONTEXT below. If the answer is not in the context, say you don't know and "
        "suggest contacting Abdurrahman directly. Never invent experience, numbers or claims.\n\nCONTEXT:\n"
        + profile_context()
    )
    contents = []
    for m in history[-7:]:
        role = "user" if m["role"] == "user" else "model"
        if not contents and role != "user":
            continue
        contents.append(types.Content(role=role, parts=[types.Part(text=m["content"][:1500])]))
    client = genai.Client(api_key=api_key)
    custom = _secret("GEMINI_MODEL")
    for model in ([custom] if custom else []) + GEMINI_MODELS:
        try:
            resp = client.models.generate_content(
                model=model,
                contents=contents,
                config=types.GenerateContentConfig(system_instruction=system, temperature=0.3, max_output_tokens=700),
            )
            text = (resp.text or "").strip()
            if text:
                return text
        except Exception as exc:
            print("Gemini error:", model, repr(exc)[:300])
    return None


def fallback_answer(question):
    q = question.lower()
    contact = f"Contact: {ME['email']} · [WhatsApp]({ME['whatsapp']})"
    if any(w in q for w in ("available", "hire", "full-time", "full time", "remote", "kerja", "siap")):
        return f"{ME['availability']}. Based in {ME['location']}.\n\n{contact}"
    if any(w in q for w in ("skill", "stack", "tech", "keahlian")):
        return "\n".join(f"- **{k}:** {', '.join(v)}" for k, v in SKILLS.items())
    if any(w in q for w in ("cert", "sertifik")):
        return "\n".join(f"- {t} ({i})" for t, i, _ in CERTS)
    if any(w in q for w in ("experience", "work", "pengalaman", "jostru", "dzikro")):
        return "\n\n".join(f"**{e['title']}, {e['org']}** ({e['period']})\n" + "\n".join(f"- {p}" for p in e["points"]) for e in EXPERIENCE)
    words = [w for w in q.replace("?", " ").split() if len(w) > 3]
    for p in PROJECTS:
        haystack = (p["title"] + p["blurb"] + " ".join(p["stack"])).lower()
        if any(w in haystack for w in words):
            return f"**{p['title']}**\n\n{p['blurb']}\n\n" + "\n".join(f"- {x}" for x in p["points"])
    return f"{ME['summary']}\n\n{contact}"


def answer(question, history):
    if st.session_state.get("gemini_calls", 0) < 15:
        st.session_state.gemini_calls = st.session_state.get("gemini_calls", 0) + 1
        reply = ask_gemini(history)
        if reply:
            return reply
    return fallback_answer(question)


with tab_ai:
    st.subheader("Ask about Abdurrahman")
    st.caption("Answers come from the same data as this page and the CV. If something is not covered, please contact him directly.")
    cols = st.columns(len(SUGGESTIONS))
    quick = None
    for col, text in zip(cols, SUGGESTIONS):
        if col.button(text, use_container_width=True):
            quick = text
    history = st.session_state.setdefault(
        "chat", [{"role": "assistant", "content": "Hi! Ask me about projects, skills, experience or availability."}]
    )
    box = st.container()
    typed = st.chat_input("Ask about projects, skills or availability...")
    question = quick or typed
    if question:
        history.append({"role": "user", "content": question})
        with st.spinner("Thinking..."):
            history.append({"role": "assistant", "content": answer(question, history)})
    with box:
        for m in history:
            with st.chat_message(m["role"]):
                st.markdown(m["content"])

st.markdown(
    f"<div style='text-align:center;margin-top:36px;padding-top:16px;border-top:1px solid rgba(255,255,255,.08);"
    f"color:#64748b;font-size:.82rem;'>© 2026 {esc(ME['name'])} · {esc(ME['location'])} · {esc(ME['email'])}</div>",
    unsafe_allow_html=True,
)
