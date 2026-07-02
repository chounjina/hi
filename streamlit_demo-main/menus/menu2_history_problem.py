import streamlit as st

from chatbot import get_chat_response
from ui import render_history

def render(api_key: str | None) -> None:
    st.title("⚠️ MEMORY MODULE OFFLINE")

    st.divider()
    st.subheader("📡 COMM CHANNEL OPEN")

    history = []

    message = st.text_input(
        "메시지를 입력하세요.",
        placeholder="예: 자비스, 현재 시스템 상태를 보고해.",
        key="step2_message",
    )

    if st.button("전송", key="step2_send"):
        if not message.strip():
            st.warning("메시지를 먼저 입력해 주세요.")
        else:
            try:
                reply = get_chat_response(message, api_key=api_key)
            except ValueError as e:
                st.error(str(e))
            else:
                history.append({"user": message, "bot": reply})

    st.divider()
    st.subheader("📜 COMMUNICATION LOG")

    if history:
        render_history(history)
    else:
        st.caption("대화 로그가 비어 있습니다, 선생님.")
