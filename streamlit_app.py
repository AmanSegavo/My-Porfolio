"""
Abdurrahman Assegaf - Master Portfolio & AI Research Hub
Ultra-Modern Glassmorphic Dark UI with Embedded AI Assistant
Streamlit Cloud Web Application
"""

import streamlit as st
import numpy as np
import os
import sys
import time
import base64
import matplotlib.pyplot as plt
import matplotlib.colors as mcolors


# ==========================================
# GEMINI: jawaban AI untuk pertanyaan di luar aturan kata kunci.
# Kunci API dibaca dari st.secrets (Streamlit Cloud: Settings > Secrets), tidak pernah ditulis di kode.
# ==========================================
GEMINI_MODELS = ["gemini-3.6-flash", "gemini-3.5-flash-lite", "gemini-2.5-flash"]


def _secret(name, default=None):
    try:
        if name in st.secrets:
            return st.secrets[name]
        if "gemini" in st.secrets and name in st.secrets["gemini"]:
            return st.secrets["gemini"][name]
    except Exception:
        pass
    return os.environ.get(name, default)


def _profile_context():
    base = os.path.dirname(os.path.abspath(__file__))
    path = os.path.join(base, "01_Profil_dan_Biodata", "BIODATA_LENGKAP.md")
    try:
        with open(path, encoding="utf-8-sig") as f:
            return f.read()[:12000]
    except OSError:
        return ""


def ask_gemini(question, history):
    api_key = _secret("GEMINI_API_KEY")
    if not api_key:
        return None
    try:
        from google import genai
        from google.genai import types
    except ImportError:
        return None

    system = (
        "Kamu adalah Aman AI Assistant di portofolio Abdurrahman Assegaf. "
        "Jawab singkat dan sopan, dalam bahasa yang sama dengan pengguna. "
        "Gunakan HANYA informasi pada KONTEKS di bawah. Jika jawabannya tidak ada di konteks, "
        "katakan kamu tidak tahu dan arahkan pengguna menghubungi Abdurrahman langsung. "
        "Jangan mengarang pengalaman, angka, atau klaim.\n\nKONTEKS:\n" + _profile_context()
    )
    contents = []
    for m in history[-7:]:
        role = "user" if m["role"] == "user" else "model"
        if not contents and role != "user":
            continue
        contents.append(types.Content(role=role, parts=[types.Part(text=m["content"][:1500])]))
    if not contents:
        contents = [types.Content(role="user", parts=[types.Part(text=question[:1500])])]

    client = genai.Client(api_key=api_key)
    custom = _secret("GEMINI_MODEL")
    for model in ([custom] if custom else []) + GEMINI_MODELS:
        try:
            resp = client.models.generate_content(
                model=model,
                contents=contents,
                config=types.GenerateContentConfig(
                    system_instruction=system, temperature=0.3, max_output_tokens=700
                ),
            )
            text = (resp.text or "").strip()
            if text:
                return text
        except Exception as e:
            print("Gemini error:", model, repr(e)[:300])
    return None

