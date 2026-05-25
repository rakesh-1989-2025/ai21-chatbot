import streamlit as st
from openai import OpenAI
from dotenv import load_dotenv
import os

# ---------------- LOAD ENV ---------------- #
load_dotenv()

AI21_API_KEY = os.getenv('AI21_API_KEY')

# ---------------- AI21 CLIENT ---------------- #
client = OpenAI(
    api_key=AI21_API_KEY,
    base_url="https://api.ai21.com/studio/v1"
)

# ---------------- PAGE CONFIG ---------------- #
st.set_page_config(
    page_title="AI21 Chatbot",
    page_icon="🤖",
    layout="centered"
)

# ---------------- TITLE ---------------- #
st.title("🤖 AI21 Studio Chatbot")
st.markdown("Chatbot using AI21 Studio LLM")

# ---------------- SESSION STATE ---------------- #
if "messages" not in st.session_state:
    st.session_state.messages = []

# ---------------- DISPLAY CHAT ---------------- #
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# ---------------- USER INPUT ---------------- #
prompt = st.chat_input("Ask anything...")

if prompt:

    # Show user message
    st.chat_message("user").markdown(prompt)

    # Save user message
    st.session_state.messages.append(
        {
            "role": "user",
            "content": prompt
        }
    )

    # ---------------- AI RESPONSE ---------------- #
    with st.chat_message("assistant"):

        with st.spinner("Thinking..."):

            try:

                response = client.chat.completions.create(
                    model="jamba-large",
                    messages=st.session_state.messages,
                    temperature=0.7,
                    max_tokens=512
                )

                ai_response = response.choices[0].message.content

                st.markdown(ai_response)

                # Save AI response
                st.session_state.messages.append(
                    {
                        "role": "assistant",
                        "content": ai_response
                    }
                )

            except Exception as e:
                st.error(f"Error: {e}")