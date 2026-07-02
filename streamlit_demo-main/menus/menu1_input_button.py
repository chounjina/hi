import streamlit as st

from chatbot import get_chat_response
from ui import render_bubble

def render(api_key: str | None) -> None:
    st.title("⚡ JARVIS INTERFACE v1.0")
    st.write("음성 입력 대기 중... 명령을 입력하십시오, 선생님.")

    st.divider()
    st.subheader("📡 COMM CHANNEL OPEN")

    message = st.text_input(
        "메시지를 입력하세요.",
        placeholder="예: 자비스, 현재 시스템 상태를 보고해.",
        key="step1_message",
    )

    if st.button("전송", key="step1_send"):
        if not message.strip():
            st.warning("메시지를 먼저 입력해 주세요.")
        else:
            try:
                reply = get_chat_response(message, api_key=api_key)
            except ValueError as e:
                st.error(str(e))
            else:
                render_bubble("user", message)
                render_bubble("bot", reply)
