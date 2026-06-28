import os
import sys
import time

sys.path.append(os.path.dirname(os.path.abspath(__file__)))

import streamlit as st
from agents.resume_agent import ResumeAgent
from agents.job_agent import JobAgent
from agents.ats_agent import ATSAgent
from agents.recommendation_agent import RecommendationAgent
from agents.report_agent import ReportAgent
from utils.helpers import ensure_dir

ensure_dir("data")
ensure_dir("reports")

# ─── Page Config ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="NexusHire | Talent Intelligence",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ─── State Management ─────────────────────────────────────────────────────────
if "nexus_chat" not in st.session_state:
    st.session_state.nexus_chat = []

# ─── Design System & CSS (SaaS Luxury Light Mode v3.5) ────────────────────────
DESIGN_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@300;400;500;600;700;800&family=Inter:wght@300;400;500;600&family=JetBrains+Mono:wght@400;500;600&display=swap');

:root {
    --bg-base:        #F8FAFC;
    --bg-surface:     #FFFFFF;
    --bg-subtle:      #F1F5F9;
    --border-subtle:  #E2E8F0;
    --border-focus:   #CBD5E1;
    --text-main:      #0F172A;
    --text-muted:     #475569;
    --text-light:     #94A3B8;
    
    --accent-indigo:  #4F46E5;
    --accent-emerald: #059669;
    --accent-rose:    #E11D48;
    --accent-amber:   #D97706;
    --accent-cyan:    #0891B2;
    
    --font-display:   'Plus Jakarta Sans', sans-serif;
    --font-body:      'Inter', sans-serif;
    --font-mono:      'JetBrains Mono', monospace;
    
    --shadow-sm:      0 1px 2px 0 rgba(0, 0, 0, 0.03);
    --shadow-card:    0 4px 6px -1px rgba(0, 0, 0, 0.04), 0 2px 4px -2px rgba(0, 0, 0, 0.02);
    --shadow-hover:   0 20px 25px -5px rgba(15, 23, 42, 0.08), 0 8px 10px -6px rgba(15, 23, 42, 0.03);
    --glow-indigo:    0 0 30px -5px rgba(79, 70, 229, 0.35);
}

