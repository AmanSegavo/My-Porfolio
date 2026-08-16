import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'portfolio_project.settings')
django.setup()

from core.models import Profile, Skill, Project, Certification, Experience, Education

print("Seeding database with Abdurrahman Assegaf's portfolio data...")

# 1. Profile
Profile.objects.all().delete()
Profile.objects.create(
    full_name="Abdurrahman Assegaf",
    alias_name="Aman Segavo",
    headline="Data Scientist | AI & Neuro-Symbolic Researcher | Full-Stack Developer",
    bio=(
        "Praktisi Sains Data, Peneliti AI (Neuro-Symbolic & LLM Evaluation), dan Pengembang Perangkat Lunak "
        "yang berorientasi pada inovasi pemecahan masalah kompleks. Mahasiswa aktif S1 Sains Data di Universitas Terbuka "
        "Palembang (Semester 5 &ndash; sistem belajar jarak jauh fleksibel, siap bekerja Full-Time Onsite/Remote). "
        "Berpengalaman dalam pengembangan Domain-Specific Language (DSL), program synthesis berbasis AI untuk ARC-AGI, "
        "evaluasi benchmark LLM (Kaggle Benchmarks SDK), big data analytics, web dashboard interaktif (Streamlit/Laravel), "
        "serta dedikasi profesional dalam IT Support, manajemen sistem jaringan, dan edukasi pengguna."
    ),
    location="Palembang, Sumatera Selatan, Indonesia",
    email="amanshop328@gmail.com",
    phone="+62 896-5447-1125",
    linkedin_url="https://www.linkedin.com/in/abdurrahman-assegaf-bba50834a/",
    github_url="https://github.com/AmanSegavo",
    kaggle_url="https://www.kaggle.com/amansegavo",
    jobstreet_url="https://id.jobstreet.com/id/profiles/abdurrahman-assegaf-pnYxbfLKbY",
    is_available_for_hire=True
)

# 2. Skills
Skill.objects.all().delete()
skills_data = [
    # AI & Data Science
    ("Python (NumPy, SciPy, Pandas)", "ai_ds", 95, True, 1),
    ("Neuro-Symbolic AI & Program Synthesis", "ai_ds", 92, True, 2),
    ("Kaggle Benchmarks SDK & Model Proxy", "ai_ds", 90, True, 3),
    ("Machine Learning & Big Data Analytics", "ai_ds", 92, True, 4),
    ("Scikit-Learn, LightGBM, XGBoost", "ai_ds", 88, False, 5),
    ("Generative AI & LLM Prompting", "ai_ds", 94, True, 6),
    
    # Web & Software Dev
    ("Streamlit Web Applications", "web_dev", 95, True, 7),
    ("PHP (Laravel & CodeIgniter)", "web_dev", 90, True, 8),
    ("Django & Python Backend", "web_dev", 88, True, 9),
    ("MySQL, SQLite, SQL Server", "web_dev", 92, False, 10),
    ("HTML5, Modern CSS & Vanilla JS", "web_dev", 92, False, 11),
    ("Git & GitHub CI / Automation", "web_dev", 90, False, 12),

    # IT Support & Systems
    ("Hardware & Software Troubleshooting", "it_support", 96, True, 13),
    ("Jaringan LAN, Wi-Fi, VPN, DNS, DHCP", "it_support", 92, True, 14),
    ("Windows Server & Client OS Support", "it_support", 95, False, 15),
    ("End-User Technical Training & Edukasi", "it_support", 94, True, 16),
]

for name, cat, prof, high, ord_idx in skills_data:
    Skill.objects.create(name=name, category=cat, proficiency=prof, highlight=high, order=ord_idx)

