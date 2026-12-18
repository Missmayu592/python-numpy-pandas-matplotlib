from dotenv import load_dotenv
from langchain_core.prompts import load_prompt
from langchain_google_genai import ChatGoogleGenerativeAI
import streamlit as st

load_dotenv()

# Initialize Gemini model
model = ChatGoogleGenerativeAI(model="gemini-3.8-flash")
model = ChatGoogleGenerativeAI(model="gemini-3.8-flash")

st.header("Research Tool")
template = load_prompt("template.json")

paper_input = st.selectbox(
    "Select Research Paper Name",
    [
        "Attention Is All You Need",
        "BERT: Pre-training of Deep Bidirectional Transformers",
        "GPT-3: Language Models are Few-Shot Learners",
        "Diffusion Models Beat GANs on Image Synthesis",
    ],
)

style_input = st.selectbox(
    "Select Explanation Style",
    ["Beginner-Friendly", "Technical", "Code-Oriented", "Mathematical"],
)

length_input = st.selectbox(
    "Select Explanation Length",
    [
        "Short (1-2 paragraphs)",
        "Medium (3-5 paragraphs)",
        "Long (detailed explanation)",
    ],
)

user_input = st.text_input("Enter additional instructions (optional)")



if st.button("Summarize"):
  chain = template | model
  # Fixed: Added curly braces {} to pass a valid dictionary
  result = chain.invoke({
      "paper_input": paper_input,
      "style_input": style_input,
      "length_input": length_input,
      # Include 'user_input': user_input if your template.json expects it
  })
  st.write(result.content)
