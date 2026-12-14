
import os

import streamlit as st
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

st.set_page_config(
    page_title="Akıllı Asistan",
    page_icon="🤖"
)

st.title("🤖 Akıllı Asistan")
st.write("Türkçe ve İngilizce konuşabilen yapay zekâ asistanı.")

api_key = os.getenv("OPENAI_API_KEY")

if not api_key:
    try:
        api_key = st.secrets["OPENAI_API_KEY"]
    except Exception:
        api_key = None

if not api_key:
    st.warning(
        "OpenAI API anahtarı bulunamadı. "
        "Lütfen uygulamanın Secrets ayarlarını kontrol edin."
    )
    st.stop()

client = OpenAI(api_key=api_key)

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt := st.chat_input("Mesajını yaz..."):
    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })

    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Yanıt hazırlanıyor..."):
            response = client.responses.create(
                model="gpt-4.1-mini",
                instructions=(
                    "You are a helpful assistant. "
                    "Reply in the same language as the user."
                ),
                input=st.session_state.messages
            )

            answer = response.output_text
            st.markdown(answer)

    st.session_state.messages.append({
        "role": "assistant",
        "content": answer
    })
