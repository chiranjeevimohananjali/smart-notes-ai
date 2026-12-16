import streamlit as st
from google import genai
import tempfile
import os

st.set_page_config(page_title="Smart Notes AI", page_icon="📚")
st.title("📚 Smart Notes Q&A Assistant")
st.write("Nee study notes PDF upload chesi, exam questions adugu!")

api_key = st.sidebar.text_input("Enter Gemini API Key", type="password")
uploaded_file = st.file_uploader("Upload your Notes (PDF)", type=["pdf"])
question = st.text_input("Nee question ikkada type cheyyi (e.g., Unit-2 important questions ivvu):")

if st.button("Get Answer"):
    if not api_key:
        st.warning("Munduga left sidebar lo nee Gemini API Key enter cheyyi!")
    elif not uploaded_file:
        st.warning("Munduga oka PDF file upload cheyyi!")
    elif not question:
        st.warning("Edaina question type cheyyi!")
    else:
        with st.spinner("Notes chadivi answer ready chestunna..."):
            try:
                client = genai.Client(api_key=api_key)
                with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp:
                    tmp.write(uploaded_file.getvalue())
                    tmp_path = tmp.name

                gemini_file = client.files.upload(file=tmp_path)
                response = client.models.generate_content(
                    model="gemini-3.5-flash-lite",
                    contents=[
                        gemini_file,
                        f"Answer this question clearly based on the uploaded notes in simple Telugu-English mix for B.Tech exam preparation: {question}"
                    ]
                )
                os.remove(tmp_path)
                st.subheader("📝 AI Answer:")
                st.markdown(response.text)
            except Exception as e:
                st.error(f"Error vachindi: {e}")