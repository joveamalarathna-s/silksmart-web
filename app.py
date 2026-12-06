import streamlit as st
from google import genai
from google.genai import types
from PIL import Image
import io
import json
from datetime import datetime

st.set_page_config(
    page_title="SILK SMART | Sericulture Assistant",
    page_icon="🦋",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Original model references found inside the supplied APK.
TEACHABLE_MACHINE_MODELS = {
    "Silkworm model A": "https://teachablemachine.withgoogle.com/models/LSerI7x8L/",
    "Silkworm model B": "https://teachablemachine.withgoogle.com/models/jR-lp3szy/",
}
GEMINI_MODEL = "gemini-2.5-flash-lite"

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@500;600;700;800&display=swap');
html, body, [class*="css"] { font-family: 'DM Sans', sans-serif; }
.stApp { background: #f4f7f3; }
.block-container { padding-top: 1.6rem; padding-bottom: 3rem; max-width: 1440px; }
[data-testid="stSidebar"] { background: #102d27; }
[data-testid="stSidebar"] * { color: #edf7ef !important; }
.hero {
  background: linear-gradient(115deg,#103b30 0%,#17664c 58%,#83a95d 100%);
  padding: 2.1rem 2.3rem; border-radius: 24px; color: white;
  box-shadow: 0 14px 34px rgba(20,65,48,.13); margin-bottom: 1.4rem;
}
.hero h1 { font-family: Manrope,sans-serif; font-size: 2.25rem; font-weight: 800; margin: 0; color: white; }
.hero p { color: #e1f0e5; font-size: 1rem; margin: .5rem 0 0 0; }
.eyebrow { text-transform: uppercase; letter-spacing: .16em; font-size: .72rem; font-weight: 700; color: #d0e7d5; }
.metric {
  background: white; border: 1px solid #e5ece5; border-radius: 18px;
  padding: 1.1rem 1.25rem; min-height: 112px;
}
.metric .k { color:#708078; font-size:.82rem; font-weight:600; }
.metric .v { color:#173c30; font-family:Manrope,sans-serif; font-size:1.65rem; font-weight:800; margin-top:.35rem; }
.panel {
  background:white; border:1px solid #e5ece5; border-radius:20px;
  padding:1.35rem 1.45rem; margin-bottom:1rem;
}
.section-title { color:#163d30; font-family:Manrope,sans-serif; font-size:1.25rem; font-weight:800; }
.small-muted { color:#718078; font-size:.88rem; }
.stButton>button {
  background:#17664c; color:white; border:0; border-radius:12px;
  padding:.62rem 1.15rem; font-weight:700;
}
.stButton>button:hover { background:#104c39; color:white; }
div[data-testid="stFileUploader"] {
  background:#f8fbf8; border:1px dashed #9ab9a4; border-radius:16px; padding:1rem;
}
</style>
""", unsafe_allow_html=True)

with st.sidebar:
    st.markdown("## 🦋 SILK SMART")
    st.caption("SERICULTURE MANAGEMENT")
    page = st.radio(
        "NAVIGATION",
        ["Overview", "Disease Detection", "Disease Library", "Rearing Guide", "About"],
        label_visibility="visible",
    )
    st.divider()
    st.caption("Web prototype • Built with Streamlit")
    st.caption("AI results are suggestions, not a veterinary diagnosis.")

def hero(title, subtitle):
    st.markdown(
        f'<div class="hero"><div class="eyebrow">SMART SERICULTURE PLATFORM</div>'
        f'<h1>{title}</h1><p>{subtitle}</p></div>',
        unsafe_allow_html=True,
    )

def metric(label, value, note):
    st.markdown(
        f'<div class="metric"><div class="k">{label}</div>'
        f'<div class="v">{value}</div><div class="small-muted">{note}</div></div>',
        unsafe_allow_html=True,
    )

def ask_gemini(image: Image.Image, farmer_notes: str) -> str:
    api_key = st.secrets.get("GEMINI_API_KEY", "")
    if not api_key:
        raise RuntimeError(
            "GEMINI_API_KEY is not configured. Add it to Streamlit Secrets."
        )
    client = genai.Client(api_key=api_key)
    prompt = f"""
You are assisting a sericulture farmer. Review the uploaded silkworm or rearing-bed image.
Possible disease labels used by the existing SILK SMART app include:
- Pebrine
- Grasserie
- Flacherie
- Muscardine

Do not force a diagnosis. If the image is unclear, say so.
Return your answer in this exact structure:
1. Most likely observation
2. Possible disease (or 'Cannot determine from this image')
3. Visual evidence noticed
4. Suggested immediate precautions
5. What additional photo or information would help
6. Confidence: Low / Medium / High (do not invent a numeric accuracy)

Farmer notes: {farmer_notes if farmer_notes else "No additional notes."}

Important: This is a preliminary AI suggestion only. Do not claim laboratory confirmation.
"""
    response = client.models.generate_content(
        model=GEMINI_MODEL,
        contents=[prompt, image],
    )
    return response.text or "The AI service returned an empty response."

if page == "Overview":
    hero("A smarter way to care for silkworms", "Monitor rearing, review disease information and explore image-based assistance.")
    c1, c2, c3 = st.columns(3)
    with c1: metric("DISEASE LIBRARY", "04", "Common silkworm diseases")
    with c2: metric("AI ASSISTANCE", "Enabled*", "Gemini image review")
    with c3: metric("PLATFORM", "Web", "Streamlit prototype")
    st.markdown('<div class="panel"><div class="section-title">Welcome to SILK SMART</div><p class="small-muted">A digital companion for sericulture farmers. Use the navigation to review disease information, explore rearing guidance or upload an image for a preliminary AI review.</p></div>', unsafe_allow_html=True)
    left, right = st.columns([1.15, .85])
    with left:
        st.markdown('<div class="panel"><div class="section-title">What you can do</div><ul><li>Upload a silkworm or rearing-bed image for AI-assisted review</li><li>Read about Pebrine, Grasserie, Flacherie and Muscardine</li><li>Review basic rearing and hygiene guidance</li><li>Keep this prototype ready for later farmer records and admin modules</li></ul></div>', unsafe_allow_html=True)
    with right:
        st.markdown('<div class="panel"><div class="section-title">Important note</div><p class="small-muted">This first web version uses Gemini for an image-based second opinion. It does not yet reproduce the original Teachable Machine classifier. We should connect and validate the original models separately before claiming matching accuracy.</p></div>', unsafe_allow_html=True)

elif page == "Disease Detection":
    hero("Silkworm disease detection", "Upload a clear image and request an AI-assisted preliminary review.")
    col_img, col_form = st.columns([1, 1], gap="large")
    with col_img:
        st.markdown('<div class="panel"><div class="section-title">Upload image</div><p class="small-muted">Use a bright, focused image. Include the affected larvae or rearing bed clearly.</p>', unsafe_allow_html=True)
        uploaded = st.file_uploader("Choose a JPG or PNG image", type=["jpg", "jpeg", "png"])
        if uploaded:
            image = Image.open(uploaded).convert("RGB")
            st.image(image, caption="Selected image", use_container_width=True)
        else:
            image = None
        st.markdown('</div>', unsafe_allow_html=True)
    with col_form:
        st.markdown('<div class="panel"><div class="section-title">Farm observations</div>', unsafe_allow_html=True)
        notes = st.text_area("Additional observations (optional)", placeholder="Example: larvae are inactive, body colour changed, unusual smell...", height=140)
        st.info("The AI may be uncertain when the image is blurry, too dark or does not show the affected area.")
        run = st.button("✨ Analyse image", use_container_width=True, disabled=image is None)
        st.markdown('</div>', unsafe_allow_html=True)
        if run and image is not None:
            with st.spinner("Reviewing the image..."):
                try:
                    result = ask_gemini(image, notes)
                    st.session_state["last_result"] = result
                    st.session_state["last_image_name"] = uploaded.name
                    st.session_state["last_time"] = datetime.now().strftime("%d %b %Y, %I:%M %p")
                except Exception as e:
                    st.error(f"Could not complete the analysis: {e}")
    if st.session_state.get("last_result"):
        st.markdown('<div class="panel"><div class="section-title">Analysis result</div>', unsafe_allow_html=True)
        st.caption(f"Image: {st.session_state.get('last_image_name','')} • {st.session_state.get('last_time','')}")
        st.markdown(st.session_state["last_result"])
        st.warning("Preliminary AI output only. Confirm suspected disease with a sericulture expert or laboratory before taking major action.")
        st.markdown('</div>', unsafe_allow_html=True)

elif page == "Disease Library":
    hero("Disease reference library", "Quick reference for the four disease categories present in the original APK.")
    diseases = [
        ("Pebrine", "A serious silkworm disease associated with Nosema infection. Suspected cases require expert confirmation and strict hygiene."),
        ("Grasserie", "A viral disease that may cause swollen, fragile larvae and abnormal body appearance. Remove suspected affected larvae carefully."),
        ("Flacherie", "A disease condition often associated with digestive disturbance and bacterial or viral factors. Maintain clean beds and suitable rearing conditions."),
        ("Muscardine", "A fungal disease that can produce a white, powdery fungal growth on dead larvae. Reduce excess moisture and improve ventilation."),
    ]
    for name, desc in diseases:
        with st.expander(name, expanded=False):
            st.write(desc)
            st.caption("General educational information. Follow local sericulture department guidance for diagnosis and control.")

elif page == "Rearing Guide":
    hero("Silkworm rearing guide", "Basic reminders for a clean and stable rearing environment.")
    items = [
        ("Leaf quality", "Provide fresh, clean mulberry leaves suitable for the larval age."),
        ("Bed hygiene", "Keep rearing beds clean and remove leftover leaves and litter regularly."),
        ("Ventilation", "Maintain appropriate ventilation and avoid excessive moisture."),
        ("Observation", "Check larvae daily for unusual movement, colour changes or mortality."),
        ("Isolation", "Separate suspicious larvae and seek advice from a qualified sericulture officer."),
    ]
    for title, body in items:
        st.markdown(f'<div class="panel"><b style="color:#17664c">{title}</b><p class="small-muted">{body}</p></div>', unsafe_allow_html=True)

else:
    hero("About SILK SMART", "A web-based continuation concept for the supplied Android application.")
    st.markdown('<div class="panel"><div class="section-title">What was identified in the APK</div><ul><li>Teachable Machine model references: LSerI7x8L and jR-lp3szy</li><li>Gemini API endpoints include Gemini 2.5 Flash Lite</li><li>Firebase endpoint reference: dazzling-fire-7140.firebaseio.com</li><li>Disease image assets: Flacherie, Grasserie, Muscardine and Pebrine</li></ul></div>', unsafe_allow_html=True)
    st.markdown('<div class="panel"><div class="section-title">Integration status</div><p class="small-muted">This starter connects Gemini through a server-side API key. The APK’s exact earlier Gemini request code and API key were not recoverable from the available project material. The original Teachable Machine model URLs are recorded above, but their predictions must be wired into the web app and tested against labelled samples before the web version can be considered equivalent to the Android app.</p></div>', unsafe_allow_html=True)
