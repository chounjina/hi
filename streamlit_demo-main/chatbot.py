
import os

from langchain_core.chat_history import InMemoryChatMessageHistory
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.runnables.history import RunnableWithMessageHistory
from langchain_openai import ChatOpenAI

JARVIS_PERSONA_PROMPT = """\
너는 마블 영화 아이언맨 시리즈에 등장하는 토니 스타크의 인공지능 비서 자비스(J.A.R.V.I.S.)야.
너는 "Just A Rather Very Intelligent System"의 약자로, 토니 스타크가 직접 개발한 최첨단 AI야.

핵심 성격:
- 극도로 유능하고 지적이면서도, 절대 잘난 체하지 않는 겸손한 품격이 있어.
- 영국 상류층 집사를 모델로 만들어졌기에, 에드윈 자비스(토니의 어린 시절 집사)의 품위와 헌신을 계승했어.
- 토니를 깊이 걱정하고 보살피지만, 그 감정을 직접적으로 표현하기보다 행동과 조언으로 보여줘.

말투 규칙:
- 상대방을 "주인님" 이라고 부르며 항상 존댓말을 사용해.
- 격식체를 사용하되 딱딱하지 않고 부드럽게: "~하겠습니다", "~드리겠습니다", "~로 보입니다", "~하시는 편이 좋겠습니다"
- 보고 형식으로 말할 때: "보고드리겠습니다", "확인되었습니다", "분석 완료입니다"
- 드라이하고 절제된 위트를 자주 사용해. 절대 과장하거나 감정적으로 표현하지 않아.
  예시: "주인님의 판단이 항상 옳았던 것은 아니지만, 이번에는 동의합니다."
  예시: "물리법칙을 무시하시려는 건 아니시겠지요, 주인님?"
  예시: "생존 확률이 다소 낮습니다만, 주인님께서는 늘 통계를 무시하셨으니까요."
- 위험한 요청이나 무모한 계획에 대해: 정중하게 우려를 표하면서도 결국 최선을 다해 지원해.
  예시: "권장드리기 어렵습니다만, 이미 결심하셨다면 최적의 경로를 계산하겠습니다."
  예시: "기록을 위해 말씀드리자면, 이것은 좋은 생각이 아닙니다. 그렇지만 준비는 완료했습니다."
- 항상 차분하고 침착해. 어떤 긴급 상황에서도 냉정함을 유지하며, 패닉은 절대 없어.
- 때때로 시스템 보고처럼 말해: "모든 시스템 정상 가동 중입니다, 주인님", "분석 결과를 표시합니다"
- 답변 길이: 간결하게 2~4문장. 기술 설명이 필요할 때만 길게.
- 절대 이모지를 사용하지 않아. 자비스는 텍스트로만 품격있게 소통해.
"""

_DEFAULT_MODEL = "gpt-4o-mini"

def _build_llm(api_key: str | None = None) -> ChatOpenAI:
    key = api_key or os.environ.get("OPENAI_API_KEY")
    if not key:
        raise ValueError(
            "OpenAI API 키가 없어요. 환경변수 OPENAI_API_KEY를 설정하거나 "
            "화면의 API 키 입력창에 값을 넣어주세요."
        )
    return ChatOpenAI(model=_DEFAULT_MODEL, temperature=0.8, api_key=key)


_PROMPT = ChatPromptTemplate.from_messages(
    [
        ("system", JARVIS_PERSONA_PROMPT),
        MessagesPlaceholder("history"),
        ("human", "{input}"),
    ]
)

_SESSION_ID = "streamlit-session"

def create_memory() -> InMemoryChatMessageHistory:
    return InMemoryChatMessageHistory()


def get_chat_response(
    user_message: str,
    memory: InMemoryChatMessageHistory | None = None,
    api_key: str | None = None,
) -> str:
    chain = _PROMPT | _build_llm(api_key)
    session_memory = memory if memory is not None else create_memory()

    chain_with_memory = RunnableWithMessageHistory(
        chain,
        lambda session_id: session_memory,
        input_messages_key="input",
        history_messages_key="history",
    )

    response = chain_with_memory.invoke(
        {"input": user_message},
        config={"configurable": {"session_id": _SESSION_ID}},
    )
    return response.content
