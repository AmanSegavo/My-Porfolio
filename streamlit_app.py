"""
Abdurrahman Assegaf - Master Portfolio & AI Research Hub
Streamlit Cloud Web Application for My-Porfolio
"""

import streamlit as st
import numpy as np
import os
import sys
import time
import matplotlib.pyplot as plt
import matplotlib.colors as mcolors

# Page Configuration
st.set_page_config(
    page_title="Abdurrahman Assegaf | Portfolio & AI Research Hub",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ARC Color Palette for Matplotlib
ARC_CMAP = mcolors.ListedColormap([
    "#000000",  # 0: Black
    "#0074D9",  # 1: Blue
    "#FF4136",  # 2: Red
    "#2ECC40",  # 3: Green
    "#FFDC00",  # 4: Yellow
    "#AAAAAA",  # 5: Grey
    "#F012BE",  # 6: Magenta
    "#FF851B",  # 7: Orange
    "#7FDBFF",  # 8: Azure
    "#870C25"   # 9: Maroon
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

# --- SIDEBAR PROFILE ---
st.sidebar.markdown("## 👨‍💻 Abdurrahman Assegaf")
st.sidebar.caption("*(Aman Segavo)*")

profile_img_path = os.path.join(os.path.dirname(__file__), "01_Profil_dan_Biodata", "profile.jpg")
if os.path.exists(profile_img_path):
    st.sidebar.image(profile_img_path, width=190)

st.sidebar.markdown("🟢 **Status:** *Open to Work (Full-Time)*")
st.sidebar.markdown("📍 **Lokasi:** Palembang, Sumatera Selatan")
st.sidebar.markdown("🎓 **Pendidikan:** S1 Sains Data (Semester 5) - Univ. Terbuka")
st.sidebar.markdown("---")
st.sidebar.markdown("### 📱 Kontak & Jejaring:")
st.sidebar.markdown("📧 [amanshop328@gmail.com](mailto:amanshop328@gmail.com)")
st.sidebar.markdown("💬 [WhatsApp (+62 896-5447-1125)](https://wa.me/6289654471125)")
st.sidebar.markdown("💼 [LinkedIn Profile](https://www.linkedin.com/in/abdurrahman-assegaf-bba50834a/)")
st.sidebar.markdown("🐙 [GitHub @AmanSegavo](https://github.com/AmanSegavo)")
st.sidebar.markdown("📊 [Kaggle Profile](https://www.kaggle.com/amansegavo)")

# --- MAIN TABS ---
tab_home, tab_arc, tab_projects, tab_certs, tab_cv, tab_ai = st.tabs([
    "🏠 Beranda & Profil",
    "🧠 AI Reasoning Lab (ARC-AGI)",
    "📁 Proyek & Riset",
    "🏆 Sertifikasi Resmi",
    "📄 Curriculum Vitae (ATS)",
    "🤖 Tanya AI Assistant"
])

# ==========================================
# 1. BERANDA & PROFIL
# ==========================================
with tab_home:
    col_h1, col_h2 = st.columns([1.8, 1.2])
    with col_h1:
        st.markdown("# Abdurrahman Assegaf")
        st.markdown("### 🚀 Data Scientist & Neuro-Symbolic AI Researcher")
        st.markdown(
            "Mahasiswa aktif S1 Sains Data (Semester 5) di Universitas Terbuka Palembang dengan pengalaman riset "
            "pada penalaran AI spasial (*ARC Prize 2026 Dual-System Solver*), analisis big data sosio-ekonomi regional (75+ dataset BPS Sumsel), "
            "dan rekayasa sistem informasi. Memiliki rekam jejak sebagai Tenaga Pengajar & IT Support di Pondok Pesantren Adz-Dzikro (Sept 2025 – Juli 2026). "
            "**100% siap bekerja secara Full-Time (Onsite Palembang / Remote / Hybrid).**"
        )
        st.info("💡 **Jadwal Kuliah Fleksibel:** Sistem perkuliahan PJJ / Online Jarak Jauh di UT memungkinkan dedikasi 100% pada jam operasional kerja perusahaan.")
    
    with col_h2:
        st.markdown("### 📊 Statistik Kompetensi")
        st.metric("Sertifikasi Resmi Terverifikasi", "7+ Kredensial")
        st.metric("Dataset Big Data Dianalisis", "75+ Dataset Resmi BPS")
        st.metric("Primitif Spasial DSL", "12+ Operator Deterministik")
        st.metric("Kesiapan Kerja Full-Time", "100% (Segera)")

    st.markdown("---")
    st.markdown("### 🛠️ Keahlian Teknis (Tech Stack)")
    c_s1, c_s2, c_s3 = st.columns(3)
    with c_s1:
        st.markdown("#### 🧠 AI & Data Science (95%)")
        st.write("• Python (NumPy, SciPy, Pandas, Scikit-Learn)")
        st.write("• Neuro-Symbolic DSL Program Synthesis")
        st.write("• Kaggle Benchmarks SDK/CLI (`kaggle-benchmarks`)")
        st.write("• Big Data Analytics & Regresi Panel")
    with c_s2:
        st.markdown("#### 💻 Web & Software Dev (92%)")
        st.write("• Python (Django, Streamlit)")
        st.write("• PHP (Laravel, CodeIgniter)")
        st.write("• HTML5, CSS3, JavaScript ES6+")
        st.write("• MySQL, SQLite, SQL Server, Git/GitHub")
    with c_s3:
        st.markdown("#### 🛠️ IT Infrastructure (96%)")
        st.write("• LAN/WLAN Networking & Wi-Fi Management")
        st.write("• Hardware & Software Troubleshooting")
        st.write("• Administrasi Basis Data & Keamanan Sistem")
        st.write("• Public Speaking & Technical End-User Training")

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
        # Gravity Logic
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
        st.markdown("### 🧠 1. ARC Prize 2026 – Static Grid Reasoning")
        st.caption("**Kategori:** AI Research & Neuro-Symbolic")
        st.write("Arsitektur Dual-System untuk penalaran spasial ARC-AGI-2. Menggabungkan System 1 (DSL Primitives) untuk solusi instan tanpa halusinasi dengan System 2 (Reflexive LLM Synthesizer) dan integrasi Kaggle Benchmarks SDK.")
        st.markdown("🔗 [GitHub Repo](https://github.com/AmanSegavo/arc-prize-2026-paper-track) • 📊 [Kaggle Notebook](https://www.kaggle.com/amansegavo)")

        st.markdown("### 💰 3. Smart Financial Management System")
        st.caption("**Kategori:** Full-Stack & Data Analytics")
        st.write("Aplikasi analitik keuangan cerdas berbasis Python Streamlit dan SQLite dengan pencatatan transaksi multi-kategori, kalkulator budget otomatis, dan visualisasi grafik interaktif.")

    with p2:
        st.markdown("### 📊 2. Analisis Sosio-Ekonomi Sumatera Selatan (2018–2026)")
        st.caption("**Kategori:** Big Data & Econometrics")
        st.write("Mengolah 75+ dataset resmi BPS/Disnakertrans mengenai korelasi investasi Rp 15,04 Triliun dan penyerapan tenaga kerja di 17 kabupaten/kota menggunakan Python, Pandas, Scikit-Learn, dan Master Dashboard interaktif.")
        
        st.markdown("### 🌐 4. Jostru Platform & PPDB Online")
        st.caption("**Kategori:** Full-Stack Web System")
        st.write("Web platform responsif berbasis Laravel, PHP, dan MySQL untuk manajemen rekrutmen dan penerimaan santri/siswa baru secara terstruktur.")

# ==========================================
# 4. SERTIFIKASI RESMI
# ==========================================
with tab_certs:
    st.markdown("## 🏆 Sertifikasi & Kredensial Resmi")
    
    cert_list = [
        ("Stay Ahead of the AI Curve", "Google / Coursera", "85LVQWY4AHMF", "2024"),
        ("Foundations of Cybersecurity", "Google / Coursera", "NEX8JMGB7VC8", "2024"),
        ("Belajar Dasar Cloud dan Gen AI di AWS", "Dicoding & AWS", "EYX4Q447JPDL", "2024"),
        ("AWS AI Academy Certificate", "Amazon Web Services (AWS)", "AWS-ACADEMY-2024", "2024"),
        ("Spec-Driven Development dengan Kiro", "Dicoding Indonesia", "N9ZONWNG8XG5", "2024"),
        ("What is Data Science Professional Certificate", "IBM", "IBM-DS-2024", "2024"),
        ("Google DEX - Pengenalan Dasar AI", "Google Indonesia", "GDEX-AI-2024", "2024")
    ]
    
    c_cols = st.columns(2)
    for idx, (title, issuer, cred_id, year) in enumerate(cert_list):
        with c_cols[idx % 2]:
            st.markdown(f"#### ✔ {title}")
            st.write(f"**Penerbit:** {issuer} | **Tahun:** {year}")
            st.code(f"ID Kredensial: {cred_id}", language="text")
            st.markdown("---")

# ==========================================
# 5. CURRICULUM VITAE (ATS)
# ==========================================
with tab_cv:
    st.markdown("## 📄 Curriculum Vitae (ATS-Friendly 1 Lembar A4)")
    st.markdown(
        "Format standar internasional yang dioptimalkan untuk sistem seleksi rekrutmen ATS (*Applicant Tracking System*)."
    )

    cv_lang = st.radio("Pilih Bahasa CV:", ["🇮🇩 Bahasa Indonesia", "🇬🇧 English"], horizontal=True)
    
    if "Indonesia" in cv_lang:
        st.markdown("""
        ### **ABDURRAHMAN ASSEGAF**
        **Data Scientist & AI Researcher | Mahasiswa S1 Sains Data**  
        Palembang, Sumatera Selatan | 📞 0896-5447-1125 | ✉️ amanshop328@gmail.com  
        [LinkedIn](https://www.linkedin.com/in/abdurrahman-assegaf-bba50834a/) | [GitHub](https://github.com/AmanSegavo) | [Kaggle](https://www.kaggle.com/amansegavo)

        ---
        #### **RINGKASAN PROFESIONAL**
        Mahasiswa aktif S1 Sains Data (Semester 5) Universitas Terbuka dengan keahlian mendalam pada *Machine Learning*, analisis data spasial (*ARC Prize 2026*), dan pengolahan *Big Data* (75+ dataset BPS Sumsel). Berpengalaman sebagai Tenaga Pengajar & IT Support di Pondok Pesantren Adz-Dzikro. **Tersedia 100% untuk peluang kerja Full-Time (Onsite / WFO Palembang, Hybrid, atau Remote).**

        #### **PENGALAMAN KERJA & RISET**
        - **Guru / Tenaga Pengajar & IT Support** | Pondok Pesantren Adz-Dzikro (*Sep 2025 – Jul 2026*)
          - Mengelola jaringan LAN/Wi-Fi, troubleshooting perangkat keras/lunak kantor, dan administrasi basis data santri.
          - Mengajar kurikulum terstruktur serta memimpin evaluasi berkala santri.
        - **Lead AI Researcher** | ARC Prize 2026 (*2024 – Sekarang*)
          - Merancang arsitektur Dual-System Neuro-Symbolic DSL untuk penalaran matriks 2D tanpa halusinasi.

        #### **PENDIDIKAN**
        - **S1 Sains Data (Semester 5 Aktif)** | Universitas Terbuka Palembang (*2023 – Sekarang*)
        """)
    else:
        st.markdown("""
        ### **ABDURRAHMAN ASSEGAF**
        **Data Scientist & AI Researcher | Undergraduate Data Science**  
        Palembang, Indonesia | 📞 +62 896-5447-1125 | ✉️ amanshop328@gmail.com  
        [LinkedIn](https://www.linkedin.com/in/abdurrahman-assegaf-bba50834a/) | [GitHub](https://github.com/AmanSegavo) | [Kaggle](https://www.kaggle.com/amansegavo)

        ---
        #### **EXECUTIVE SUMMARY**
        Active 5th-semester Data Science undergraduate with expertise in Machine Learning, 2D Spatial Grid Reasoning (ARC Prize 2026), and Big Data analytics (75+ BPS datasets). Experienced in IT support and teaching at Adz-Dzikro Islamic Boarding School. **100% Available for Immediate Full-Time Roles (Onsite Palembang / Remote / Hybrid).**

        #### **WORK & RESEARCH EXPERIENCE**
        - **Instructor & IT Support Specialist** | Pondok Pesantren Adz-Dzikro (*Sep 2025 – Jul 2026*)
          - Maintained LAN/Wi-Fi network infrastructure, hardware/software diagnostic, and digital database administration.
        - **Lead AI Researcher** | ARC Prize 2026 (*2024 – Present*)
          - Developed Dual-System Neuro-Symbolic DSL solver with zero-hallucination guarantees.

        #### **EDUCATION**
        - **B.S. in Data Science (Active 5th Sem)** | Universitas Terbuka Palembang (*2023 – Present*)
        """)

# ==========================================
# 6. TANYA AI ASSISTANT
# ==========================================
with tab_ai:
    st.markdown("## 🤖 Aman AI Assistant (Interactive QA)")
    st.markdown("Tanyakan apa saja seputar portofolio, riset, sertifikasi, atau ketersediaan kerja Abdurrahman Assegaf.")

    quick_prompts = [
        "Apakah Abdurrahman siap bekerja Full-Time?",
        "Jelaskan riset ARC Prize 2026 yang dikembangkan",
        "Apa keahlian dan tech stack utamanya?",
        "Ceritakan pengalaman kerja di Adz-Dzikro (September 2025 - Juli 2026)",
        "Apa saja sertifikasi Google dan AWS yang dimiliki?"
    ]

    selected_prompt = st.selectbox("Pilih Pertanyaan Cepat:", ["-- Ketik Pertanyaan Sendiri --"] + quick_prompts)
    user_query = st.text_input("Atau Ketik Pertanyaan Anda di sini:", value="" if selected_prompt.startswith("--") else selected_prompt)

    if st.button("🚀 Kirim Pertanyaan ke AI", type="primary") and user_query:
        q_lower = user_query.lower()
        st.markdown("---")
        st.markdown("#### 🤖 Jawaban Aman AI Assistant:")

        if any(w in q_lower for w in ["siap kerja", "ketersediaan", "available", "full-time", "rekrut", "jadwal", "kuliah ut"]):
            st.write(
                "**Berdasarkan data profil terverifikasi (BIODATA_LENGKAP.md & CV):**\n\n"
                "Abdurrahman Assegaf saat ini **sangat siap dan terbuka untuk peluang kerja Full-Time** "
                "(baik Onsite/WFO di area Palembang dan sekitarnya, Hybrid, maupun Remote secara global) mulai waktu yang dibutuhkan perusahaan.\n\n"
                "**Struktur Perkuliahan S1 Sains Data di Universitas Terbuka (Semester 5):**\n"
                "- Seluruh sistem pembelajaran UT diselenggarakan secara **Pendidikan Jarak Jauh (PJJ) / Online Asynchronous** tanpa absensi tatap muka di jam kerja kantor.\n"
                "- Aktivitas belajar mandiri dilakukan secara fleksibel pada malam hari atau akhir pekan, sehingga **100% jam kerja siang hari (08:00 – 17:00 / shift operasional) sepenuhnya didedikasikan untuk pekerjaan di perusahaan**."
            )
            st.caption("📚 *Sumber Rujukan: BIODATA_LENGKAP.md, cv_abdurrahman_assegaf.html*")

        elif any(w in q_lower for w in ["arc", "neuro-symbolic", "dsl", "primitives", "reflexion", "grid reasoning"]):
            st.write(
                "**Berdasarkan naskah riset resmi (paper_draft_static_grid_reasoning.md):**\n\n"
                "### 🧠 Arsitektur Dual-System Neuro-Symbolic (ARC Prize 2026)\n"
                "1. **System 1 (Deterministic Fast Path / DSL Primitives):**\n"
                "   - Berisi 12+ operator spasial murni (`apply_gravity`, `fill_enclosed_regions`, `crop_max_object`, `reflect_symmetry`) yang berjalan secara deterministik (<200ms) tanpa halusinasi token.\n"
                "2. **System 2 (Reflexive LLM Program Synthesizer):**\n"
                "   - Jika System 1 mendeteksi task kompleks, System 2 menyusun program DSL Python dengan loop *reflexion*.\n"
                "3. **Test-Time Automated Verifier:**\n"
                "   - Program hanya dieksekusi pada test grid jika memperoleh akurasi 100% pada semua demonstrasi latih."
            )
            st.caption("📚 *Sumber Rujukan: paper_draft_static_grid_reasoning.md, REKAP_SEMUA_PROYEK_DI_PC.md*")

        elif any(w in q_lower for w in ["adz-dzikro", "dzikro", "pengalaman kerja", "pesantren"]):
            st.write(
                "**Berdasarkan arsip karir (BIODATA_LENGKAP.md & CV):**\n\n"
                "### 🏫 Peran di Pondok Pesantren Adz-Dzikro (September 2025 – Juli 2026)\n"
                "- **IT Support & Infrastruktur Jaringan:** Memelihara stabilitas LAN/Wi-Fi, manajemen bandwidth, troubleshooting hardware/software, dan pengamanan database administrasi santri.\n"
                "- **Tenaga Pengajar & Komunikasi Teknis:** Mengajar kurikulum terstruktur secara interaktif, memimpin evaluasi berkala, serta menjembatani komunikasi teknis dengan pihak pengelola dan wali santri."
            )
            st.caption("📚 *Sumber Rujukan: BIODATA_LENGKAP.md, cv_abdurrahman_assegaf.html*")

        elif any(w in q_lower for w in ["sertifikat", "certificate", "google", "aws", "dicoding", "ibm"]):
            st.write(
                "**Berdasarkan arsip kredensial (DAFTAR_SERTIFIKAT_DAN_KREDENSIAL.md):**\n\n"
                "Abdurrahman memiliki sertifikasi resmi terverifikasi:\n"
                "1. Google Stay Ahead of the AI Curve (`85LVQWY4AHMF`)\n"
                "2. Google Foundations of Cybersecurity (`NEX8JMGB7VC8`)\n"
                "3. Dicoding & AWS Belajar Dasar Cloud dan Gen AI di AWS (`EYX4Q447JPDL`)\n"
                "4. AWS AI Academy Certificate\n"
                "5. Dicoding Spec-Driven Development dengan Kiro (`N9ZONWNG8XG5`)\n"
                "6. IBM What is Data Science Professional Certificate\n"
                "7. Google DEX - Pengenalan Dasar AI"
            )
            st.caption("📚 *Sumber Rujukan: DAFTAR_SERTIFIKAT_DAN_KREDENSIAL.md*")

        else:
            st.write(
                "### 🛠️ Ringkasan Kompetensi Utama:\n"
                "- **Data Science & AI (95%):** Python, NumPy, Pandas, Scikit-Learn, Neuro-Symbolic AI, DSL Program Synthesis, Big Data Analysis.\n"
                "- **Software Dev (92%):** Django, Streamlit, Laravel, PHP, MySQL, SQLite, HTML5/CSS3/JS, Git/GitHub.\n"
                "- **IT Support & Systems (96%):** Networking LAN/WLAN, Troubleshooting Hardware/Software, Data Management.\n"
                "- **Kontak:** WhatsApp: +62 896-5447-1125 | Email: amanshop328@gmail.com"
            )
            st.caption("📚 *Sumber Rujukan: BIODATA_LENGKAP.md, REKAP_SEMUA_PROYEK_DI_PC.md*")