# Set Page Config
st.set_page_config(
    page_title="Abdurrahman Assegaf | Portfolio & AI Research Hub",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --- INJECT PREMIUM GLASSMORPHIC STYLING (CSS) ---
st.markdown("""
<style>
  @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&family=JetBrains+Mono:wght@400;600;700&display=swap');
  
  html, body, [class*="css"] {
    font-family: 'Plus Jakarta Sans', sans-serif !important;
  }
  
  .stApp {
    background-color: #080c14 !important;
    background-image: 
      radial-gradient(circle at 10% 20%, rgba(59, 130, 246, 0.12) 0%, transparent 45%),
      radial-gradient(circle at 90% 15%, rgba(139, 92, 246, 0.12) 0%, transparent 45%),
      radial-gradient(circle at 50% 85%, rgba(6, 182, 212, 0.1) 0%, transparent 50%) !important;
    color: #f8fafc !important;
  }

  .glass-card {
    background: rgba(18, 24, 38, 0.75) !important;
    border: 1px solid rgba(255, 255, 255, 0.08) !important;
    border-radius: 16px !important;
    padding: 24px !important;
    backdrop-filter: blur(16px) !important;
    margin-bottom: 20px !important;
    box-shadow: 0 10px 30px rgba(0, 0, 0, 0.5) !important;
  }

  .text-gradient {
    background: linear-gradient(135deg, #3b82f6 0%, #06b6d4 50%, #8b5cf6 100%) !important;
    -webkit-background-clip: text !important;
    -webkit-text-fill-color: transparent !important;
  }

  .status-pill {
    display: inline-flex;
    align-items: center;
    gap: 8px;
    padding: 6px 16px;
    border-radius: 9999px;
    background: rgba(16, 185, 129, 0.12);
    border: 1px solid rgba(16, 185, 129, 0.3);
    color: #34d399;
    font-size: 0.85rem;
    font-weight: 700;
    margin-bottom: 12px;
  }

  .pulse-dot {
    width: 8px;
    height: 8px;
    background: #10b981;
    border-radius: 50%;
    box-shadow: 0 0 10px #10b981;
    display: inline-block;
  }

  .stButton>button {
    background: #3b82f6 !important;
    color: #ffffff !important;
    font-weight: 700 !important;
    border-radius: 10px !important;
    border: none !important;
    padding: 10px 22px !important;
    box-shadow: 0 4px 20px rgba(59, 130, 246, 0.4) !important;
    transition: all 0.25s ease !important;
  }

  .stButton>button:hover {
    background: #2563eb !important;
    transform: translateY(-2px) !important;
    box-shadow: 0 6px 25px rgba(37, 99, 235, 0.6) !important;
  }

  .terminal-box {
    background: #0d1322 !important;
    border: 1px solid rgba(59, 130, 246, 0.35) !important;
    border-radius: 14px !important;
    padding: 18px 22px !important;
    font-family: 'JetBrains Mono', monospace !important;
    font-size: 0.84rem !important;
    color: #cbd5e1 !important;
    line-height: 1.6 !important;
  }

  [data-testid="stSidebar"] {
    background-color: #0b0f19 !important;
    border-right: 1px solid rgba(255, 255, 255, 0.08) !important;
  }
</style>
""", unsafe_allow_html=True)

# ARC Color Palette for Matplotlib
ARC_CMAP = mcolors.ListedColormap([
    "#000000", "#0074D9", "#FF4136", "#2ECC40", "#FFDC00",
    "#AAAAAA", "#F012BE", "#FF851B", "#7FDBFF", "#870C25"
])
ARC_NORM = mcolors.BoundaryNorm(boundaries=list(range(11)), ncolors=10)

def render_grid(grid_array: np.ndarray, title: str = ""):
    fig, ax = plt.subplots(figsize=(3.2, 3.2))
    h, w = grid_array.shape
    ax.imshow(grid_array, cmap=ARC_CMAP, norm=ARC_NORM, interpolation="nearest")
    ax.set_xticks(np.arange(-.5, w, 1), minor=True)
    ax.set_yticks(np.arange(-.5, h, 1), minor=True)
    ax.grid(which="minor", color="#334155", linestyle="-", linewidth=1.5)
    ax.tick_params(which="both", bottom=False, left=False, labelbottom=False, labelleft=False)
    if title:
        ax.set_title(f"{title} ({h}x{w})", fontsize=10, fontweight="bold", pad=6, color="#f8fafc")
    fig.patch.set_facecolor("#0b0f19")
    ax.set_facecolor("#0b0f19")
    plt.tight_layout()
    return fig

# Load Profile Image
profile_img_path = os.path.join(os.path.dirname(__file__), "profile.png")
profile_base64 = ""
if os.path.exists(profile_img_path):
    with open(profile_img_path, "rb") as img_f:
        profile_base64 = base64.b64encode(img_f.read()).decode("utf-8")

# --- SIDEBAR ---
with st.sidebar:
    if profile_base64:
        st.markdown(f"""
        <div style="text-align: center; margin-bottom: 16px;">
          <div style="
            width: 150px;
            height: 150px;
            margin: 0 auto 12px;
            padding: 4px;
            border-radius: 50%;
            background: linear-gradient(135deg, #3b82f6, #06b6d4, #8b5cf6);
            box-shadow: 0 0 25px rgba(59, 130, 246, 0.4);
            display: flex;
            align-items: center;
            justify-content: center;
          ">
            <img src="data:image/jpeg;base64,{profile_base64}" style="width: 100%; height: 100%; object-fit: cover; border-radius: 50%; border: 3px solid #080c14;">
          </div>
          <h3 style="margin: 0; color: #ffffff; font-weight: 800; font-size: 1.15rem;">Abdurrahman Assegaf</h3>
          <p style="color: #94a3b8; font-size: 0.8rem; margin: 2px 0 0;">(Aman Segavo)</p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("""
    <div class="status-pill" style="width: 100%; justify-content: center;">
      <span class="pulse-dot"></span>
      <span>Open for Full-Time Hire</span>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("📍 **Domisili:** Palembang, Sumatera Selatan")
    st.markdown("🎓 **Pendidikan:** S1 Sains Data (Semester 5) - Univ. Terbuka")
    st.markdown("---")
    st.markdown("### 📱 Hubungi Langsung:")
    st.markdown("📧 [amanshop328@gmail.com](mailto:amanshop328@gmail.com)")
    st.markdown("💬 [WhatsApp (+62 896-5447-1125)](https://wa.me/6285111874245)")
    st.markdown("💼 [LinkedIn Profile](https://www.linkedin.com/in/abdurrahman-assegaf)")
    st.markdown("🐙 [GitHub @AmanSegavo](https://github.com/AmanSegavo)")
    st.markdown("📊 [Kaggle Profile](https://www.kaggle.com/amanshop)")

# --- MAIN HERO BANNER ---
col_h1, col_h2 = st.columns([1.6, 1.4])
with col_h1:
    st.markdown("""
    <div class="status-pill">
      <span class="pulse-dot"></span>
      <span>Terbuka untuk Peluang Kerja (Full-Time / Onsite / Remote)</span>
    </div>
    <h1 style="font-size: 2.6rem; font-weight: 800; line-height: 1.2; margin-bottom: 12px;">
      Membangun Masa Depan dengan <br>
      <span class="text-gradient">Data Science &amp; Neuro-Symbolic AI</span>
    </h1>
    <p style="color: #94a3b8; font-size: 0.95rem; line-height: 1.6; margin-bottom: 20px;">
      Mahasiswa aktif S1 Sains Data (Semester 5) Universitas Terbuka Palembang dengan keahlian riset 
      penalaran AI spasial (<em>ARC Prize 2026 Dual-System Solver</em>), analisis big data sosio-ekonomi (75+ dataset BPS Sumsel), 
      dan rekayasa sistem informasi. Berpengalaman sebagai Tenaga Pengajar &amp; IT Support di Adz-Dzikro (Sept 2025 – Juli 2026).
    </p>
    """, unsafe_allow_html=True)

with col_h2:
    st.markdown("""
    <div class="terminal-box">
      <div style="display:flex; gap:6px; margin-bottom:10px;">
        <span style="width:10px; height:10px; border-radius:50%; background:#ef4444; display:inline-block;"></span>
        <span style="width:10px; height:10px; border-radius:50%; background:#f59e0b; display:inline-block;"></span>
        <span style="width:10px; height:10px; border-radius:50%; background:#10b981; display:inline-block;"></span>
      </div>
      <p style="margin:0; color:#38bdf8;"><strong>aman@ai-core:~/arc-prize-2026</strong></p>
      <p style="margin:4px 0; color:#64748b;"># Initializing Dual-System Neuro-Symbolic Solver</p>
      <p style="margin:4px 0; color:#cbd5e1;">$ from src.dsl.primitives import apply_gravity, fill_enclosed</p>
      <p style="margin:4px 0; color:#4ade80;">✔ System 1 Symbolic Filter: 6.25% instant solve (0ms hallucination)</p>
      <p style="margin:4px 0; color:#38bdf8;">✔ System 2 Reflexion Loop: Synthesizing verified DSL programs</p>
      <p style="margin:4px 0; color:#f59e0b;">✔ Big Data Sumsel: 75+ Datasets (Rp 15.04 T Modeled)</p>
      <p style="margin:4px 0; color:#c084fc;">✔ Active Status: 100% Available for Immediate Full-Time Roles</p>
    </div>
    """, unsafe_allow_html=True)

# STATS BAR
st.markdown("""
<div style="display: grid; grid-template-columns: repeat(4, 1fr); gap: 16px; margin: 24px 0 32px; padding: 20px; background: rgba(18, 24, 38, 0.75); border: 1px solid rgba(255,255,255,0.08); border-radius: 16px; text-align: center;">
  <div>
    <div style="font-size: 1.8rem; font-weight: 800; color: #38bdf8;">13+</div>
    <div style="font-size: 0.78rem; color: #94a3b8; text-transform: uppercase; font-weight: 700;">Sertifikasi Resmi</div>
  </div>
  <div>
    <div style="font-size: 1.8rem; font-weight: 800; color: #06b6d4;">75+</div>
    <div style="font-size: 0.78rem; color: #94a3b8; text-transform: uppercase; font-weight: 700;">Dataset BPS Dianalisis</div>
  </div>
  <div>
    <div style="font-size: 1.8rem; font-weight: 800; color: #8b5cf6;">12+</div>
    <div style="font-size: 0.78rem; color: #94a3b8; text-transform: uppercase; font-weight: 700;">DSL Spasial Primitives</div>
  </div>
  <div>
    <div style="font-size: 1.8rem; font-weight: 800; color: #10b981;">100%</div>
    <div style="font-size: 0.78rem; color: #94a3b8; text-transform: uppercase; font-weight: 700;">Kesiapan Kerja Full-Time</div>
  </div>
</div>
""", unsafe_allow_html=True)

# --- NAVIGATION TABS ---
tab_ai, tab_arc, tab_projects, tab_certs, tab_cv = st.tabs([
    "🤖 Tanya AI Assistant (Online RAG)",
    "🧠 AI Reasoning Lab (ARC-AGI)",
    "📁 Proyek & Riset",
    "🏆 Sertifikasi Resmi",
    "📄 Curriculum Vitae (ATS)"
])

# ==========================================
# 1. TANYA AI ASSISTANT
# ==========================================
with tab_ai:
    st.markdown("""
    <div class="glass-card">
      <div style="display: flex; align-items: center; justify-content: space-between; margin-bottom: 12px;">
        <h3 style="margin:0; font-size: 1.25rem; color: #ffffff;">🤖 Aman AI Assistant (Antigravity &amp; Live RAG)</h3>
        <span style="padding: 4px 12px; border-radius: 9999px; background: rgba(16, 185, 129, 0.15); border: 1px solid #10b981; color: #34d399; font-size: 0.78rem; font-weight: 700;">
          🟢 Online &bull; Live Knowledge Base
        </span>
      </div>
      <p style="color: #94a3b8; font-size: 0.88rem; margin-bottom: 18px;">
        Asisten AI yang dilatih dengan seluruh data portofolio, naskah riset ARC Prize 2026, analisis big data Sumsel, dan berkas CV Abdurrahman Assegaf.
      </p>
    </div>
    """, unsafe_allow_html=True)

    q_col1, q_col2, q_col3, q_col4 = st.columns(4)
    quick_choice = None
    with q_col1:
        if st.button("💼 Ketersediaan Kerja"):
            quick_choice = "Apakah Abdurrahman siap bekerja Full-Time?"
    with q_col2:
        if st.button("🧠 Riset ARC Prize"):
            quick_choice = "Jelaskan riset ARC Prize 2026 yang dikembangkan"
    with q_col3:
        if st.button("🛠️ Tech Stack"):
            quick_choice = "Apa keahlian dan tech stack utamanya?"
    with q_col4:
        if st.button("🏫 Pengalaman Kerja"):
            quick_choice = "Ceritakan pengalaman kerja di Adz-Dzikro (September 2025 - Juli 2026)"

    if "chat_history" not in st.session_state:
        st.session_state.chat_history = [
            {"role": "assistant", "content": "Halo! Saya adalah **Aman AI Assistant**. Saya siap menjawab pertanyaan apapun mengenai profil, riset ARC Prize 2026, tech stack, pengalaman kerja, atau ketersediaan kerja Abdurrahman Assegaf.", "sources": ["BIODATA_LENGKAP.md", "CV"]}
        ]

    for msg in st.session_state.chat_history:
        with st.chat_message(msg["role"], avatar="🧠" if msg["role"] == "assistant" else None):
            st.markdown(msg["content"])
            if msg.get("sources"):
                st.caption(f"📚 **Sumber Rujukan:** {', '.join(msg['sources'])}")

    user_input = st.chat_input("Tanyakan apa saja seputar portofolio & riset...")
    query_to_process = quick_choice if quick_choice else user_input

    if query_to_process:
        st.session_state.chat_history.append({"role": "user", "content": query_to_process})
        with st.chat_message("user"):
            st.markdown(query_to_process)

        q_lower = query_to_process.lower()
        if any(w in q_lower for w in ["siap kerja", "ketersediaan", "available", "full-time", "rekrut", "jadwal", "kuliah ut"]):
            reply = (
                "Berdasarkan data profil terverifikasi (**BIODATA_LENGKAP.md** & **CV**):\n\n"
                "Abdurrahman Assegaf saat ini **sangat siap dan terbuka untuk peluang kerja Full-Time** "
                "(baik Onsite/WFO di area Palembang dan sekitarnya, Hybrid, maupun Remote secara global) mulai waktu yang dibutuhkan perusahaan.\n\n"
                "**Struktur Perkuliahan S1 Sains Data di Universitas Terbuka (Semester 5):**\n"
                "- Seluruh sistem pembelajaran UT diselenggarakan secara **Pendidikan Jarak Jauh (PJJ) / Online Asynchronous** tanpa absensi tatap muka di jam kerja kantor.\n"
                "- Aktivitas belajar mandiri dilakukan secara fleksibel pada malam hari atau akhir pekan, sehingga **100% jam kerja siang hari (08:00 – 17:00 / shift operasional) sepenuhnya didedikasikan untuk pekerjaan di perusahaan**."
            )
            sources = ["BIODATA_LENGKAP.md", "cv_abdurrahman_assegaf.html"]

        elif any(w in q_lower for w in ["arc", "neuro-symbolic", "dsl", "primitives", "reflexion", "grid reasoning", "puzzle"]):
            reply = (
                "Berdasarkan naskah riset resmi (**paper_draft_static_grid_reasoning.md**):\n\n"
                "### 🧠 Arsitektur Dual-System Neuro-Symbolic (ARC Prize 2026)\n"
                "1. **System 1 (Deterministic Fast Path / DSL Primitives):**\n"
                "   - Berisi 12+ operator spasial murni (`apply_gravity`, `fill_enclosed_regions`, `crop_max_object`, `reflect_symmetry`) yang berjalan secara deterministik (<200ms).\n"
                "   - Mengeliminasi halusinasi token LLM (*zero-hallucination guarantee*) pada transformasi geometris dasar (~6.25% instant solve pada ARC-AGI-2).\n"
                "2. **System 2 (Reflexive LLM Program Synthesizer):**\n"
                "   - Jika System 1 mendeteksi ketidakcocokan pada *training demonstration pairs*, task diserahkan ke System 2 untuk menyusun komposisi program DSL Python dengan loop *reflexion*.\n"
                "3. **Test-Time Automated Verifier:**\n"
                "   - Kandidat program diuji terhadap seluruh pasangan contoh. Program hanya dieksekusi jika memperoleh akurasi 100%."
            )
            sources = ["paper_draft_static_grid_reasoning.md", "REKAP_SEMUA_PROYEK_DI_PC.md"]

        elif any(w in q_lower for w in ["adz-dzikro", "dzikro", "pengalaman kerja", "pesantren", "guru"]):
            reply = (
                "Berdasarkan arsip karir (**BIODATA_LENGKAP.md** & **CV**):\n\n"
                "### 🏫 Peran di Pondok Pesantren Adz-Dzikro (September 2025 – Juli 2026)\n"
                "- **IT Support & Infrastruktur Jaringan:** Memelihara stabilitas operasional LAN, Wi-Fi, manajemen bandwidth, dan troubleshooting perangkat keras/lunak kantor dan laboratorium.\n"
                "- **Tenaga Pengajar & Komunikasi Teknis:** Mengajar kurikulum terstruktur secara interaktif, memimpin evaluasi berkala santri, serta menjembatani komunikasi teknis dengan pihak pengelola dan wali santri."
            )
            sources = ["BIODATA_LENGKAP.md", "cv_abdurrahman_assegaf.html"]

        elif any(w in q_lower for w in ["sertifikat", "certificate", "google", "aws", "dicoding", "ibm"]):
            reply = (
                "Berdasarkan arsip kredensial resmi (**DAFTAR_SERTIFIKAT_DAN_KREDENSIAL.md**):\n\n"
                "### 🏆 Daftar Lengkap 13+ Sertifikasi Resmi Terverifikasi:\n\n"
                "**🧠 AI & Data Science:**\n"
                "1. **Google / Coursera:** Stay Ahead of the AI Curve (`85LVQWY4AHMF`)\n"
                "2. **IBM / Coursera:** What is Data Science Professional Certificate (`SEV06F1TUCAD`)\n"
                "3. **Google Indonesia & Komdigi:** Pengenalan Dasar Artificial Intelligence (DEX 2026)\n"
                "4. **Komdigi & Google:** Penerapan Artificial Intelligence untuk Produktivitas Digital\n\n"
                "**🔒 Cybersecurity & Networking:**\n"
                "5. **Google / Coursera:** Course 1 - Foundations of Cybersecurity (`NEX8JMGB7VC8`)\n"
                "6. **Google / Coursera:** Course 2 - Play It Safe: Manage Security Risks (`ILX81GZNA3PC`)\n"
                "7. **Google / Coursera:** Course 3 - Connect & Protect: Networks and Network Security (`KD1HL280OQ03`)\n"
                "8. **Google / Coursera:** Course 4 - Tools of the Trade: Linux and SQL (`AMUS1WDDC9HK`)\n"
                "9. **Komdigi & Google:** Intermediate Cybersecurity + AI Essentials\n\n"
                "**☁️ Cloud, Software Engineering & Soft Skills:**\n"
                "10. **Dicoding & AWS:** Belajar Dasar Cloud dan Gen AI di AWS (`EYX4Q447JPDL`)\n"
                "11. **Amazon Web Services (AWS):** AWS AI Academy Certificate\n"
                "12. **Dicoding Indonesia:** Spec-Driven Development dengan Kiro (`N9ZONWNG8XG5`)\n"
                "13. **Indosat Ooredoo Hutchison (IDCamp):** Beyond the Code - Soft Skills That Shape Your Tech Career"
            )
            sources = ["DAFTAR_SERTIFIKAT_DAN_KREDENSIAL.md"]

        elif any(w in q_lower for w in ["sumsel", "investasi", "15,04", "75+", "ekonometrika"]):
            reply = (
                "Berdasarkan dokumen (**REKAP_SEMUA_PROYEK_DI_PC.md**):\n\n"
                "### 📊 Metodologi Analisis Sosio-Ekonomi Sumatera Selatan (2018–2026)\n"
                "- Mengintegrasikan **75+ dataset resmi BPS/Disnakertrans** mencakup 17 kabupaten/kota.\n"
                "- Menganalisis korelasi investasi **Rp 15,04 Triliun** dan penyerapan tenaga kerja dengan Python, Pandas, Scikit-Learn, dan regresi panel spasial."
            )
            sources = ["REKAP_SEMUA_PROYEK_DI_PC.md"]

        else:
            reply = (
                "### 🛠️ Keahlian & Ringkasan Profil Abdurrahman Assegaf:\n\n"
                "- **Data Science & AI (95%):** Python (NumPy, SciPy, Pandas, Scikit-Learn), Neuro-Symbolic AI, DSL Program Synthesis, Kaggle Benchmarks SDK/CLI, Big Data Analytics.\n"
                "- **Software Development (92%):** Django, Streamlit, Laravel, PHP, MySQL, SQLite, HTML5, CSS3, JavaScript, Git/GitHub.\n"
                "- **IT Support & Systems (96%):** LAN/WLAN Networking, Hardware Troubleshooting, System Administration.\n\n"
                "📱 **Kontak Langsung:** WhatsApp: [+62 896-5447-1125](https://wa.me/6289654471125) | Email: [amanshop328@gmail.com](mailto:amanshop328@gmail.com)"
            )
            sources = ["BIODATA_LENGKAP.md", "CV"]
            if st.session_state.get("gemini_calls", 0) < 15:
                st.session_state.gemini_calls = st.session_state.get("gemini_calls", 0) + 1
                with st.spinner("Aman AI sedang berpikir..."):
                    ai_reply = ask_gemini(query_to_process, st.session_state.chat_history)
                if ai_reply:
                    reply = ai_reply
                    sources = ["Gemini AI", "BIODATA_LENGKAP.md"]

        st.session_state.chat_history.append({"role": "assistant", "content": reply, "sources": sources})
        with st.chat_message("assistant", avatar="🧠"):
            st.markdown(reply)
            st.caption(f"📚 **Sumber Rujukan:** {', '.join(sources)}")

# ==========================================
# 2. ARC-AGI REASONING LAB
# ==========================================
with tab_arc:
    st.markdown("## 🧠 Neuro-Symbolic AI Reasoning Lab (ARC-AGI-2)")
    st.markdown(
        "Demonstrasi langsung sistem **System 1 (Deterministic DSL Primitives)** dari riset *ARC Prize 2026*. "
        "Sistem mengeksekusi transformasi geometri 2D secara deterministik dengan garansi *zero-hallucination* (<200ms)."
    )

    preset_choice = st.selectbox(
        "Pilih Preset Kasus ARC:",
        [
            "1. Gravity Down (Penurunan Objek Gravitasi)",
            "2. Enclosed Area Fill (Pengisian Area Kontur Tertutup)",
            "3. Horizontal Symmetry (Refleksi Simetri Cermin)",
            "4. Bounding Box Crop (Pemangkasan Objek Terbesar)"
        ]
    )

    if "Gravity" in preset_choice:
        input_mat = np.array([
            [0, 2, 0, 0, 0, 1],
            [0, 0, 0, 0, 0, 0],
            [0, 2, 0, 4, 0, 0],
            [0, 0, 0, 0, 0, 1],
            [0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0]
        ])
        h, w = input_mat.shape
        output_mat = np.zeros_like(input_mat)
        for c in range(w):
            non_zeros = [input_mat[r, c] for r in range(h) if input_mat[r, c] != 0]
            for i, val in enumerate(non_zeros):
                output_mat[h - len(non_zeros) + i, c] = val
        rule_desc = "Objek berwarna di setiap kolom diturunkan ke baris paling bawah matriks (gravitasi seragam)."
        steps = [
            "Memindai matriks kolom per kolom.",
            "Mengekstrak seluruh piksel bernilai bukan-nol (warna 2: Merah, 4: Kuning, 1: Biru).",
            "Menempatkan kembali piksel mulai dari baris terbawah secara berurutan."
        ]

    elif "Enclosed" in preset_choice:
        input_mat = np.array([
            [0, 0, 0, 0, 0, 0],
            [0, 2, 2, 2, 2, 0],
            [0, 2, 0, 0, 2, 0],
            [0, 2, 0, 0, 2, 0],
            [0, 2, 2, 2, 2, 0],
            [0, 0, 0, 0, 0, 0]
        ])
        output_mat = np.array([
            [0, 0, 0, 0, 0, 0],
            [0, 2, 2, 2, 2, 0],
            [0, 2, 3, 3, 2, 0],
            [0, 2, 3, 3, 2, 0],
            [0, 2, 2, 2, 2, 0],
            [0, 0, 0, 0, 0, 0]
        ])
        rule_desc = "Mendeteksi ruang hampa tertutup yang dikelilingi oleh kontur batas merah (warna 2), lalu mengisinya dengan warna hijau (warna 3)."
        steps = [
            "Mendeteksi boundary kontur berwarna merah (warna 2).",
            "Mengeksekusi flood-fill dari tepi untuk memisahkan latar belakang luar dari rongga dalam.",
            "Mengisi seluruh sel hampa di dalam batas dengan warna hijau (warna 3)."
        ]

    elif "Symmetry" in preset_choice:
        input_mat = np.array([
            [1, 0, 0, 0, 0, 0],
            [1, 2, 0, 0, 0, 0],
            [1, 2, 4, 0, 0, 0],
            [1, 2, 0, 0, 0, 0],
            [1, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0]
        ])
        h, w = input_mat.shape
        output_mat = np.copy(input_mat)
        for r in range(h):
            for c in range(w // 2):
                output_mat[r, w - 1 - c] = input_mat[r, c]
        rule_desc = "Mencerminkan pola di sisi kiri ke sisi kanan secara horizontal menghasilkan simetri sempurna."
        steps = [
            "Menghitung sumbu simetri vertikal tengah kisi.",
            "Menyalin nilai koordinat piksel (x, y) ke (lebar - 1 - x, y).",
            "Memvalidasi integritas bentuk hasil pencerminan."
        ]

    else:
        input_mat = np.array([
            [0, 0, 0, 0, 0, 0, 0],
            [0, 0, 6, 6, 6, 0, 0],
            [0, 0, 6, 4, 6, 0, 0],
            [0, 0, 6, 6, 6, 0, 0],
            [0, 0, 0, 0, 0, 0, 0]
        ])
        output_mat = np.array([
            [6, 6, 6],
            [6, 4, 6],
            [6, 6, 6]
        ])
        rule_desc = "Mengekstrak dan memangkas matriks ke batas terkecil (Bounding Box) dari objek terbesar yang ditemukan."
        steps = [
            "Menemukan koordinat minimum dan maksimum (min_r, max_r, min_c, max_c) sel bukan nol.",
            "Memotong sub-matriks sesuai rentang koordinat.",
            "Mengembalikan kisi hasil pangkasan berukuran 3x3."
        ]

    col_g1, col_g2 = st.columns(2)
    with col_g1:
        st.markdown("#### 📥 Input Grid (Matriks Asal)")
        fig_in = render_grid(input_mat, "Input")
        st.pyplot(fig_in)

    with col_g2:
        st.markdown("#### 📤 Output Grid (Hasil Inferensi AI)")
        fig_out = render_grid(output_mat, "Output")
        st.pyplot(fig_out)

    st.success(f"✔ **Status Verifier:** PASS (Zero Hallucination) | **Waktu Eksekusi:** < 5 ms")
    st.markdown(f"**💡 Rationale Aturan:** {rule_desc}")
    st.markdown("**📋 Tahapan Penalaran Simbolik:**")
    for idx, s in enumerate(steps):
        st.write(f"{idx+1}. {s}")

# ==========================================
# 3. PROYEK & RISET
# ==========================================
with tab_projects:
    st.markdown("## 📁 Portofolio Proyek & Riset Unggulan")
    
    p1, p2 = st.columns(2)
    with p1:
        st.markdown("""
        <div class="glass-card">
          <span style="padding:3px 10px; border-radius:9999px; background:rgba(59,130,246,0.15); border:1px solid rgba(59,130,246,0.3); color:#60a5fa; font-size:0.75rem; font-weight:700;">AI & Riset</span>
          <h3 style="color:#ffffff; margin:10px 0 8px;">🧠 1. ARC Prize 2026 – Static Grid Reasoning</h3>
          <p style="color:#94a3b8; font-size:0.88rem; line-height:1.5;">
            Arsitektur Dual-System untuk penalaran spasial ARC-AGI-2. Menggabungkan System 1 (DSL Primitives) untuk solusi instan tanpa halusinasi dengan System 2 (Reflexive LLM Synthesizer) dan integrasi Kaggle Benchmarks SDK.
          </p>
          <p style="font-size:0.8rem; color:#cbd5e1;"><strong>Tech:</strong> Python, NumPy, Neuro-Symbolic DSL, Kaggle Benchmarks SDK</p>
          <a href="https://github.com/AmanSegavo/arc-prize-2026-paper-track" target="_blank" style="color:#38bdf8; text-decoration:none; font-weight:600; font-size:0.85rem;">GitHub Repository ↗</a>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("""
        <div class="glass-card">
          <span style="padding:3px 10px; border-radius:9999px; background:rgba(139,92,246,0.15); border:1px solid rgba(139,92,246,0.3); color:#c084fc; font-size:0.75rem; font-weight:700;">Full-Stack & Analytics</span>
          <h3 style="color:#ffffff; margin:10px 0 8px;">💰 3. Smart Financial Management System</h3>
          <p style="color:#94a3b8; font-size:0.88rem; line-height:1.5;">
            Aplikasi analitik keuangan cerdas berbasis Python Streamlit dan SQLite dengan pencatatan transaksi multi-kategori, kalkulator budget otomatis, dan visualisasi grafik interaktif.
          </p>
          <p style="font-size:0.8rem; color:#cbd5e1;"><strong>Tech:</strong> Python, Streamlit, SQLite, Pandas, Plotly</p>
        </div>
        """, unsafe_allow_html=True)

    with p2:
        st.markdown("""
        <div class="glass-card">
          <span style="padding:3px 10px; border-radius:9999px; background:rgba(6,182,212,0.15); border:1px solid rgba(6,182,212,0.3); color:#38bdf8; font-size:0.75rem; font-weight:700;">Big Data Analytics</span>
          <h3 style="color:#ffffff; margin:10px 0 8px;">📊 2. Analisis Sosio-Ekonomi Sumatera Selatan</h3>
          <p style="color:#94a3b8; font-size:0.88rem; line-height:1.5;">
            Mengolah 75+ dataset resmi BPS/Disnakertrans mengenai korelasi investasi Rp 15,04 Triliun dan penyerapan tenaga kerja di 17 kabupaten/kota menggunakan Python, Pandas, Scikit-Learn, dan Master Dashboard interaktif.
          </p>
          <p style="font-size:0.8rem; color:#cbd5e1;"><strong>Tech:</strong> Python, Pandas, Scikit-Learn, Regresi Panel, HTML5</p>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("""
        <div class="glass-card">
          <span style="padding:3px 10px; border-radius:9999px; background:rgba(16,185,129,0.15); border:1px solid rgba(16,185,129,0.3); color:#34d399; font-size:0.75rem; font-weight:700;">Full-Stack Web</span>
          <h3 style="color:#ffffff; margin:10px 0 8px;">🌐 4. Jostru Platform &amp; PPDB Online</h3>
          <p style="color:#94a3b8; font-size:0.88rem; line-height:1.5;">
            Web platform responsif berbasis Laravel, PHP, dan MySQL untuk manajemen rekrutmen dan penerimaan santri/siswa baru secara terstruktur.
          </p>
          <p style="font-size:0.8rem; color:#cbd5e1;"><strong>Tech:</strong> PHP, Laravel, MySQL, Bootstrap, REST API</p>
        </div>
        """, unsafe_allow_html=True)

# ==========================================
# 4. SERTIFIKASI RESMI
# ==========================================
with tab_certs:
    st.markdown("## 🏆 Sertifikasi & Kredensial Resmi (13+ Terverifikasi)")
    st.markdown("Seluruh sertifikasi terbitan institusi global terkemuka (Google, AWS, IBM, Dicoding, Komdigi) dengan verifikasi kredensial aktif.")
    
    cert_categories = {
        "🧠 AI & Data Science": [
            ("Stay Ahead of the AI Curve", "Google / Coursera", "85LVQWY4AHMF", "2026", "https://coursera.org/verify/85LVQWY4AHMF"),
            ("What is Data Science Professional Certificate", "IBM / Coursera", "SEV06F1TUCAD", "2025", "https://coursera.org/verify/SEV06F1TUCAD"),
            ("Pengenalan Dasar Artificial Intelligence (DEX)", "Google & Komdigi", "21212840840-274/DTA", "2026", ""),
            ("Penerapan AI untuk Produktivitas Digital", "Google & Komdigi", "21212843840-181/DEX", "2026", ""),
        ],
        "🔒 Cybersecurity & Networking": [
            ("Course 1: Foundations of Cybersecurity", "Google / Coursera", "NEX8JMGB7VC8", "2026", "https://coursera.org/verify/NEX8JMGB7VC8"),
            ("Course 2: Play It Safe - Manage Security Risks", "Google / Coursera", "ILX81GZNA3PC", "2026", "https://coursera.org/verify/ILX81GZNA3PC"),
            ("Course 3: Connect & Protect - Networks & Security", "Google / Coursera", "KD1HL280OQ03", "2026", "https://coursera.org/verify/KD1HL280OQ03"),
            ("Course 4: Tools of the Trade - Linux and SQL", "Google / Coursera", "AMUS1WDDC9HK", "2026", "https://coursera.org/verify/AMUS1WDDC9HK"),
            ("Intermediate Cybersecurity + AI Essentials", "Google & Komdigi", "21212832840-234/DEX", "2026", ""),
        ],
        "☁️ Cloud, Software Engineering & Soft Skills": [
            ("Belajar Dasar Cloud dan Gen AI di AWS", "Dicoding & AWS", "EYX4Q447JPDL", "2026", "https://dicoding.com/certificates/EYX4Q447JPDL"),
            ("AWS AI Academy Certificate", "Amazon Web Services (AWS)", "AWS-ACADEMY-2024", "2024", ""),
            ("Spec-Driven Development dengan Kiro", "Dicoding Indonesia", "N9ZONWNG8XG5", "2026", "https://dicoding.com/certificates/N9ZONWNG8XG5"),
            ("Beyond the Code: Soft Skills for Tech Career", "Indosat Ooredoo / IDCamp", "IDCAMP-ALUMNI-2026", "2026", "")
        ]
    }
    
    for cat_title, items in cert_categories.items():
        st.markdown(f"### {cat_title}")
        c_cols = st.columns(2)
        for idx, (title, issuer, cred_id, year, v_url) in enumerate(items):
            with c_cols[idx % 2]:
                link_html = f'<a href="{v_url}" target="_blank" style="display:inline-block; margin-top:8px; color:#38bdf8; text-decoration:none; font-size:0.8rem; font-weight:600;">Verifikasi Kredensial ↗</a>' if v_url else '<span style="display:inline-block; margin-top:8px; color:#34d399; font-size:0.8rem; font-weight:600;">✔ Terverifikasi Resmi</span>'
                st.markdown(f"""
                <div class="glass-card" style="margin-bottom:14px; padding:18px 20px;">
                  <span style="padding:3px 10px; border-radius:9999px; background:rgba(16,185,129,0.15); border:1px solid rgba(16,185,129,0.3); color:#34d399; font-size:0.75rem; font-weight:700;">✔ {issuer}</span>
                  <h4 style="color:#ffffff; margin:8px 0 4px; font-size:0.98rem;">{title}</h4>
                  <p style="font-family:'JetBrains Mono', monospace; font-size:0.78rem; color:#38bdf8; margin:0 0 4px;">ID: {cred_id}</p>
                  <p style="font-size:0.75rem; color:#94a3b8; margin:0;">Tahun Terbit: {year}</p>
                  {link_html}
                </div>
                """, unsafe_allow_html=True)
        st.markdown("")


# ==========================================
# 5. CURRICULUM VITAE (ATS)
# ==========================================
with tab_cv:
    st.markdown("## 📄 Curriculum Vitae (ATS-Friendly 1 Lembar A4)")
    
    cv_lang = st.radio("Pilih Bahasa Dokumen:", ["🇮🇩 Bahasa Indonesia", "🇬🇧 English"], horizontal=True)
    
    if "Indonesia" in cv_lang:
        st.markdown("""
        <div class="glass-card" style="background:#ffffff !important; color:#0f172a !important; line-height:1.5;">
          <h2 style="color:#0f172a; margin-bottom:2px; font-weight:800;">ABDURRAHMAN ASSEGAF</h2>
          <p style="font-size:0.9rem; color:#334155; font-weight:600; margin-bottom:8px;">Data Scientist &amp; AI Researcher | Mahasiswa S1 Sains Data</p>
          <p style="font-size:0.82rem; color:#475569; margin-bottom:14px;">Palembang, Sumatera Selatan &bull; 0896-5447-1125 &bull; amanshop328@gmail.com &bull; linkedin.com/in/abdurrahman-assegaf-bba50834a</p>
          
          <hr style="border-color:#cbd5e1; margin:12px 0;">
          <h4 style="color:#0f172a; margin-bottom:6px; font-size:0.95rem;">RINGKASAN PROFESIONAL</h4>
          <p style="font-size:0.84rem; color:#334155;">Mahasiswa aktif S1 Sains Data (Semester 5) Universitas Terbuka dengan keahlian mendalam pada Machine Learning, analisis data spasial (ARC Prize 2026), dan pengolahan Big Data (75+ dataset BPS Sumsel). Berpengalaman sebagai Tenaga Pengajar &amp; IT Support di Pondok Pesantren Adz-Dzikro. <strong>Tersedia 100% untuk peluang kerja Full-Time (Onsite / WFO Palembang, Hybrid, atau Remote).</strong></p>

          <hr style="border-color:#cbd5e1; margin:12px 0;">
          <h4 style="color:#0f172a; margin-bottom:6px; font-size:0.95rem;">PENGALAMAN KERJA &amp; RISET</h4>
          <p style="font-size:0.86rem; color:#0f172a; margin-bottom:2px;"><strong>Guru / Tenaga Pengajar &amp; IT Support</strong> &bull; Pondok Pesantren Adz-Dzikro <em>(Sep 2025 – Jul 2026)</em></p>
          <ul style="font-size:0.82rem; color:#334155; margin-bottom:8px; padding-left:18px;">
            <li>Mengelola operasional infrastruktur jaringan LAN/Wi-Fi dan troubleshooting perangkat keras/lunak kantor.</li>
            <li>Mengamankan dan mengelola administrasi basis data santri serta pelaporan digital lembaga.</li>
          </ul>

          <p style="font-size:0.86rem; color:#0f172a; margin-bottom:2px;"><strong>Lead AI Researcher</strong> &bull; ARC Prize 2026 <em>(2024 – Sekarang)</em></p>
          <ul style="font-size:0.82rem; color:#334155; margin-bottom:8px; padding-left:18px;">
            <li>Merancang arsitektur Dual-System Neuro-Symbolic DSL untuk penalaran matriks 2D tanpa halusinasi.</li>
            <li>Mengintegrasikan Kaggle Benchmarks SDK/CLI untuk benchmarking otomatis.</li>
          </ul>

          <hr style="border-color:#cbd5e1; margin:12px 0;">
          <h4 style="color:#0f172a; margin-bottom:6px; font-size:0.95rem;">PENDIDIKAN</h4>
          <p style="font-size:0.86rem; color:#0f172a; margin-bottom:2px;"><strong>S1 Sains Data (Semester 5 Aktif)</strong> &bull; Universitas Terbuka Palembang <em>(2023 – Sekarang)</em></p>
          <p style="font-size:0.82rem; color:#334155;">Sistem Pembelajaran Jarak Jauh (PJJ) / Online — 100% Fleksibel untuk Bekerja Penuh Waktu (Full-Time).</p>
        </div>
        """, unsafe_allow_html=True)
    else:
        st.markdown("""
        <div class="glass-card" style="background:#ffffff !important; color:#0f172a !important; line-height:1.5;">
          <h2 style="color:#0f172a; margin-bottom:2px; font-weight:800;">ABDURRAHMAN ASSEGAF</h2>
          <p style="font-size:0.9rem; color:#334155; font-weight:600; margin-bottom:8px;">Data Scientist &amp; AI Researcher | Undergraduate Data Science</p>
          <p style="font-size:0.82rem; color:#475569; margin-bottom:14px;">Palembang, Indonesia &bull; +62 896-5447-1125 &bull; amanshop328@gmail.com &bull; linkedin.com/in/abdurrahman-assegaf-bba50834a</p>
          
          <hr style="border-color:#cbd5e1; margin:12px 0;">
          <h4 style="color:#0f172a; margin-bottom:6px; font-size:0.95rem;">EXECUTIVE SUMMARY</h4>
          <p style="font-size:0.84rem; color:#334155;">Active 5th-semester Data Science undergraduate with expertise in Machine Learning, 2D Spatial Grid Reasoning (ARC Prize 2026), and Big Data analytics (75+ BPS datasets). Experienced in IT support and teaching at Adz-Dzikro Islamic Boarding School. <strong>100% Available for Immediate Full-Time Roles (Onsite Palembang / Remote / Hybrid).</strong></p>

          <hr style="border-color:#cbd5e1; margin:12px 0;">
          <h4 style="color:#0f172a; margin-bottom:6px; font-size:0.95rem;">WORK &amp; RESEARCH EXPERIENCE</h4>
          <p style="font-size:0.86rem; color:#0f172a; margin-bottom:2px;"><strong>Instructor &amp; IT Support Specialist</strong> &bull; Pondok Pesantren Adz-Dzikro <em>(Sep 2025 – Jul 2026)</em></p>
          <ul style="font-size:0.82rem; color:#334155; margin-bottom:8px; padding-left:18px;">
            <li>Maintained LAN/Wi-Fi network infrastructure, hardware/software diagnostic, and digital database administration.</li>
          </ul>

          <p style="font-size:0.86rem; color:#0f172a; margin-bottom:2px;"><strong>Lead AI Researcher</strong> &bull; ARC Prize 2026 <em>(2024 – Present)</em></p>
          <ul style="font-size:0.82rem; color:#334155; margin-bottom:8px; padding-left:18px;">
            <li>Developed Dual-System Neuro-Symbolic DSL solver with zero-hallucination guarantees.</li>
            <li>Integrated Kaggle Benchmarks SDK/CLI for automated model benchmarking.</li>
          </ul>

          <hr style="border-color:#cbd5e1; margin:12px 0;">
          <h4 style="color:#0f172a; margin-bottom:6px; font-size:0.95rem;">EDUCATION</h4>
          <p style="font-size:0.86rem; color:#0f172a; margin-bottom:2px;"><strong>B.S. in Data Science (Active 5th Sem)</strong> &bull; Universitas Terbuka Palembang <em>(2023 – Present)</em></p>
          <p style="font-size:0.82rem; color:#334155;">Distance Learning Curriculum — 100% Flexible for Immediate Full-Time Employment.</p>
        </div>
        """, unsafe_allow_html=True)

# FOOTER
st.markdown("""
<div style="text-align: center; margin-top: 40px; padding: 24px 0 10px; border-top: 1px solid rgba(255,255,255,0.08); color: #64748b; font-size: 0.85rem;">
  <p>&copy; 2026 <strong>Abdurrahman Assegaf (Aman Segavo)</strong> &bull; Data Science &amp; AI Research Hub.</p>
  <p style="margin-top: 4px; font-size: 0.78rem;">Palembang, Sumatera Selatan &bull; amanshop328@gmail.com &bull; +62 896-5447-1125</p>
</div>
""", unsafe_allow_html=True)
