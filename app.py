import streamlit as st
from dotenv import load_dotenv
from chatbot import CyberGuardAssistant
from database import init_db, save_message, get_recent_messages
from pathlib import Path

load_dotenv()
st.set_page_config(page_title="CyberGuard AI", page_icon="🛡️", layout="centered")
st.markdown("""
<style>
.block-container {max-width: 900px; padding-top: 2rem;}
.main-title {font-size: 2.2rem; font-weight: 800; color: #4338ca;}
.sub-title {color: #64748b; margin-bottom: 1.5rem;}
div[data-testid="stChatMessage"] {border-radius: 14px;}
</style>
""", unsafe_allow_html=True)

st.markdown('<div class="main-title">🛡️ CyberGuard AI</div>', unsafe_allow_html=True)
st.markdown('<div class="sub-title">Your intelligent cybersecurity learning assistant | مساعدك الذكي للتوعية بالأمن السيبراني</div>', unsafe_allow_html=True)

init_db()
assistant = CyberGuardAssistant()

with st.sidebar:
    st.header("About / حول المشروع")
    st.write("CyberGuard AI explains cybersecurity concepts, common threats, and practical protection methods.")
    st.write("يساعدك على فهم مفاهيم الأمن السيبراني والتهديدات وطرق الحماية.")
    st.divider()
    st.subheader("Example questions")
    examples = [
        "What is phishing?",
        "كيف أحمي حساباتي من الاختراق؟",
        "Explain the difference between a virus and malware.",
        "ما وظيفة جدار الحماية؟"
    ]
    for example in examples:
        if st.button(example, use_container_width=True):
            st.session_state.pending_prompt = example
    st.caption("Educational use only. Do not share passwords or sensitive information.")

if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

prompt = st.chat_input("Ask a cybersecurity question... / اكتب سؤالك عن الأمن السيبراني")
if "pending_prompt" in st.session_state:
    prompt = st.session_state.pop("pending_prompt")

if prompt:
    st.session_state.messages.append({"role": "user", "content": prompt})
    save_message("user", prompt)
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Thinking... / جارٍ التفكير"):
            answer = assistant.answer(prompt, st.session_state.messages[:-1])
            st.markdown(answer)
    st.session_state.messages.append({"role": "assistant", "content": answer})
    save_message("assistant", answer)

with st.expander("Recent saved conversation / المحادثات المحفوظة"):
    rows = get_recent_messages(20)
    if not rows:
        st.caption("No saved messages yet.")
    else:
        for role, content, created_at in rows:
            label = "You" if role == "user" else "CyberGuard AI"
            st.markdown(f"**{label}** · {created_at}")
            st.write(content)
