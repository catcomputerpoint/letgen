import streamlit as st
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate

def generate_letter(recipient, subject, tone, lines):
    prompt = "Generate a letter to {recipient} requesting {subject} in {tone} tone in {lines} lines"
    llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash")
    prompt_template = PromptTemplate(template=prompt, variables=["recipient", "subject", "tone", "lines"])

    llm_chain = prompt_template | llm
    response = llm_chain.invoke({
        "recipient": recipient,
        "subject": subject,
        "tone": tone,
        "lines": lines
    })
    return response.content

st.title("Letter Generator")

st.subheader("Generate a letter for any occasion")

recipient = st.text_input("Recipient", "Enter the recipient's name")
subject = st.text_input("Subject", "Enter your subject")
tone = st.text_input("Tone", "Enter the tone of the letter")
lines = st.number_input("Number of lines", min_value=1, max_value=20, value=10)

generate_btn = st.button("Generate")
if generate_btn:
    with st.spinner("Generating letter..."):
        response = generate_letter(recipient, subject, tone, lines)
        st.markdown(response)
