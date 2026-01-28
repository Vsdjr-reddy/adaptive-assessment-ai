import streamlit as st
import requests
import tempfile
import uuid
import time

from app.services.pdf_parser import extract_questions_from_pdf
from app.services.concept_extractor import extract_concepts

# ---------------- CONFIG ----------------
st.set_page_config(page_title="Adaptive Assessment AI", layout="wide")
BACKEND_URL = "http://127.0.0.1:8001"

# ---------------- GLOBAL CSS ----------------
st.markdown("""
<style>
.profile-pic img {
    border-radius: 50%;
    object-fit: cover;
}
</style>
""", unsafe_allow_html=True)
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #f5f7fa, #c3cfe2);
}

div[data-testid="metric-container"] {
    background: linear-gradient(135deg, #667eea, #764ba2);
    padding: 15px;
    border-radius: 14px;
    color: white;
    box-shadow: 0 6px 14px rgba(0,0,0,0.2);
}

div[data-testid="metric-container"] label,
div[data-testid="metric-container"] div {
    color: white !important;
}

.stProgress > div > div > div {
    background-image: linear-gradient(90deg, #00c6ff, #0072ff);
}

.subject-card {
    background: white;
    border-radius: 18px;
    padding: 20px;
    text-align: center;
    box-shadow: 0 6px 16px rgba(0,0,0,0.1);
}

.subject-number {
    font-size: 26px;
    font-weight: 700;
    margin-bottom: 12px;
}

.vertical-bar {
    height: 180px;
    border-radius: 14px;
    display: flex;
    align-items: flex-end;
    justify-content: center;
    margin-bottom: 10px;
}

.bar-fill {
    width: 100%;
    border-radius: 14px;
    color: white;
    font-weight: 600;
    padding-bottom: 8px;
}

.stat-card {
    background: white;
    border-radius: 16px;
    padding: 18px;
    box-shadow: 0 6px 14px rgba(0,0,0,0.08);
}

.stat-title {
    font-size: 14px;
    color: #777;
}

.stat-value {
    font-size: 28px;
    font-weight: 700;
}

.stat-sub {
    font-size: 13px;
    font-weight: 500;
}

.up { color: #2e7d32; }
.down { color: #c62828; }
</style>
""", unsafe_allow_html=True)

# ---------------- SESSION STATE ----------------
defaults = {
    "logged_in": False,
    "page": "dashboard",
    "question_bank": [],
    "weak_concepts": [],
    "ai_mcqs": [],
    "ai_answers": {},
    "score": None,
    "start_time": None,
    "duration": 300,
}
for k, v in defaults.items():
    if k not in st.session_state:
        st.session_state[k] = v

# ---------------- LOGIN ----------------
VALID_EMAIL = "vsdjrreddy@gmail.com"
VALID_PASSWORD = "123456"

if not st.session_state.logged_in:
    st.title("Student Login")

    email = st.text_input("Email")
    password = st.text_input("Password", type="password")

    if st.button("Login"):
        if email == VALID_EMAIL and password == VALID_PASSWORD:
            st.session_state.logged_in = True
            st.rerun()
        else:
            st.error("Invalid credentials")

    st.stop()

# ---------------- SIDEBAR ----------------
with st.sidebar:
    st.image("profile1.png", width=60)
    st.markdown("**VSDJR**")
    st.markdown("vsdjrreddy@gmail.com")
    st.markdown("---")

    if st.button("Dashboard"):
        st.session_state.page = "dashboard"
    if st.button("Upload Answers"):
        st.session_state.page = "upload"
    if st.button("AI Quiz"):
        st.session_state.page = "ai"
    if st.button("Results"):
        st.session_state.page = "results"
    if st.button("Logout"):
        st.session_state.clear()
        st.rerun()

# ==================================================
# ================= PAGE ROUTER ====================
# ==================================================

page = st.session_state.page

# ---------------- DASHBOARD ----------------
if page == "dashboard":
    st.header("🎯 Adaptive Assessment Dashboard")

    c1, c2, c3 = st.columns(3)
    c1.metric("Weak Concepts", len(st.session_state.weak_concepts))
    c2.metric("Last Score", st.session_state.score if st.session_state.score else "-")
    c3.metric("Attempts", 1)

    st.subheader("📊 Learning Progress (Demo)")
    p1, p2, p3 = st.columns(3)
    p1.progress(0.45)
    p2.progress(0.70)
    p3.progress(0.30)

    st.markdown("### 🚀 Overall Performance")
    st.progress(0.55)

    st.markdown("## 🧬 NEET Subject Performance")

    s1, s2, s3, s4 = st.columns(4)

    def subject_card(percent, label, bg, fg):
        return f"""
        <div class="subject-card">
            <div class="subject-number">{percent}%</div>
            <div class="vertical-bar" style="background:{bg};">
                <div class="bar-fill" style="height:{percent}%; background:{fg};">
                    {label}
                </div>
            </div>
            <b>{label}</b>
        </div>
        """

    s1.markdown(subject_card(62, "Physics", "#e3f2fd", "#2196f3"), unsafe_allow_html=True)
    s2.markdown(subject_card(74, "Chemistry", "#e8f5e9", "#4caf50"), unsafe_allow_html=True)
    s3.markdown(subject_card(81, "Botany", "#fff8e1", "#ff9800"), unsafe_allow_html=True)
    s4.markdown(subject_card(69, "Zoology", "#fce4ec", "#e91e63"), unsafe_allow_html=True)

    st.markdown("## 📈 Performance Statistics")

    a1, a2, a3, a4 = st.columns(4)

    def stat(title, value, sub, cls):
        return f"""
        <div class="stat-card">
            <div class="stat-title">{title}</div>
            <div class="stat-value">{value}</div>
            <div class="stat-sub {cls}">{sub}</div>
        </div>
        """

    a1.markdown(stat("Tests Attempted", "18", "▲ +3 this month", "up"), unsafe_allow_html=True)
    a2.markdown(stat("Improvement Rate", "+12%", "▲ steady growth", "up"), unsafe_allow_html=True)
    a3.markdown(stat("Accuracy", "71%", "▲ better than last test", "up"), unsafe_allow_html=True)
    a4.markdown(stat("Avg Time / Test", "42 min", "▼ slightly slow", "down"), unsafe_allow_html=True)

# ---------------- UPLOAD ANSWERS ----------------
elif page == "upload":
    st.header("Upload Answered Question Paper")

    pdf = st.file_uploader("Upload PDF", type=["pdf"])
    if pdf:
        with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp:
            tmp.write(pdf.read())
            path = tmp.name

        questions = extract_questions_from_pdf(path)

        bank, weak = [], []
        for q in questions:
            concepts = extract_concepts(q)
            weak.extend(concepts)
            bank.append({
                "id": str(uuid.uuid4()),
                "text": q,
                "concepts": concepts
            })

        st.session_state.question_bank = bank
        st.session_state.weak_concepts = list(set(weak))
        st.session_state.ai_mcqs = []
        st.session_state.ai_answers = {}
        st.session_state.score = None

        st.success("Answer sheet analyzed")
        st.warning(f"Weak Concepts: {st.session_state.weak_concepts}")

# ---------------- AI QUIZ ----------------
elif page == "ai":
    if not st.session_state.weak_concepts:
        st.warning("No weak concepts detected yet")
        st.stop()

    if not st.session_state.ai_mcqs:
        res = requests.post(
            f"{BACKEND_URL}/ai-generate",
            json={"concepts": st.session_state.weak_concepts}
        )
        st.session_state.ai_mcqs = res.json()["questions"]
        st.session_state.start_time = time.time()

    remaining = st.session_state.duration - int(time.time() - st.session_state.start_time)
    st.info(f"Time left: {max(0, remaining)} seconds")

    st.header("AI Adaptive MCQ Test")

    for i, q in enumerate(st.session_state.ai_mcqs):
        st.markdown(f"**Q{i+1}. {q['question']}**")
        st.session_state.ai_answers[i] = st.radio(
            "",
            q["options"],
            index=None,
            key=f"ai_q_{i}"
        )

    if st.button("Submit AI Test"):
        score = 0
        for i, q in enumerate(st.session_state.ai_mcqs):
            if st.session_state.ai_answers.get(i) == q["answer"]:
                score += 1

        st.session_state.score = score
        st.session_state.page = "results"

# ---------------- RESULTS ----------------
elif st.session_state.page == "results":
    st.header("📈 Results Summary")

    # 🔒 SAFETY FIX: ensure initial_score exists
    if "initial_score" not in st.session_state or st.session_state.initial_score is None:
        # fallback demo-safe baseline
        st.session_state.initial_score = max(
            int(len(st.session_state.ai_mcqs) * 2.5),  # scales with quiz size
            5
        )
    total = len(st.session_state.ai_mcqs)
    ai_score = st.session_state.score or 0
    initial = st.session_state.initial_score or 0

    improvement = ai_score - (initial // 4)  # scaled comparison
    accuracy = int((ai_score / total) * 100) if total else 0

    r1, r2, r3, r4 = st.columns(4)
    r1.metric("Initial Score", initial)
    r2.metric("AI Quiz Score", f"{ai_score} / {total}")
    r3.metric("Accuracy", f"{accuracy}%")
    r4.metric("Improvement", f"+{max(0, improvement)}", delta="Positive")

    st.markdown("---")

    st.subheader("🧠 Concept-Level Diagnosis")
    if st.session_state.weak_concepts:
        for c in st.session_state.weak_concepts:
            st.write(f"• Needs improvement in **{c}**")
    else:
        st.success("No weak concepts remaining 🎉")

    st.markdown("---")

    st.subheader("✅ AI Feedback Summary")
    st.write("""
    - Adaptive quiz focused on your weak areas  
    - Performance shows upward trend  
    - Recommended revision before next attempt  
    """)