# SILK SMART — Streamlit web prototype

## Run locally
1. Install Python 3.10 or newer.
2. Open a terminal in this folder.
3. Install dependencies:
   `pip install -r requirements.txt`
4. Create `.streamlit/secrets.toml` and add your Gemini API key:
   `GEMINI_API_KEY = "YOUR_KEY"`
5. Start:
   `streamlit run app.py`

## Deploy with GitHub + Streamlit Community Cloud
1. Push `app.py`, `requirements.txt`, and this README to a GitHub repository.
2. Do NOT upload `.streamlit/secrets.toml` or any API key.
3. In Streamlit Community Cloud, select the repository and `app.py`.
4. Add `GEMINI_API_KEY` under App Settings → Secrets.

## Important technical notes
- This is a first web prototype, not a verified copy of the Android APK.
- The supplied APK contains references to Teachable Machine models:
  - https://teachablemachine.withgoogle.com/models/LSerI7x8L/
  - https://teachablemachine.withgoogle.com/models/jR-lp3szy/
- The APK also references the Gemini `gemini-2.5-flash-lite` endpoint.
- This starter uses Gemini for preliminary image review. It does NOT yet run the original Teachable Machine classifier.
- AI output is not a confirmed diagnosis. Validate with a sericulture expert and labelled test images.
- Firebase integration is intentionally not activated; obtain authorized project credentials and database rules before connecting it.
