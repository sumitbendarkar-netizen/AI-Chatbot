import streamlit as st
from chatbot import Chatbot

st.set_page_config(page_title="WelBot | AI Chatbot", page_icon="💬", layout="centered")
st.title("💬 WelBot — AI Chatbot")
st.caption("A local intent-based assistant. No API key or internet connection required.")
if "bot" not in st.session_state: st.session_state.bot = Chatbot()
if st.button("Reset conversation", use_container_width=False):
    st.session_state.bot.reset()
    st.rerun()
for item in st.session_state.bot.history:
    with st.chat_message(item["role"]):
        st.write(item["text"])
prompt = st.chat_input("Type a message…")
if prompt:
    st.session_state.bot.history.append({"role":"user","text":prompt})
    # respond() also logs the user turn; remove duplicate user entry.
    answer = st.session_state.bot.respond(prompt)
    st.session_state.bot.history.pop(-3)
    with st.chat_message("user"): st.write(prompt)
    with st.chat_message("assistant"): st.write(answer)