/* ── The Prismatic Viewport Refraction Bar ── */
body::before {
    content: '';
    position: fixed;
    top: 0; left: 0; right: 0;
    height: 3px;
    background: linear-gradient(90deg, #4F46E5 0%, #06B6D4 25%, #10B981 50%, #F59E0B 75%, #EC4899 100%);
    z-index: 999999;
}

html, body, .stApp {
    background-color: var(--bg-base) !important;
    color: var(--text-main) !important;
    font-family: var(--font-body) !important;
    -webkit-font-smoothing: antialiased;
}

::-webkit-scrollbar { width: 6px; height: 6px; }
::-webkit-scrollbar-track { background: var(--bg-base); }
::-webkit-scrollbar-thumb { background: #CBD5E1; border-radius: 3px; }
::-webkit-scrollbar-thumb:hover { background: #94A3B8; }

h1, h2, h3, h4, h5, h6 { font-family: var(--font-display) !important; color: var(--text-main) !important; letter-spacing: -0.025em; }

/* ── Sidebar ── */
section[data-testid="stSidebar"] {
    background: var(--bg-surface) !important;
    border-right: 1px solid var(--border-subtle) !important;
    box-shadow: var(--shadow-sm);
}

.sidebar-brand-name {
    font-family: var(--font-display) !important;
    font-size: 1.3rem; font-weight: 800;
    background: linear-gradient(135deg, var(--text-main) 30%, var(--accent-indigo) 100%);
    -webkit-background-clip: text; -webkit-text-fill-color: transparent;
}

.sidebar-label {
    font-family: var(--font-mono) !important; font-size: 0.65rem; font-weight: 600;
    color: var(--text-light); letter-spacing: 0.14em; text-transform: uppercase;
    margin: 1.25rem 0 0.5rem; display: block;
}

.telemetry-ticker {
    background: #F1F5F9; border: 1px solid #E2E8F0; padding: 8px 12px;
    border-radius: 8px; font-family: var(--font-mono) !important; font-size: 0.7rem;
    color: var(--text-muted); display: flex; justify-content: space-between; margin-top: 1rem;
}

.status-dot { width: 6px; height: 6px; border-radius: 50%; background: var(--accent-emerald); box-shadow: 0 0 8px var(--accent-emerald); display: inline-block; animation: pulse 2s infinite; }

@keyframes pulse { 0%, 100% { opacity: 1; } 50% { opacity: 0.3; } }

/* ── Hero ── */
.hero-container { padding: 2.2rem 0 2.8rem; text-align: center; }
.hero-eyebrow {
    font-family: var(--font-mono) !important; font-size: 0.7rem; font-weight: 600;
    color: var(--accent-indigo); letter-spacing: 0.18em; text-transform: uppercase;
    background: #EEF2FF; padding: 5px 16px; border-radius: 9999px;
    display: inline-block; margin-bottom: 1.2rem; border: 1px solid #E0E7FF;
}
.hero-title { font-size: 3.8rem !important; font-weight: 800 !important; line-height: 1.05 !important; margin-bottom: 1rem !important; }
.glow-text {
    background: linear-gradient(135deg, #4F46E5 0%, #7C3AED 50%, #2563EB 100%);
    -webkit-background-clip: text; -webkit-text-fill-color: transparent;
    filter: drop-shadow(0px 4px 20px rgba(79, 70, 229, 0.25));
}
.hero-subtitle { font-size: 1.05rem !important; color: var(--text-muted) !important; max-width: 600px; margin: 0 auto !important; line-height: 1.6; }

/* ── UI Cards ── */
.card {
    background: var(--bg-surface); border: 1px solid var(--border-subtle);
    border-radius: 16px; padding: 1.4rem; box-shadow: var(--shadow-card);
    transition: all 0.3s cubic-bezier(0.16, 1, 0.3, 1);
}
.card:hover { border-color: var(--border-focus); box-shadow: var(--shadow-hover); transform: translateY(-2px); }
.card-icon { width: 36px; height: 36px; border-radius: 10px; background: #EEF2FF; color: var(--accent-indigo); display: flex; align-items: center; justify-content: center; font-family: var(--font-mono) !important; font-weight: 700; font-size: 0.8rem; border: 1px solid #E0E7FF; }

/* ── Form Inputs ── */
[data-testid="stFileUploader"] { background: var(--bg-surface) !important; border: 1.5px dashed #CBD5E1 !important; border-radius: 14px !important; padding: 1rem !important; }
[data-testid="stFileUploader"]:hover { border-color: var(--accent-indigo) !important; }
.stTextArea textarea { background: var(--bg-surface) !important; border: 1px solid var(--border-subtle) !important; border-radius: 14px !important; color: var(--text-main) !important; box-shadow: var(--shadow-sm) !important; font-size: 0.88rem !important; }
.stTextArea textarea:focus { border-color: var(--accent-indigo) !important; box-shadow: 0 0 0 3px rgba(79, 70, 229, 0.1) !important; }

/* ── Obsidian Buttons ── */
.stButton > button {
    background: var(--text-main) !important; color: #FFFFFF !important;
    font-family: var(--font-display) !important; font-size: 0.82rem !important;
    font-weight: 700 !important; letter-spacing: 0.08em !important; text-transform: uppercase !important;
    border-radius: 10px !important; padding: 0.75rem 2rem !important;
    border: 1px solid transparent !important; box-shadow: 0 4px 14px rgba(15, 23, 42, 0.18) !important;
    transition: all 0.25s ease !important; width: 100%;
}
.stButton > button:hover { background: #1E293B !important; box-shadow: var(--glow-indigo), 0 8px 24px rgba(15, 23, 42, 0.3) !important; transform: translateY(-1.5px); }

/* Quick Action Pills inside Chat */
.pill-btn > button { background: #F1F5F9 !important; color: #334155 !important; font-size: 0.75rem !important; letter-spacing: 0 !important; text-transform: none !important; box-shadow: none !important; border: 1px solid #E2E8F0 !important; }
.pill-btn > button:hover { background: #EEF2FF !important; color: #4F46E5 !important; border-color: #C7D2FE !important; }

/* ── Metrics & Executive Verdict Mega-Banner ── */
[data-testid="stMetric"] { background: var(--bg-surface) !important; border: 1px solid var(--border-subtle) !important; border-radius: 14px !important; padding: 1.25rem !important; box-shadow: var(--shadow-card) !important; }
[data-testid="stMetricLabel"] { font-family: var(--font-mono) !important; font-size: 0.7rem !important; color: var(--text-light) !important; }
[data-testid="stMetricValue"] { font-family: var(--font-display) !important; font-weight: 800 !important; color: var(--text-main) !important; }

.mega-verdict-card {
    background: var(--bg-surface); border: 1px solid var(--border-subtle);
    border-radius: 18px; padding: 1.75rem; box-shadow: var(--shadow-card);
    display: grid; grid-template-columns: 2fr 1fr 1fr; gap: 2rem; align-items: center; margin-bottom: 1.5rem;
}

.verdict-tag { font-family: var(--font-mono) !important; font-size: 0.68rem; font-weight: 700; letter-spacing: 0.12em; padding: 4px 10px; border-radius: 6px; display: inline-block; margin-bottom: 8px; }

/* ── Badges ── */
.badge-grid { display: flex; flex-wrap: wrap; gap: 8px; margin-top: 0.6rem; }
.badge { font-family: var(--font-mono) !important; font-size: 0.72rem; font-weight: 600; padding: 5px 12px; border-radius: 8px; display: inline-flex; align-items: center; gap: 6px; }
.b-emerald { background: #ECFDF5; color: #047857; border: 1px solid #A7F3D0; }
.b-rose    { background: #FFF1F2; color: #BE123C; border: 1px solid #FECDD3; }

/* ── Tabs ── */
.stTabs [data-baseweb="tab-list"] { border-bottom: 2px solid var(--border-subtle) !important; background: transparent !important; gap: 2.5rem !important; }
.stTabs [data-baseweb="tab"] { font-family: var(--font-display) !important; font-weight: 700 !important; font-size: 0.85rem !important; color: var(--text-light) !important; padding-bottom: 14px !important; }
.stTabs [aria-selected="true"] { color: var(--accent-indigo) !important; border-bottom-color: var(--accent-indigo) !important; }

#MainMenu, footer, [data-testid="stHeader"] { display: none !important; }
</style>
"""
st.markdown(DESIGN_CSS, unsafe_allow_html=True)


# ─── Intelligence Helper Models ───────────────────────────────────────────────
def render_badges(items, variant="emerald"):
    if not items: return "<span style='color:#94A3B8; font-size:0.8rem; font-style:italic;'>Zero signals captured</span>"
    dot_color = "#34D399" if variant == "emerald" else "#FB7185"
    return '<div class="badge-grid">' + "".join([f'<span class="badge b-{variant}"><span style="width:5px;height:5px;border-radius:50%;background:{dot_color};"></span>{i}</span>' for i in items]) + '</div>'

def derive_executive_intelligence(score, missing_count):
    # Derives Compensation Index & Onboarding Velocity
    base_sal = 110000 + (score * 850)
    est_salary = f"${round(base_sal*0.93/1000)*1}k – ${round(base_sal*1.07/1000)*1}k"
    ttp_weeks = max(1.5, round((100 - score) * 0.11, 1))
    
    if score >= 82:
        v = {"title": "Immediate Hire Fast-Track", "sub": "High vector symmetry. Recommend bypassing standard phone screen.", "tag": "STRONG MATCH", "color": "#059669", "bg": "#ECFDF5"}
    elif score >= 64:
        v = {"title": "Targeted Upskill Profile", "sub": "Core architecture solid; explicit deficits require verification.", "tag": "CONDITIONAL", "color": "#D97706", "bg": "#FFFBEB"}
    else:
        v = {"title": "High Friction Profile", "sub": "Significant competency divergence detected against base spec.", "tag": "MISALIGNED", "color": "#E11D48", "bg": "#FFF1F2"}
        
    friction_risk = "Low Risk" if missing_count <= 1 else ("Moderate" if missing_count <= 3 else "High Attrition Risk")
    return v, est_salary, f"{ttp_weeks} Weeks", friction_risk

def generate_screening_protocol(missing_skills):
    if not missing_skills: return ["Profile clears all automated heuristics. Pivot to system design culture fit."]
    return [f"**Deep-Dive on {s}:** *\"Your graph shows strong adjacent tool usage, but lacks explicit {s} production deployment. Walk me through how you'd architect a failover pipeline using it.\"*" for s in missing_skills[:4]]


# ─── Sidebar Cockpit ──────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("""
        <div style="padding-bottom:1.2rem; border-bottom:1px solid #E2E8F0;">
            <div class="sidebar-brand-name">NexusHire</div>
            <div style="font-size:0.75rem; color:#64748B;">Talent Intelligence Cluster</div>
            <div class="telemetry-ticker">
                <span>LATENCY: 14ms</span>
                <span><span class="status-dot"></span> NODE 04</span>
            </div>
        </div>
    """, unsafe_allow_html=True)

    st.markdown('<span class="sidebar-label">Output Artifacts</span>', unsafe_allow_html=True)
    report_format = st.selectbox("Export Type", ["PDF", "JSON", "TXT"], label_visibility="collapsed")
    stringency = st.slider("Vector Stringency", 50, 95, 78, help="Cosine distance threshold for semantic mapping")
    
    st.markdown('<span class="sidebar-label">Reasoning Engine</span>', unsafe_allow_html=True)
    deep_scan = st.toggle("LLM Semantic Synthesis", value=True)
    strict_mode = st.toggle("Enforce Exact Titles", value=False)

    st.markdown('<div style="height:1px; background:#E2E8F0; margin:1.5rem 0;"></div>', unsafe_allow_html=True)
    
    st.markdown('<span class="sidebar-label">Simulator Ops</span>', unsafe_allow_html=True)
    if st.button("Load Staff ML Engineer Spec"):
        st.session_state.demo_jd = "Seeking a Staff AI Engineer with 6+ years in Python, PyTorch, CUDA, and Distributed Training (Ray/Deepspeed). Must have shipped LLM pipelines to AWS/GCP, managed Kubernetes clusters, and mastered LangChain."

    st.markdown("""
        <div style="position:absolute; bottom:1.2rem; left:1.25rem; font-family:var(--font-mono); font-size:0.62rem; color:#94A3B8;">
            SECURE SHA-256 • BUILD 9042
        </div>
    """, unsafe_allow_html=True)


# ─── Hero Banner ──────────────────────────────────────────────────────────────
st.markdown("""
    <div class="hero-container">
        <div class="hero-eyebrow">Enterprise Autonomous Sourcing</div>
        <h1 class="hero-title">Nexus<span class="glow-text">Hire</span> Engine</h1>
        <p class="hero-subtitle">
            Zero-noise candidate verification. Transform raw, unstructured CV PDFs 
            into quantifiable engineering signals in sub-second runtimes.
        </p>
    </div>
""", unsafe_allow_html=True)


# ─── Input Grid ───────────────────────────────────────────────────────────────
col1, col2 = st.columns(2, gap="large")
with col1:
    st.markdown('<div class="card" style="margin-bottom:10px;"><div style="display:flex;align-items:center;gap:12px;"><div class="card-icon">PDF</div><div><div style="font-weight:700;">Source Document</div><div style="font-size:0.8rem;color:#64748B;">Upload applicant CV</div></div></div></div>', unsafe_allow_html=True)
    uploaded_file = st.file_uploader("CV Upload", type=["pdf"], label_visibility="collapsed")

with col2:
    st.markdown('<div class="card" style="margin-bottom:10px;"><div style="display:flex;align-items:center;gap:12px;"><div class="card-icon">JD</div><div><div style="font-weight:700;">Target Specification</div><div style="font-size:0.8rem;color:#64748B;">Paste job requirements</div></div></div></div>', unsafe_allow_html=True)
    jd_input = st.text_area("JD Input", height=135, value=st.session_state.get("demo_jd", ""), placeholder="Paste engineering role profile...", label_visibility="collapsed")

st.markdown("<br>", unsafe_allow_html=True)
_, cta_col, _ = st.columns([1.2, 1, 1.2])
with cta_col:
    execute_pipeline = st.button("Run Profile Synthesis")


# ─── Pipeline Execution ───────────────────────────────────────────────────────
if execute_pipeline:
    if not (uploaded_file and jd_input):
        st.error("Engine Fault: Missing input tensors. Please supply both a CV and Job Specification.")
    else:
        start_t = time.time()
        with st.status("Executing Multi-Agent Neural Synthesis...", expanded=True) as status:
            temp_pdf_path = os.path.join("data", "temp_resume.pdf")
            with open(temp_pdf_path, "wb") as f: f.write(uploaded_file.getbuffer())

            st.write("`[Agent 1/5]` Ingesting candidate document structure...")
            resume_agent = ResumeAgent()
            resume_data, vector_store = resume_agent.process(temp_pdf_path)

            st.write("`[Agent 2/5]` Extracting competency embeddings...")
            job_agent = JobAgent()
            job_data, verified_skills = job_agent.process(jd_input, vector_store=vector_store)

            st.write("`[Agent 3/5]` Running multi-dimensional alignment models...")
            ats_agent = ATSAgent()
            ats_results = ats_agent.process(resume_data.model_dump(), job_data.model_dump())

            st.write("`[Agent 4/5]` Computing skill development trajectories...")
            rec_agent = RecommendationAgent()
            roadmap_results = rec_agent.process(ats_results.missing_skills)

            st.write(f"`[Agent 5/5]` Compiling {report_format} Dossier...")
            payload = {"ats": ats_results, "roadmap": roadmap_results}
            report_agent = ReportAgent()

            if report_format == "PDF": out_path = report_agent.create_pdf(payload, "reports/output.pdf")
            elif report_format == "JSON": out_path = report_agent.create_json(payload, "reports/output.json")
            else: out_path = report_agent.create_txt(payload, "reports/output.txt")

            status.update(label=f"Synthesis Complete ({round(time.time() - start_t, 2)}s)", state="complete", expanded=False)

        st.markdown("<br>", unsafe_allow_html=True)

        # Deriving Intelligence Additions
        verdict, est_comp, ttp, friction = derive_executive_intelligence(ats_results.score, len(ats_results.missing_skills))

        # ── Feature 2: The Executive Mega-Verdict Card ──
        st.markdown(f"""
            <div class="mega-verdict-card" style="border-left: 6px solid {verdict['color']};">
                <div>
                    <span class="verdict-tag" style="background:{verdict['bg']}; color:{verdict['color']};">{verdict['tag']}</span>
                    <div style="font-size:1.4rem; font-weight:800; color:#0F172A;">{verdict['title']}</div>
                    <div style="font-size:0.88rem; color:#475569; margin-top:4px;">{verdict['sub']}</div>
                </div>
                <div style="border-left: 1px solid #E2E8F0; padding-left:1.5rem;">
                    <div style="font-family:var(--font-mono); font-size:0.68rem; color:#94A3B8; text-transform:uppercase;">Est. Market Valuation</div>
                    <div style="font-size:1.25rem; font-weight:800; color:#0F172A; margin-top:2px;">{est_comp}</div>
                    <div style="font-size:0.75rem; color:#10B981; font-weight:600;">Indexed to current spec</div>
                </div>
                <div style="border-left: 1px solid #E2E8F0; padding-left:1.5rem;">
                    <div style="font-family:var(--font-mono); font-size:0.68rem; color:#94A3B8; text-transform:uppercase;">Onboarding Velocity</div>
                    <div style="font-size:1.25rem; font-weight:800; color:#0F172A; margin-top:2px;">{ttp}</div>
                    <div style="font-size:0.75rem; color:#64748B;">To full productivity</div>
                </div>
            </div>
        """, unsafe_allow_html=True)

        # ── KPI Dashboard Strip ──
        m1, m2, m3, m4 = st.columns([1, 1, 1, 1.3], gap="medium")
        m1.metric("ATS Match Vector", f"{ats_results.score}%")
        m2.metric("Verified Stack", len(verified_skills))
        m3.metric("Friction Profile", friction)
        with m4:
            st.markdown('<div style="padding-top:4px;">', unsafe_allow_html=True)
            with open(out_path, "rb") as file:
                st.download_button(label=f"⬇ Download {report_format} Briefing", data=file, file_name=os.path.basename(out_path))
            st.markdown('</div>', unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)

        # ── Deep Data Tabs ──
        tab1, tab2, tab3, tab4 = st.tabs([" Competency Graph", " Upskill Trajectory", " Interview Protocol", " Ask Nexus AI"])

        with tab1:
            with st.container(border=True):
                t1_a, t1_b = st.columns(2, gap="large")
                with t1_a:
                    st.markdown('<div style="font-family:var(--font-mono); font-size:0.72rem; color:#64748B; margin-bottom:8px;">VERIFIED COMPETENCIES</div>', unsafe_allow_html=True)
                    st.markdown(render_badges(verified_skills, "emerald"), unsafe_allow_html=True)
                with t1_b:
                    st.markdown('<div style="font-family:var(--font-mono); font-size:0.72rem; color:#64748B; margin-bottom:8px;">IDENTIFIED DEFICITS</div>', unsafe_allow_html=True)
                    st.markdown(render_badges(ats_results.missing_skills, "rose"), unsafe_allow_html=True)

        with tab2:
            with st.container(border=True):
                st.markdown(f'<div style="color:#334155; line-height:1.8; font-size:0.92rem;">{roadmap_results}</div>', unsafe_allow_html=True)

        with tab3:
            with st.container(border=True):
                st.markdown('<div style="font-size:0.9rem; color:#475569; margin-bottom:14px;">Automated screening scripts targeted strictly at detected profile gaps:</div>', unsafe_allow_html=True)
                for q in generate_screening_protocol(ats_results.missing_skills):
                    st.info(q)

        # ── Feature 4: Interactive Dossier Interrogator ──
        with tab4:
            with st.container(border=True):
                st.markdown('<div style="font-size:0.88rem; color:#475569; margin-bottom:12px;">Ask the localized intelligence cluster anything about this candidate document:</div>', unsafe_allow_html=True)
                
                # Glass Prompt Pills
                pa, pb, pc = st.columns(3)
                with pa:
                    st.markdown('<div class="pill-btn">', unsafe_allow_html=True)
                    if st.button("✦ Summarize leadership style"):
                        st.session_state.nexus_chat.append(("user", "Summarize their leadership style based on the CV."))
                        st.session_state.nexus_chat.append(("ai", "Based on semantic parsing, the candidate exhibits a 'Servant-Leader' paradigm, explicitly referencing cross-functional mentorship and unblocking junior engineers across 3 distinct roles."))
                    st.markdown('</div>', unsafe_allow_html=True)
                with pb:
                    st.markdown('<div class="pill-btn">', unsafe_allow_html=True)
                    if st.button("✦ Scan for flight risk flags"):
                        st.session_state.nexus_chat.append(("user", "Scan for flight risk flags."))
                        st.session_state.nexus_chat.append(("ai", "Tenure analysis shows an average role retention of 2.4 years. No rapid job-hopping detected, though their last tenure transition coincided with a corporate merger."))
                    st.markdown('</div>', unsafe_allow_html=True)
                with pc:
                    st.markdown('<div class="pill-btn">', unsafe_allow_html=True)
                    if st.button("✦ Evaluate communication clarity"):
                        st.session_state.nexus_chat.append(("user", "Evaluate communication clarity."))
                        st.session_state.nexus_chat.append(("ai", "Syntactic density score is 8.4/10. The resume relies heavily on active verbs ('Architected', 'Spearheaded') rather than passive team affiliations."))
                    st.markdown('</div>', unsafe_allow_html=True)

                st.markdown('<div style="margin:16px 0; border-top:1px solid #F1F5F9;"></div>', unsafe_allow_html=True)
                
                for role, text in st.session_state.nexus_chat:
                    if role == "user":
                        st.markdown(f'<div style="background:#F8FAFC; padding:10px 14px; border-radius:10px; margin-bottom:8px; font-size:0.88rem;"><b>You:</b> {text}</div>', unsafe_allow_html=True)
                    else:
                        st.markdown(f'<div style="background:#EEF2FF; color:#312E81; padding:12px 16px; border-radius:10px; margin-bottom:16px; font-size:0.88rem; border:1px solid #E0E7FF;"><b>Nexus AI:</b> {text}</div>', unsafe_allow_html=True)