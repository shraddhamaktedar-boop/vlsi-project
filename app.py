from langchain_community.llms import Ollama
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
import streamlit as st

# ---------------- Page Configuration ----------------
st.set_page_config(
    page_title="Question Answering System",
    page_icon="🤖",
    layout="centered"
)

# ---------------- Prompt ----------------
prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            "You are a helpful AI assistant. Answer the user's questions clearly and accurately."
        ),
        (
            "user",
            "Question: {question}"
        )
    ]
)

# ---------------- UI ----------------
st.title("What Would You Like to Ask Me Today?")

question = st.text_input(
    "Enter your question:",
    placeholder="Type your question here..."
)

# ---------------- LLM ----------------
llm = Ollama(model="gemma2:2b")

# ---------------- Output Parser ----------------
output_parser = StrOutputParser()

# ---------------- Chain ----------------
chain = prompt | llm | output_parser

# ---------------- Response ----------------
if question:
    with st.spinner("Generating answer..."):
        try:
            response = chain.invoke({"question": question})

            st.success("Answer Generated Successfully!")

            st.markdown("### Answer")
            st.write(response)

        except Exception as e:
            st.error(f"Error: {e}")