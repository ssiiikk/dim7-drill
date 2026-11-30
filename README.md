# 🎸 dim7 그룹 판별 드릴

재즈 기타 "도미넌트 단3도 패턴" 연습 4단계용 웹 앱입니다.
도미넌트 코드 이름(예: `G7`)을 보고(또는 듣고) ① 어느 dim7 그룹(A/B/C)을 쓰는지 **1초 안에** 고르고,
② 그 코드의 단3도 패턴 네 음(3 · 5 · ♭7 · ♭9)을 12개 음 버튼에서 고르는 연습을 합니다.
그 전 단계로, 단3도 사슬의 출발점인 **장3도**를 찾는 모드도 있습니다.

| 그룹 | dim7 네 음 | 도미넌트 |
|---|---|---|
| A | B D F A♭ | G7 · B♭7 · D♭7 · E7 |
| B | C E♭ G♭ A | A♭7 · B7 · D7 · F7 |
| C | C♯ E G B♭ | A7 · C7 · E♭7 · F♯7 |

빠른 판별법: 루트에서 반음 위 음(♭9)이 들어 있는 그룹을 고릅니다.

## 기능

- 연습 종류: **장3도 찾기 (0단계)** / **그룹 + 네 음 (2단계)** / **그룹만 (빠른 판별)**
- 장3도 찾기: 정방향(코드 → 장3도) · 역방향(장3도 → 코드 루트) · 섞기. 틀리거나 느리면 임시표 규칙, 장3도 고리, 셸 보이싱 위치를 함께 보여 줌
- 2단계 모드: 네 음을 고르면 정답 음에 도수(3, 5, ♭7, ♭9)가 표시되고, 놓친 음은 점선으로 보여 줌
- 12개 코드 한 바퀴 또는 문제 수 지정 (무작위 순서)
- 목표 시간 설정: ① 그룹 0.5~3.0초(기본 1.0초), ② 네 음 2~10초(기본 5초), 진행 막대로 실시간 표시
- 키보드 응답: `A` `B` `C` 또는 `1` `2` `3`, 시작/다시 하기는 `Space`
- 오답이거나 느린 응답에는 이유 표시 (예: `F7의 ♭9 = G♭ → 그룹 B`)
- 결과: 정답 수, 평균 반응 시간, 목표 이내 개수, 코드별 기록
- "틀리거나 느린 코드만 다시" 재도전
- 음성 읽기(영어) / 듣기 모드(이름을 숨기고 음성으로만 제시)
- 이명동음 표기 섞기(D♭7↔C♯7, F♯7↔G♭7), 그룹 버튼 힌트(dim7 음) 표시
- 설정별 최고 기록을 브라우저에 저장

반응 시간은 브라우저에서 직접 측정합니다(서버 왕복 지연 없음).

## 파일 구성

```
app.py              # Streamlit 앱 (설정 사이드바 + 드릴 화면)
drill.html          # 드릴 화면 (HTML/JavaScript)
requirements.txt
.streamlit/config.toml
```

## 로컬에서 실행

```bash
pip install -r requirements.txt
streamlit run app.py
```

## GitHub에 올리기

```bash
git init
git add .
git commit -m "dim7 group drill"
git branch -M main
git remote add origin https://github.com/<계정>/dim7-drill.git
git push -u origin main
```

## Streamlit Community Cloud 배포

1. https://share.streamlit.io 에 GitHub 계정으로 로그인
2. **Create app** → GitHub 저장소 선택
3. Repository: `<계정>/dim7-drill`, Branch: `main`, Main file path: `app.py`
4. **Deploy** — 몇 분 뒤 `https://<앱이름>.streamlit.app` 주소가 생깁니다

## 참고

- 음성 기능은 브라우저 음성 합성을 사용합니다. Chrome, Edge, Safari에서 동작하며, 기기에 영어 음성이 없으면 기본 음성으로 읽습니다.
- 키보드가 반응하지 않으면 드릴 화면을 한 번 클릭해 주세요(앱 화면이 iframe 안에 있기 때문입니다).
- 휴대폰에서는 화면 버튼을 눌러 답하면 됩니다.
