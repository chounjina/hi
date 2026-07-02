import streamlit as st

from chatbot import create_memory, get_chat_response
from ui import render_message_history

MEMORY_KEY = "menu3_memory"

def render(api_key: str | None) -> None:
    st.title("🛡️ J.A.R.V.I.S. FULL SYSTEM ONLINE")

    # session_state에 저장하는 것은 dict 리스트가 아니라 LangChain의 memory
    # 객체 자체다. 그래서 화면에 남는 기록과 챗봇이 기억하는 문맥이 항상 같다.
    if MEMORY_KEY not in st.session_state:
        st.session_state[MEMORY_KEY] = create_memory()

    st.divider()
    st.subheader("📡 COMM CHANNEL OPEN")

    message = st.text_input(
        "메시지를 입력하세요.",
        placeholder="예: 자비스, 마크 42 상태는 어때?",
        key="step3_message",
    )

    if st.button("전송", key="step3_send"):
        if not message.strip():
            st.warning("메시지를 먼저 입력해 주세요.")
        else:
            try:
                # memory에 이번 turn의 사용자 메시지와 챗봇 응답이 자동으로 쌓인다.
                get_chat_response(
                    message,
                    memory=st.session_state[MEMORY_KEY],
                    api_key=api_key,
                )
            except ValueError as e:
                st.error(str(e))

    st.divider()
    st.subheader("📜 COMMUNICATION LOG")

    messages = st.session_state[MEMORY_KEY].messages
    if messages:
        render_message_history(messages)
    else:
        st.caption("대화 로그가 비어 있습니다, 선생님.")