# 3. Projects
Project.objects.all().delete()
projects_data = [
    (
        "ARC Prize 2026 Dual-System Solver & Paper Track",
        "arc-prize-2026-dual-system-solver",
        "ai_research",
        "Arsitektur riset Neuro-Symbolic mutakhir yang menggabungkan intuisi visual LLM (System 1) dengan eksekutor deterministik DSL dan automated verifier (System 2) untuk penalaran kisi grid 2D ARC-AGI.",
        (
            "Mengimplementasikan 12+ primitif DSL spasial (gravity, enclosed fill, symmetry, bounding box crop) "
            "dengan execution timeout sandboxing. Dilengkapi integrasi resmi Kaggle Benchmarks SDK/CLI dan interactive "
            "Streamlit Dashboard untuk visualisasi dekomposisi matriks grid secara real-time."
        ),
        "Python, Discrete DSL, Streamlit, Kaggle Benchmarks SDK, HTML5/CSS/JS",
        "https://github.com/AmanSegavo/arc-prize-2026-paper-track",
        "https://www.kaggle.com/amansegavo/arc-prize-2026-dual-system-solver",
        None,
        True,
        1
    ),
    (
        "Analisis Keuangan & Sosio-Ekonomi Sumatera Selatan (2018–2026)",
        "analisis-keuangan-sosioekonomi-sumsel",
        "data_science",
        "Analisis big data 75+ dataset resmi BPS dan Disnakertrans mengenai korelasi investasi daerah (Rp 15,04 Triliun) dan penyerapan tenaga kerja di 17 kabupaten/kota.",
        (
            "Membangun visualisasi interaktif dan model machine learning prediktif untuk menganalisis pertumbuhan ekonomi, "
            "sektor unggulan investasi, dan tren ketenagakerjaan Sumatera Selatan."
        ),
        "Python, Pandas, Scikit-Learn, HTML5, JavaScript, Data Visualizer",
        None,
        None,
        None,
        True,
        2
    ),
    (
        "Kaggle Playground Series S6E8 (Smartphone Addiction)",
        "kaggle-s6e8-smartphone-addiction",
        "data_science",
        "Pemodelan klasifikasi prediktif machine learning untuk menganalisis tingkat adiksi penggunaan smartphone berdasarkan pola perilaku pengguna.",
        "Feature engineering intensif, cross-validation bertingkat, dan model ensembling.",
        "Python, Scikit-Learn, LightGBM, XGBoost, Pandas, Seaborn",
        "https://github.com/AmanSegavo",
        "https://www.kaggle.com/amansegavo",
        None,
        False,
        3
    ),
    (
        "Aplikasi Manajemen Keuangan Cerdas",
        "aplikasi-manajemen-keuangan-cerdas",
        "full_stack",
        "Aplikasi web pencatatan, klasifikasi otomatis, dan analisis keuangan visual interaktif dengan visualisasi analitik real-time.",
        "Mendukung pelaporan otomatis, grafik tren pengeluaran, dan prediksi anggaran menggunakan model machine learning.",
        "Python, Streamlit, SQLite, Pandas, Plotly",
        "https://github.com/AmanSegavo",
        None,
        None,
        True,
        4
    ),
    (
        "Jostru Community Platform & Web Information System",
        "jostru-community-platform",
        "full_stack",
        "Platform sistem informasi komunitas web terpadu dengan desain responsif, autentikasi aman, dan integrasi prompt AI.",
        "Mendukung sistem administrasi anggota, manajemen konten dinamis, dan integrasi API AI modern.",
        "PHP, Laravel, MySQL, Tailwind CSS, AI Prompting",
        "https://github.com/AmanSegavo",
        None,
        None,
        False,
        5
    ),
    (
        "Sistem Informasi Terpadu & PPDB Online",
        "sistem-informasi-ppdb-online",
        "it_systems",
        "Sistem pendaftaran peserta didik baru (PPDB) dan administrasi lembaga pendidikan dengan verifikasi berkas otomatis.",
        "Mempermudah alur pendaftaran ratusan calon peserta didik, cetak formulir digital, dan pelaporan database terpadu.",
        "PHP, Laravel, CodeIgniter, MySQL, Bootstrap",
        "https://github.com/AmanSegavo",
        None,
        None,
        False,
        6
    ),
]

for title, slug, cat, summ, det, tech, gh, kg, live, feat, ord_idx in projects_data:
    Project.objects.create(
        title=title, slug=slug, category=cat, summary=summ, details=det,
        tech_stack=tech, github_url=gh, kaggle_url=kg, live_demo_url=live,
        featured=feat, order=ord_idx
    )

