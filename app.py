import streamlit as st
from google import genai
from PIL import Image
from datetime import datetime, date
import pandas as pd

st.set_page_config(page_title="SILK SMART | Sericulture Intelligence", page_icon="🦋", layout="wide")

# ---------- Theme ----------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@500;600;700;800&display=swap');
:root { --bg:#071b16; --panel:#102b23; --panel2:#15382d; --line:rgba(207,235,214,.12); --mint:#b7e3b9; --green:#70b77e; --muted:#9ab4a5; --white:#eff8f0; }
html, body, [class*="css"] { font-family:'DM Sans',sans-serif; }
.stApp { background:radial-gradient(ellipse at 78% 0%, #1a4935 0%, #0a241c 40%, #061711 100%); color:var(--white); }
.block-container { max-width:1500px; padding-top:1.25rem; padding-bottom:2.5rem; }
[data-testid="stSidebar"] { background:linear-gradient(180deg,#0d2a21,#071b16); border-right:1px solid var(--line); }
[data-testid="stSidebar"] * { color:#e9f4eb; }
[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p { color:#a9c1b0; }
h1,h2,h3 { font-family:'Manrope',sans-serif !important; color:#f1faf2 !important; }
p, label, span { color:inherit; }
div[data-testid="stMetric"] { background:linear-gradient(145deg,rgba(31,76,55,.86),rgba(13,42,32,.94)); border:1px solid var(--line); padding:16px 18px; border-radius:17px; box-shadow:0 10px 28px rgba(0,0,0,.12); }
div[data-testid="stMetric"] label { color:#b7d0bd !important; }
div[data-testid="stMetric"] [data-testid="stMetricValue"] { color:#f4fff4 !important; font-family:'Manrope',sans-serif; }
div[data-testid="stMetricDelta"] { color:#9ce0a6 !important; }
.card { background:linear-gradient(145deg,rgba(22,58,44,.94),rgba(12,37,29,.96)); border:1px solid var(--line); border-radius:18px; padding:18px 20px; box-shadow:0 12px 28px rgba(0,0,0,.13); margin-bottom:14px; }
.card-title { font-family:'Manrope',sans-serif; font-size:1.02rem; font-weight:800; color:#eaf8ec; margin-bottom:8px; }
.muted { color:#9eb9a7; font-size:.87rem; }
.big-number { font-family:'Manrope',sans-serif; font-size:1.9rem; font-weight:800; color:#f2fff1; }
.pill { display:inline-block; border-radius:99px; padding:4px 10px; font-size:.72rem; font-weight:700; background:rgba(112,183,126,.16); color:#b9edbf; border:1px solid rgba(112,183,126,.22); }
.hero { border-radius:22px; padding:24px 28px; margin-bottom:18px; background:linear-gradient(105deg,rgba(12,54,39,.95),rgba(37,93,57,.8)), radial-gradient(circle at 90% 30%,#8dbd69,transparent 35%); border:1px solid rgba(210,245,211,.18); box-shadow:0 16px 36px rgba(0,0,0,.18); }
.hero-kicker { color:#c3e6c6; text-transform:uppercase; letter-spacing:.16em; font-size:.68rem; font-weight:800; }
.hero-title { font-family:'Manrope',sans-serif; font-size:2rem; line-height:1.2; font-weight:800; color:#fff; margin-top:7px; }
.hero-sub { color:#d0e7d4; margin-top:7px; }
.stButton>button { border-radius:11px; border:1px solid rgba(181,226,186,.25); background:linear-gradient(120deg,#397d4e,#5b9b61); color:white; font-weight:700; }
.stButton>button:hover { border-color:#c1e8c2; color:white; background:#397d4e; }
.stTextInput input, .stTextArea textarea, .stSelectbox div[data-baseweb="select"] { background:#102b23 !important; color:#f2fff2 !important; border-color:#315744 !important; }
[data-testid="stFileUploader"] { background:rgba(12,37,29,.8); border:1px dashed #5e9870; border-radius:15px; padding:10px; }
hr { border-color:var(--line); }
</style>
""", unsafe_allow_html=True)

# ---------- Helpers ----------
def card_open(title, subtitle=""):
    st.markdown(f'<div class="card"><div class="card-title">{title}</div><div class="muted">{subtitle}</div>', unsafe_allow_html=True)

def card_close():
    st.markdown("</div>", unsafe_allow_html=True)

def gemini_review(img, notes):
    key = st.secrets.get("GEMINI_API_KEY", "")
    if not key:
        raise RuntimeError("Gemini API key set pannala. Streamlit app Settings → Secrets-la GEMINI_API_KEY add pannunga.")
    client = genai.Client(api_key=key)
    prompt = f"""
You are an image-review assistant for sericulture. Examine this image carefully.
Potential silkworm disease categories used by this project: Pebrine, Grasserie, Flacherie, Muscardine.
Do not force a diagnosis. If the image is not suitable or evidence is insufficient, clearly say cannot determine.
Reply with:
- Visible observations
- Possible category (or cannot determine)
- Evidence and uncertainty
- Safe immediate hygiene precautions
- What clearer image/details are needed
- Confidence: Low, Medium, or High
Farmer notes: {notes or 'None'}
Do not claim laboratory confirmation. This is an educational preliminary screening only.
"""
    result = client.models.generate_content(model="gemini-3.5-flash-lite", contents=[prompt, img])
    return result.text or "No response returned."

# ---------- Sidebar ----------
with st.sidebar:
    st.markdown("## 🦋 SILK SMART")
    st.caption("SERICULTURE INTELLIGENCE")
    st.markdown("---")
    page = st.radio("WORKSPACE", ["Dashboard", "AI Disease Detection", "Disease Library", "Rearing Management", "Production & Records", "About"], label_visibility="visible")
    st.markdown("---")
    st.markdown('<span class="pill">WEB VERSION 2.0 • PROTOTYPE</span>', unsafe_allow_html=True)
    st.caption("AI outputs are preliminary suggestions. Confirm suspected disease with a sericulture expert.")

# ---------- Dashboard ----------
if page == "Dashboard":
    st.markdown('<div class="hero"><div class="hero-kicker">SMART SERICULTURE PLATFORM</div><div class="hero-title">Healthy silkworms. Better harvests.</div><div class="hero-sub">A connected workspace for disease awareness, rearing practices and cocoon production.</div></div>', unsafe_allow_html=True)
    top = st.columns([2.2,1])
    with top[0]:
        st.markdown("### Farm overview")
        st.caption("Illustrative dashboard values — replace with live farm records when database integration is added.")
    with top[1]:
        st.markdown(f'<div style="text-align:right;color:#b7d0bd;padding-top:10px">TODAY<br><b style="color:#f2fff2">{date.today().strftime("%d %b %Y")}</b></div>', unsafe_allow_html=True)
    m = st.columns(4)
    m[0].metric("Rearing batches", "08", "2 active")
    m[1].metric("Larval beds", "24", "Illustrative")
    m[2].metric("Cocoon yield", "126 kg", "Sample record")
    m[3].metric("Rearing health", "86/100", "Demo indicator")
    left, right = st.columns([1.35,1])
    with left:
        card_open("🌿 Rearing activity", "Sample activity summary")
        st.markdown("**Active batches**")
        st.progress(0.72, text="Batch A • 72% of rearing cycle")
        st.progress(0.48, text="Batch B • 48% of rearing cycle")
        st.progress(0.25, text="Batch C • 25% of rearing cycle")
        card_close()
        card_open("📈 Weekly observations", "Example record trend — not live sensor data")
        df = pd.DataFrame({"Day":["Mon","Tue","Wed","Thu","Fri","Sat","Sun"],"Observations":[5,7,6,9,8,11,10]})
        st.line_chart(df.set_index("Day"), height=190)
        card_close()
    with right:
        card_open("🌡️ Environment monitor", "Enter real readings in the monitoring workflow when connected")
        a,b = st.columns(2)
        a.metric("Temperature", "27°C", "Sample value")
        b.metric("Humidity", "78%", "Sample value")
        st.caption("These are illustrative values, not readings from a connected sensor.")
        card_close()
        card_open("🔔 Quick reminders", "General rearing checklist")
        for item in ["Check mulberry leaf freshness", "Inspect larvae for unusual symptoms", "Clean rearing beds", "Record temperature and humidity"]:
            st.markdown(f"• {item}")
        card_close()
    card_open("🧪 Disease watch", "Quick access to the four disease categories referenced in the original APK")
    dcols = st.columns(4)
    for col, name in zip(dcols, ["Pebrine","Grasserie","Flacherie","Muscardine"]):
        with col:
            st.markdown(f'<div class="card" style="padding:13px;margin:0"><b>{name}</b><br><span class="muted">View reference details</span></div>', unsafe_allow_html=True)
    card_close()

# ---------- Detection ----------
elif page == "AI Disease Detection":
    st.markdown('<div class="hero"><div class="hero-kicker">AI-ASSISTED SCREENING</div><div class="hero-title">Silkworm disease detection</div><div class="hero-sub">Upload a clear photo for a preliminary AI review. The system must not be treated as a confirmed diagnosis.</div></div>', unsafe_allow_html=True)
    c1,c2 = st.columns([1,1], gap="large")
    with c1:
        card_open("📷 Upload a photo", "Use a focused, well-lit image showing the affected larvae or rearing bed.")
        up = st.file_uploader("Choose image", type=["jpg","jpeg","png"])
        img = Image.open(up).convert("RGB") if up else None
        if img:
            st.image(img, use_container_width=True)
        card_close()
    with c2:
        card_open("📝 Farm observations", "Add symptoms or changes you have noticed.")
        notes = st.text_area("Observation notes", placeholder="Example: larvae inactive, body colour changed, unusual mortality...", height=130)
        st.info("Blurry, dark or distant photos can reduce the reliability of AI observations.")
        run = st.button("✨ Analyse photo", disabled=img is None, use_container_width=True)
        card_close()
        if run and img:
            with st.spinner("AI is reviewing the image..."):
                try:
                    st.session_state["silk_result"] = gemini_review(img, notes)
                    st.session_state["silk_img"] = up.name
                except Exception as e:
                    st.error(str(e))
    if st.session_state.get("silk_result"):
        card_open("🔎 AI review result", f"Image: {st.session_state.get('silk_img','')}")
        st.markdown(st.session_state["silk_result"])
        st.warning("Preliminary AI assistance only. Confirm with a qualified sericulture officer or laboratory before disease-control decisions.")
        card_close()

# ---------- Library ----------
elif page == "Disease Library":
    st.markdown('<div class="hero"><div class="hero-kicker">KNOWLEDGE CENTRE</div><div class="hero-title">Silkworm disease library</div><div class="hero-sub">Reference categories identified in the supplied SILK SMART APK.</div></div>', unsafe_allow_html=True)
    entries = [
        ("Pebrine","A serious silkworm disease associated with microsporidian infection. Suspected cases need expert or laboratory confirmation."),
        ("Grasserie","A viral disease that may be associated with swollen, fragile larvae and abnormal body appearance."),
        ("Flacherie","A disease condition associated with digestive disturbance and multiple possible infectious or environmental factors."),
        ("Muscardine","A fungal disease that may show fungal growth on affected or dead larvae; moisture and hygiene management are important."),
    ]
    for name,desc in entries:
        with st.expander(name):
            st.write(desc)
            st.caption("General educational summary. Follow local sericulture department guidance.")

# ---------- Rearing ----------
elif page == "Rearing Management":
    st.markdown('<div class="hero"><div class="hero-kicker">FARM WORKFLOW</div><div class="hero-title">Rearing management</div><div class="hero-sub">Simple daily checks for a cleaner and more consistent rearing process.</div></div>', unsafe_allow_html=True)
    tasks = ["Check fresh mulberry leaves before feeding","Inspect larvae and note unusual symptoms","Remove leftover leaves and litter","Check and record room temperature and humidity","Keep suspected affected larvae separate and seek expert advice"]
    for i,t in enumerate(tasks):
        st.checkbox(t, key=f"task_{i}")

# ---------- Production ----------
elif page == "Production & Records":
    st.markdown('<div class="hero"><div class="hero-kicker">FARM RECORDS</div><div class="hero-title">Production & records</div><div class="hero-sub">A starter area for batch-wise cocoon yield and expense tracking.</div></div>', unsafe_allow_html=True)
    card_open("Add a sample production record", "Records are held only in this session in this prototype; persistent database storage is not connected yet.")
    with st.form("production_form"):
        batch = st.text_input("Batch name", placeholder="Example: Batch A")
        weight = st.number_input("Cocoon weight (kg)", min_value=0.0, step=0.5)
        expenses = st.number_input("Expenses (₹)", min_value=0.0, step=100.0)
        submitted = st.form_submit_button("Save session record")
    if submitted:
        st.success(f"Session record added: {batch or 'Unnamed batch'} • {weight:.1f} kg • ₹{expenses:,.0f}")
    card_close()

# ---------- About ----------
else:
    st.markdown('<div class="hero"><div class="hero-kicker">PROJECT INFORMATION</div><div class="hero-title">About SILK SMART</div><div class="hero-sub">A redesigned web prototype based on the supplied Android application.</div></div>', unsafe_allow_html=True)
    card_open("Existing APK references")
    st.markdown("- Teachable Machine model references: `LSerI7x8L` and `jR-lp3szy`  \n- Gemini model endpoint referenced by the app: `gemini-2.5-flash-lite`  \n- Firebase endpoint reference: `dazzling-fire-7140.firebaseio.com`  \n- Disease categories: Pebrine, Grasserie, Flacherie and Muscardine")
    card_close()
    card_open("Current implementation status")
    st.markdown("- Premium dark-green dashboard layout implemented.  \n- Gemini image review is available after adding an API key in Streamlit Secrets.  \n- Original Teachable Machine classifiers are not yet connected to the prediction workflow.  \n- Firebase authentication and persistent database are not yet connected.  \n- Dashboard metrics are clearly illustrative placeholders, not live farm data.")
    card_close()
