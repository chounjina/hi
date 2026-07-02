import html

import streamlit as st
from langchain_core.messages import BaseMessage, HumanMessage


def inject_hud_css() -> None:
    """아이언맨 수트 내부 HUD 스타일 CSS를 페이지에 주입한다. HTML 없이 CSS만 사용."""
    st.markdown(
        """
        <style>
        /* 전체 배경: 어두운 네이비/블랙 + 격자 + 아이언맨 이미지 */
        .stApp {
            background:
                linear-gradient(rgba(0, 200, 255, 0.04) 1px, transparent 1px),
                linear-gradient(90deg, rgba(0, 200, 255, 0.04) 1px, transparent 1px),
                linear-gradient(135deg, rgba(10, 14, 26, 0.85) 0%, rgba(13, 27, 42, 0.85) 50%, rgba(27, 27, 47, 0.85) 100%),
                url("./app/static/ironman_bg.png") !important;
            background-size: 50px 50px, 50px 50px, 100% 100%, cover !important;
            background-position: center center !important;
            background-repeat: no-repeat !important;
            background-attachment: fixed !important;
        }

        /* 중앙 회전 원 — ::before */
        .stApp::before {
            content: '';
            position: fixed;
            top: 50%; left: 50%;
            width: 500px; height: 500px;
            margin: -250px 0 0 -250px;
            border: 1px solid rgba(0, 200, 255, 0.12);
            border-radius: 50%;
            pointer-events: none;
            z-index: 0;
            animation: hud-rotate 25s linear infinite;
            box-shadow:
                inset 0 0 0 40px transparent,
                inset 0 0 0 41px rgba(0, 229, 255, 0.08),
                inset 0 0 0 80px transparent,
                inset 0 0 0 81px rgba(0, 200, 255, 0.06),
                inset 0 0 0 120px transparent,
                inset 0 0 0 121px rgba(0, 229, 255, 0.04),
                0 0 80px rgba(0, 200, 255, 0.05);
        }

        /* 스캔라인 + 추가 원 — ::after */
        .stApp::after {
            content: '';
            position: fixed;
            top: 50%; left: 50%;
            width: 350px; height: 350px;
            margin: -175px 0 0 -175px;
            border: 1px dashed rgba(0, 229, 255, 0.1);
            border-radius: 50%;
            pointer-events: none;
            z-index: 0;
            animation: hud-rotate 18s linear infinite reverse;
            box-shadow:
                inset 0 0 0 30px transparent,
                inset 0 0 0 31px rgba(0, 200, 255, 0.07),
                inset 0 0 0 70px transparent,
                inset 0 0 0 71px rgba(0, 229, 255, 0.05);
        }

        @keyframes hud-rotate {
            from { transform: rotate(0deg); }
            to { transform: rotate(360deg); }
        }

        /* 사이드바 ::before — 작은 회전 호 */
        section[data-testid="stSidebar"]::before {
            content: '';
            position: absolute;
            top: 30px; right: 20px;
            width: 60px; height: 60px;
            border: 2px solid transparent;
            border-top: 2px solid rgba(0, 200, 255, 0.3);
            border-right: 2px solid rgba(0, 200, 255, 0.15);
            border-radius: 50%;
            pointer-events: none;
            animation: hud-rotate 8s linear infinite;
        }

        /* 사이드바 스타일 */
        section[data-testid="stSidebar"] {
            background: rgba(10, 14, 26, 0.95) !important;
            border-right: 1px solid rgba(0, 200, 255, 0.3) !important;
            position: relative;
        }
        section[data-testid="stSidebar"] * {
            color: #00c8ff !important;
        }

        /* 메인 컨텐츠 - z-index를 높여 배경 위에 표시 */
        .stApp > header,
        .stApp [data-testid="stAppViewContainer"] {
            position: relative;
            z-index: 2;
        }
        section[data-testid="stSidebar"] {
            z-index: 3 !important;
        }

        /* 메인 컨텐츠 텍스트 색상 */
        .stApp h1, .stApp h2, .stApp h3, .stApp p, .stApp span, .stApp label, .stApp div {
            color: #e0f7ff !important;
        }

        /* 타이틀에 글로우 효과 */
        .stApp h1 {
            text-shadow: 0 0 10px rgba(0, 200, 255, 0.8), 0 0 20px rgba(0, 200, 255, 0.4) !important;
            color: #00c8ff !important;
            font-family: 'Segoe UI', monospace !important;
        }

        /* 서브헤더 */
        .stApp h2, .stApp h3 {
            color: #00e5ff !important;
            text-shadow: 0 0 6px rgba(0, 229, 255, 0.5) !important;
        }

        /* 입력창 HUD 스타일 */
        .stTextInput input {
            background: rgba(0, 200, 255, 0.05) !important;
            border: 1px solid rgba(0, 200, 255, 0.4) !important;
            border-radius: 8px !important;
            color: #ffffff !important;
            font-family: 'Consolas', 'Courier New', monospace !important;
        }
        .stTextInput input:focus {
            border-color: #00c8ff !important;
            box-shadow: 0 0 12px rgba(0, 200, 255, 0.5) !important;
        }

        /* 버튼: Arc Reactor 블루 */
        .stButton > button {
            background: linear-gradient(135deg, #003d5c, #006494) !important;
            border: 1px solid #00c8ff !important;
            color: #00e5ff !important;
            font-weight: bold !important;
            border-radius: 8px !important;
            text-shadow: 0 0 4px rgba(0, 229, 255, 0.6) !important;
            transition: all 0.3s ease !important;
        }
        .stButton > button:hover {
            background: linear-gradient(135deg, #006494, #0088b4) !important;
            box-shadow: 0 0 16px rgba(0, 200, 255, 0.6) !important;
            transform: scale(1.02) !important;
        }

        /* 디바이더 — 글로우 라인 */
        hr {
            border: none !important;
            height: 1px !important;
            background: linear-gradient(90deg, transparent, rgba(0, 200, 255, 0.4), transparent) !important;
            box-shadow: 0 0 8px rgba(0, 200, 255, 0.2) !important;
        }

        /* 라디오 버튼 */
        .stRadio label {
            color: #80deea !important;
        }

        /* 경고/에러 메시지 */
        .stAlert {
            background: rgba(0, 200, 255, 0.1) !important;
            border: 1px solid rgba(0, 200, 255, 0.3) !important;
        }

        /* 스크롤바 */
        ::-webkit-scrollbar {
            width: 6px;
        }
        ::-webkit-scrollbar-track {
            background: #0a0e1a;
        }
        ::-webkit-scrollbar-thumb {
            background: #00c8ff;
            border-radius: 3px;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )

    # HUD 배경 — CSS only (별도 HTML 없이 ::before/::after로 구현)
    # Streamlit이 div 내용을 텍스트로 표시하는 문제를 방지


# ─── 말풍선 스타일 (HUD 테마) ─────────────────────────────────────────────
_USER_BUBBLE_STYLE = (
    "background: rgba(0, 200, 255, 0.15);"
    "color: #ffffff;"
    "padding: 12px 16px;"
    "border-radius: 16px 16px 4px 16px;"
    "max-width: 70%;"
    "white-space: pre-wrap;"
    "word-wrap: break-word;"
    "border: 1px solid rgba(0, 200, 255, 0.4);"
    "font-family: 'Consolas', 'Courier New', monospace;"
    "box-shadow: 0 0 8px rgba(0, 200, 255, 0.2);"
)

_BOT_BUBBLE_STYLE = (
    "background: rgba(0, 229, 255, 0.08);"
    "color: #e0f7ff;"
    "padding: 12px 16px;"
    "border: 1px solid rgba(0, 229, 255, 0.5);"
    "border-radius: 16px 16px 16px 4px;"
    "max-width: 70%;"
    "white-space: pre-wrap;"
    "word-wrap: break-word;"
    "font-family: 'Segoe UI', sans-serif;"
    "box-shadow: 0 0 12px rgba(0, 229, 255, 0.3);"
    "text-shadow: 0 0 2px rgba(0, 229, 255, 0.3);"
)

_USER_LABEL = (
    '<span style="font-size:0.75rem; color:#80deea; margin-bottom:2px;">'
    "👤 You</span>"
)
_BOT_LABEL = (
    '<span style="font-size:0.75rem; color:#00e5ff; margin-bottom:2px;">'
    "🤖 J.A.R.V.I.S.</span>"
)


def render_bubble(role: str, text: str) -> None:
    """role: 'user' 또는 'bot'. HUD 스타일 말풍선을 그린다."""
    safe_text = html.escape(text).replace("\n", "<br/>")

    if role == "user":
        justify = "flex-end"
        style = _USER_BUBBLE_STYLE
        label = _USER_LABEL
    else:
        justify = "flex-start"
        style = _BOT_BUBBLE_STYLE
        label = _BOT_LABEL

    st.markdown(
        f'<div style="display:flex; flex-direction:column; align-items:{justify}; margin:10px 0;">'
        f"  {label}"
        f'  <div style="{style}">{safe_text}</div>'
        f"</div>",
        unsafe_allow_html=True,
    )


def render_history(history: list[dict]) -> None:
    for turn in history:
        render_bubble("user", turn["user"])
        render_bubble("bot", turn["bot"])


def render_message_history(messages: list[BaseMessage]) -> None:
    for message in messages:
        role = "user" if isinstance(message, HumanMessage) else "bot"
        render_bubble(role, message.content)
