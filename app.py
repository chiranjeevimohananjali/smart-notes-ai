import streamlit as st
from google import genai
import tempfile
import os

st.set_page_config(page_title="Smart Notes AI", page_icon="📚")
st.title("📚 Smart Notes AI Study Assistant")
st.write("Nee B.Tech notes PDF upload chesi Q&A, Exam Answers, MCQs, leda Quick Summary generate chesko!")

api_key = st.secrets["GEMINI_API_KEY"]
uploaded_file = st.file_uploader("Upload your Notes (PDF)", type=["pdf"])

mode = st.selectbox(
    "Em kavali select cheyyi:",
    [
        "Ask a Question (Q&A)",
        "Exam Answers (2, 5 & 10 Marks Format)",
        "Generate MCQs (Practice Quiz)",
        "Quick Revision Summary"
    ]
)

topic = st.text_input("Specific Topic / Unit name (optional — empty ga unchithe motham PDF nundi chesthundi):")

if st.button("Generate"):
    if not uploaded_file:
        st.warning("Munduga oka PDF file upload cheyyi!")
    else:
        with st.spinner("Notes analyze chestunna..."):
            try:
                client = genai.Client(api_key=api_key)
                with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp:
                    tmp.write(uploaded_file.getvalue())
                    tmp_path = tmp.name

                gemini_file = client.files.upload(file=tmp_path)

                if mode == "Ask a Question (Q&A)":
                    prompt = f"Answer this clearly from the uploaded notes in simple Telugu-English mix for B.Tech exam preparation: {topic or 'Summarize the key concepts'}"
                elif mode == "Exam Answers (2, 5 & 10 Marks Format)":
                    prompt = f"Based on the uploaded notes on '{topic or 'all key topics'}', generate structured university exam answers: 3 two-mark questions with crisp English definitions, 2 five-mark questions with bullet points, and 1 ten-mark detailed answer with real-life examples and simple Telugu-English explanation."
                elif mode == "Generate MCQs (Practice Quiz)":
                    prompt = f"Create 10 multiple-choice questions (MCQs) with 4 options (A, B, C, D) from the uploaded notes on '{topic or 'all topics'}'. Provide the Correct Answer Key with a 1-line explanation at the bottom."
                else:
                    prompt = f"Create a crisp 1-page last-minute exam revision summary with key formulas, definitions, and bullet points from the uploaded notes on '{topic or 'the full document'}'."

                response = client.models.generate_content(
                    model="gemini-3.5-flash-lite",
                    contents=[gemini_file, prompt]
                )
                os.remove(tmp_path)
                st.subheader(f"📝 {mode}:")
                st.markdown(response.text)
            except Exception as e:
                st.error(f"Error vachindi: {e}")