# 4. Certifications
Certification.objects.all().delete()
certs_data = [
    ("Stay Ahead of the AI Curve", "Google / Coursera", "Juli 2026", "85LVQWY4AHMF", "https://coursera.org/verify/85LVQWY4AHMF", "Google - Stay Ahead of the AI Curve.pdf", 1),
    ("Foundations of Cybersecurity", "Google / Coursera", "Juli 2026", "NEX8JMGB7VC8", "https://coursera.org/verify/NEX8JMGB7VC8", "Course 1 - Foundations of Cybersecurity (Google).pdf", 2),
    ("Belajar Dasar Cloud dan Gen AI di AWS", "Dicoding & AWS", "Juli 2026", "EYX4Q447JPDL", "https://www.dicoding.com/certificates/EYX4Q447JPDL", "Dicoding - Belajar Dasar Cloud dan Gen AI di AWS.pdf", 3),
    ("AWS AI Academy Certificate", "Amazon Web Services", "2026", "Verified Credential", None, "AWS - AI Academy Certificate.png", 4),
    ("Spec-Driven Development dengan Kiro", "Dicoding Indonesia", "Juli 2026", "N9ZONWNG8XG5", "https://www.dicoding.com/certificates/N9ZONWNG8XG5", "Dicoding - Spec-Driven Development dengan Kiro.pdf", 5),
    ("What is Data Science", "IBM / Coursera", "2026", "Verified Certificate", None, "IBM - What is Data Science.pdf", 6),
    ("Pengenalan Dasar AI (Google DEX)", "Google Indonesia", "2026", "Verified Certificate", None, "Google DEX - Pengenalan Dasar AI.pdf", 7),
]

for title, issuer, date, cred_id, url, fpath, ord_idx in certs_data:
    Certification.objects.create(
        title=title, issuer=issuer, issue_date=date, credential_id=cred_id,
        credential_url=url, file_path=fpath, order=ord_idx
    )

# 5. Experience
Experience.objects.all().delete()
Experience.objects.create(
    job_title="Guru / Tenaga Pengajar & IT Support",
    company="Pondok Pesantren Adz-Dzikro",
    location="Palembang, Indonesia",
    start_period="September 2025",
    end_period="Juli 2026",
    is_current=False,
    description=(
        "Mengelola operasional infrastruktur IT harian (jaringan LAN/Wi-Fi, troubleshooting hardware/software, administrasi data terpadu). "
        "Merancang kurikulum pembelajaran terstruktur, memimpin evaluasi berkala santri, serta aktif mengedukasi pengguna dan wali santri."
    ),
    order=1
)
Experience.objects.create(
    job_title="AI Researcher & Lead Developer (Independent Research)",
    company="ARC Prize 2026 Paper Track",
    location="Palembang, Indonesia",
    start_period="2024",
    end_period="Sekarang",
    is_current=True,
    description=(
        "Merancang arsitektur riset 'Static Grid Reasoning: Dual-System Neuro-Symbolic Approach for ARC-AGI Solvers'. "
        "Mengintegrasikan modul pengujian model otomatis menggunakan Kaggle Benchmarks SDK/CLI (kaggle-benchmarks) "
        "dan merilis publikasi notebook riset di Kaggle & GitHub. Membangun interactive reasoning dashboard (Streamlit + HTML5/CSS)."
    ),
    order=2
)
Experience.objects.create(
    job_title="Web Developer & Data Analyst",
    company="Proyek Independen & Riset Freelance",
    location="Palembang, Indonesia",
    start_period="2024",
    end_period="Sekarang",
    is_current=True,
    description=(
        "Membangun aplikasi web terpadu & sistem informasi berbasis Laravel, PHP, CodeIgniter, MySQL, dan Streamlit. "
        "Mengolah 75+ dataset sosio-ekonomi (BPS/Disnakertrans) dengan Python (Pandas), membangun model Machine Learning prediktif & dashboard interaktif."
    ),
    order=3
)

# 6. Education
Education.objects.all().delete()
Education.objects.create(
    degree="S1 Sains Data (Mahasiswa Aktif – Semester 5)",
    institution="Universitas Terbuka (UT) Palembang",
    location="Palembang, Indonesia",
    period="2023 – Sekarang",
    key_coursework="Pengantar Sains Data, Analitik Big Data (Nilai A), Machine Learning (Nilai A), Struktur Data (Nilai A), Artificial Intelligence, RDBMS & NoSQL.",
    gpa_info="Total 55 SKS Lulus (Sistem belajar jarak jauh, siap bekerja Full-Time Onsite/Remote).",
    order=1
)

print("Database successfully seeded with all verified portfolio data!")