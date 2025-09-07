import streamlit as st
import pandas as pd
import os
from dotenv import load_dotenv
from openai import OpenAI

# Load API key
load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

st.set_page_config(page_title="AI Assistant", layout="wide")
st.title("🤖 AI Assistant")

uploaded_files = st.file_uploader(
    "Upload documents (CSV, TXT, MD)", type=["csv", "txt", "md"], accept_multiple_files=True
)

consolidated_text = ""
for uploaded_file in uploaded_files:
    if uploaded_file.type == "text/plain" or uploaded_file.type == "text/markdown":
        consolidated_text += uploaded_file.read().decode("utf-8") + "\n\n"
    elif uploaded_file.type == "text/csv":
        df = pd.read_csv(uploaded_file)
        consolidated_text += df.to_string() + "\n\n"

# Display preview
if consolidated_text:
    with st.expander("📄 Preview Consolidated Text"):
        st.text_area("Data Preview", consolidated_text[:2000], height=200)

query = st.text_input("Ask a question about the documents:")

if st.button("Generate Summary/Answer") and consolidated_text:
    with st.spinner("Generating response..."):
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "You are an AI assistant that summarizes and explains uploaded data."},
                {"role": "user", "content": f"Here is the text:\n{consolidated_text}\n\nQuestion: {query}"}
            ],
            max_tokens=400
        )
        answer = response.choices[0].message.content
        st.subheader("📝 AI Response")
        st.write(answer)
