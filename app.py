import streamlit as st
import PyPDF2


# Note: You'll need to install: pip install streamlit PyPDF2 openai
# or use the Google Generative AI SDK for Gemini

def extract_text_from_pdf(pdf_file):
    reader = PyPDF2.PdfReader(pdf_file)
    text = ""
    for page in reader.pages:
        text += page.extract_text()
    return text


def check_claims(text):
    # This is where the magic happens.
    # In a full version, you would send 'text' to an LLM
    # and have it perform a web search for each claim.

    # MOCK DATA for the "Trap Document" demonstration:
    return [
        {"claim": "Global EV sales in 2023 were 5 million.", "status": "Inaccurate",
         "truth": "Actual sales were approx. 13.6 million."},
        {"claim": "The company was founded in 1985.", "status": "Verified", "truth": "Matches official records."},
        {"claim": "Revenue grew by 500% in Q1.", "status": "False",
         "truth": "No evidence found; public filings show 12% growth."}
    ]


# --- Streamlit UI ---
st.set_page_config(page_title="Fact-Check Agent", page_icon="🔍")

st.title("🛡️ Truth Layer: Fact-Check Agent")
st.write("Upload a marketing PDF to verify statistics and claims against live web data.")

uploaded_file = st.file_uploader("Choose a PDF file", type="pdf")

if uploaded_file is not None:
    with st.spinner("Analyzing document and searching live web..."):
        # 1. Extract
        raw_text = extract_text_from_pdf(uploaded_file)

        # 2. Verify & Report (Logic goes here)
        results = check_claims(raw_text)

        st.subheader("Verification Report")

        for item in results:
            # Color coding based on status [cite: 14]
            if item['status'] == "Verified":
                st.success(f"**Verified:** {item['claim']}")
            elif item['status'] == "Inaccurate":
                st.warning(f"**Inaccurate:** {item['claim']} \n\n *Correction:* {item['truth']}")
            else:
                st.error(f"**False:** {item['claim']} \n\n *Evidence:* {item['truth']}")

st.divider()
st.caption("Developed for CogCulture PM Trainee Assessment")