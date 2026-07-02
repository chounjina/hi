import os

import streamlit as st
from dotenv import load_dotenv

from menus import menu1_input_button, menu2_history_problem, menu3_session_state
from ui import inject_hud_css

load_dotenv()

st.set_page_config(page_title="J.A.R.V.I.S. 챗봇", page_icon="🤖", layout="wide")
inject_hud_css()

MENUS = {
    "Step 1": menu1_input_button,
    "Step 2": menu2_history_problem,
    "Step 3": menu3_session_state,
}

with st.sidebar:
    st.header("🤖 J.A.R.V.I.S. AI 비서")
    st.caption("STARK INDUSTRIES · HUD INTERFACE v3.7")
    selected = st.radio("시스템 모듈 선택", list(MENUS.keys()))

    st.divider()
    api_key_input = st.text_input(
        "🔑 OpenAI API Key",
        type="password",
        placeholder="sk-...",
        help="OpenAI API 키를 입력하세요.",
    )

api_key = api_key_input if api_key_input else os.environ.get("OPENAI_API_KEY")

MENUS[selected].render(api_key)
