"""도미넌트 → dim7 그룹 판별 드릴 (재즈 기타 단3도 패턴 연습 4단계)

문제 출제와 반응 시간 측정은 브라우저(drill.html의 JavaScript)에서 처리합니다.
서버 왕복 지연 없이 1초 기준을 정확하게 재기 위해서입니다.
Streamlit은 설정(사이드바)과 설명을 담당합니다.
"""

import json
from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="dim7 그룹 판별 드릴", page_icon="🎸", layout="centered")

HTML_TEMPLATE = (Path(__file__).parent / "drill.html").read_text(encoding="utf-8")

# ---------------- sidebar: settings ----------------
st.sidebar.header("설정")

mode_label = st.sidebar.radio(
    "문제 방식",
    ["12개 코드 한 바퀴", "문제 수 지정"],
    help="한 바퀴: 12개 도미넌트가 한 번씩 무작위 순서로 나옵니다.",
)
mode = "round" if mode_label == "12개 코드 한 바퀴" else "count"
count = 24
if mode == "count":
    count = st.sidebar.slider("문제 수", min_value=12, max_value=60, value=24, step=6)

target = st.sidebar.slider(
    "목표 반응 시간 (초)", min_value=0.5, max_value=3.0, value=1.0, step=0.1,
    help="처음엔 2.0초로 시작해서 익숙해지면 1.0초로 줄여 보세요.",
)

voice = st.sidebar.checkbox("코드 이름을 음성으로 읽기", value=False,
                            help="브라우저 음성 합성(영어)을 사용합니다. Chrome·Edge·Safari 권장.")
listen_only = st.sidebar.checkbox(
    "듣기 모드 (화면에 이름 숨김)", value=False, disabled=not voice,
    help="이름을 음성으로만 들려주고, 다 읽은 순간부터 시간을 잽니다.",
)
enharmonic = st.sidebar.checkbox("이명동음 표기 섞기 (C♯7, G♭7 등)", value=False)
show_notes = st.sidebar.checkbox("버튼에 dim7 음 표시 (힌트)", value=False,
                                 help="처음 외울 때만 켜고, 익숙해지면 끄세요.")

cfg = {
    "mode": mode,
    "count": count,
    "target": target,
    "voice": voice,
    "listenOnly": listen_only and voice,
    "enharmonic": enharmonic,
    "showNotes": show_notes,
}

# ---------------- main ----------------
st.title("🎸 dim7 그룹 판별 드릴")
st.caption("도미넌트 코드 이름을 보고(또는 듣고) 어느 dim7 그룹(A/B/C)을 쓰는지 1초 안에 고르는 연습")

components.html(HTML_TEMPLATE.replace("__CFG__", json.dumps(cfg)), height=600, scrolling=False)

st.info("시작 버튼을 누른 뒤 키보드 A·B·C(또는 1·2·3)로 답할 수 있습니다. "
        "키보드가 반응하지 않으면 연습 화면을 한 번 클릭해 주세요.", icon="⌨️")

with st.expander("그룹 표와 원리 보기", expanded=False):
    st.markdown(
        """
| 그룹 | dim7 네 음 | 이 그룹을 쓰는 도미넌트 |
|---|---|---|
| **A** | B D F A♭ | G7 · B♭7 · D♭7 · E7 |
| **B** | C E♭ G♭ A | A♭7 · B7 · D7 · F7 |
| **C** | C♯ E G B♭ | A7 · C7 · E♭7 · F♯7 |

- 도미넌트 7의 **3도부터 단3도를 쌓으면** dim7이 되고, 그 네 음은 **3 · 5 · ♭7 · ♭9**입니다.
- **빠른 판별법:** 루트에서 **반음 위 음(♭9)** 이 들어 있는 그룹을 고르면 됩니다.
  예) G7 → A♭ → 그룹 A · D7 → E♭ → 그룹 B · C7 → D♭(C♯) → 그룹 C
- 같은 그룹의 네 도미넌트는 서로 단3도 간격이며, 같은 dim7 그립·리크를 공유합니다.
- **통과 기준:** 12개 모두 정답 + 전부 1초 이내.
"""
    )
