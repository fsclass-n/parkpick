# parkpick GitHub Pages 포트폴리오(index.html) 제작 프롬프트

아래 `---` 사이를 생성형 AI(코딩 에이전트)에게 그대로 전달합니다.
사실 정보는 저장소 `fsclass-n/parkpick` `main`(커밋 `8d2c8ab`)과 공개 서비스에서 2026-12-01에 확인한 값입니다.

---

## 1. 역할과 목표

당신은 시니어 프런트엔드 엔지니어이자 **공간 사인(Wayfinding) 디자이너 출신 포트폴리오 아트 디렉터**입니다.
GitHub Pages 주소 **https://fsclass-n.github.io/parkpick/** 에서 바로 열리는 **단일 `index.html` 포트폴리오**를 만들어 주세요.

면접관이 첫 화면에서 "주차장에 들어왔다"고 느끼고, 1분 안에 **"parkpick이 무엇이고, 어떻게 동작하고, 실제로 돌아가는가"**를 이해한 뒤, **영상 2개**(10분 발표·시연 본편, 3분 하이라이트)로 근거를 확인하게 만드는 것이 목표입니다.

- 주제: **parkpick — 주차 이동체 인지 영상 데이터 기반 AI 주차관제·유도 플랫폼 (B2B SaaS)**
- 슬로건: **"CCTV가 빈 자리 안내판이 됩니다"** (본편 00:05 내레이션 문장과 같음)
- 페이지가 증명할 것
  1. 센서 없이 **이미 설치된 CCTV**로 주차면 점유를 판별한다 (ROI 겹침 + 5프레임 다수결)
  2. AI는 **바뀐 결과만** 보내고, 서버는 저장 후 **WebSocket으로 모든 화면에 즉시 반영**한다
  3. 빈 자리 유도 · 내 차 찾기 · 이상 이벤트 관제 · AI 운영 리포트가 **한 플랫폼**에서 이어진다
  4. 테스트 관리자 차단을 버튼 숨기기로 끝내지 않고 **서버 미들웨어가 최종 방어**한다
  5. 학습 전 샘플 지표·가상 기록을 숨기지 않는 **정직한 엔지니어링**

## 2. 현재 저장소 상태 (먼저 확인하고 보존)

| 항목 | 현재 상태 | 처리 |
|---|---|---|
| Pages 배포 방식 | **GitHub Actions** — `.github/workflows/deploy.yml`의 `pages` 잡이 **`docs/site` 폴더만** 아티팩트로 업로드 (Jekyll 미사용) | 배포 방식 유지. 새 페이지는 `docs/site/index.html`에 작성 |
| 기존 Pages | `docs/site/index.html`(다크 관제실 톤의 1차 포트폴리오) + `docs/site/images/` 14장 | 새 디자인으로 **교체**(이력은 git에 남음). `images/` 폴더는 유지·재사용 |
| 영상 위치 문제 | 영상은 `docs/video/`에 있어 **현재 Pages 아티팩트에 포함되지 않음** | 7.2절대로 워크플로에서 아티팩트에 복사 (영상 중복 커밋 금지) |
| 10분 본편 | `docs/video/parkpick_final.mp4` (**10:00 · 1920×1080 · 30fps · H.264/AAC · 81.1MB · faststart 적용**), **Git 추적 중** | 그대로 사용 |
| 기존 하이라이트 | `docs/video/parkpick_highlight.mp4` (**60초** · 1280×720 · 7.5MB, 본편 04:00–05:00 구간) | 페이지에서는 쓰지 않음(영상은 2개만). **파일 삭제 금지** |
| 3분 하이라이트 | **없음** | 본편의 실제 구간만 잘라 새로 만듦 → 7.1절 |
| 썸네일 | `docs/video/video-thumbnail.png` (본편 04:22 프레임 — 실시간 관제 화면) | 본편 poster |
| 자막 | `docs/video/parkpick_final.srt` (한국어, 69문장) | VTT로 변환해 `<track kind="subtitles" srclang="ko" default>` 연결 |
| 스크린샷 (실제 화면) | `docs/images/` — `main` · `home-hero` · `home-led` · `home-roi` · `monitor` · `monitor-cctv` · `guide` · `findcar` · `login` · `reports` · `admin` · `admin-users` · `admin-settings` · `mobile-home` · `mobile-drawer` .jpg, `demo-thumbnail.png` | 갤러리·기능 카드에 사용 (필요한 것만 `docs/site/images/`로 복사) |
| **스톡 사진** | `docs/images/garage-*.jpg`, `cctv-wall.jpg` — 서비스 배경용 **Unsplash 사진** (`frontend/src/lib/images.js`) | 포트폴리오에서 **사용 금지**. 기존 히어로 배경(`garage-dark.jpg`)도 제거 |
| 발표자료 | `docs/프로젝트_발표자료.pptx` (**16장**) | 다운로드 링크 |
| 산출물 | `docs/산출물/*.md` 8종 + `*.hwpx` 5종, `docs/pdf/` PDF 19개, `docs/프로젝트_진행일지/진행일지.md` | 문서 섹션 링크 (GitHub blob/tree 절대 URL) |
| README | 루트 `README.md`(포트폴리오형, 267줄) · `docs/github-about.md`(About 적용 완료) | **이번 작업에서 수정하지 않음**. 단 README 상단에 포트폴리오 링크가 있는지만 확인 |

**금지:** 기존 파일 삭제·이동, 존재하지 않는 영상·이미지·화면 추가, AI 생성 이미지·스톡 이미지 삽입, 가상의 수치 작성, 실제 관리자 보안 키·비밀번호 노출.

## 3. 프로젝트 사실 (변경 금지)

- 팀 4인 (3조)
  - **박미금** — 조장 · PM · Frontend · UI/UX ('관제실 × 주차장 노면 표시' 화면 콘셉트)
  - **홍기흥** — 발표 · Backend & Infra (FastAPI · 수집 API · WebSocket · 권한 미들웨어 · Docker · CI/CD)
  - **김모란** — AI 모델링 (차량 탐지·추적, 5프레임 다수결 점유 판별, 번호판 OCR·마스킹)
  - **이오리** — 데이터 분석 · 문서화 (pandas 혼잡도 통계를 반복문 없이 행렬 비교로 계산, Gemini 리포트 + 템플릿 대체, 산출물)
- 스택
  - Frontend: React 19 · Vite 8 · Tailwind CSS v4 · React Router 7 · Recharts · Font Awesome
  - Backend: Python 3.11 · FastAPI · SQLAlchemy 2.0 · Pydantic v2 · PyJWT · WebSocket(`/ws/live`)
  - DB: TiDB Cloud(MySQL 호환, 운영) / SQLite(로컬) — 테이블 9개 (`users` · `parking_lots` · `spaces` · `cameras` · `parking_events` · `entry_logs` · `model_configs` · `reports` · `audit_logs`)
  - AI: OpenCV · Ultralytics YOLO · ByteTrack · 번호판 OCR 추상화 · 마스킹 / Gemini(실패 시 템플릿)
  - Infra: Docker · Render Blueprint(`autoDeployTrigger: checksPass`) · Netlify · GitHub Actions `CI & Deploy`(Backend & AI tests · Frontend build · GitHub Pages 3잡) — **Deploy Hook 미사용**
- 도면 규칙 (`backend/app/services/layout.py` = `frontend/src/mock/layout.js`)
  - B1 · B2 2개 층 × A–D 4개 구역 × 구역당 12면 = **96면**
  - A01–A02 장애인 · D11–D12 전기차 · B01 예약 · 나머지 일반, 입구 좌표 (40,160), 지상층에서 멀수록 B2 가산점 300
  - 상태 6종 컬러: 빈 자리 `#16a34a` · 점유 `#dc2626` · 장애인 `#2563eb` · 전기차 `#06b6d4` · 예약 `#eab308` · 이상 `#f97316`
- 점유 판별: 주차면 ROI 커버리지 ≥ 0.35 또는 ROI 중심점 포함 → 최근 5프레임 다수결
- 권한 3종: 일반 사용자(USER) · 테스트 관리자(TEST_ADMIN, 읽기 전용 · 이메일 마스킹 · 쓰기 요청 서버 403) · 실제 관리자(ADMIN, **환경 변수 보안 키로만 진입**, 변경은 감사 로그 기록)
- 배포
  - 운영 프런트 `https://parkpick.onrender.com` · API `https://parkpick-api.onrender.com/docs` (헬스 `/api/health`, `/health`, `/healthz`)
  - Mock 데모 `https://parkpick.netlify.app` (백엔드 없이 브라우저 Mock, 3초마다 입출차 시뮬레이터)
  - GitHub `https://github.com/fsclass-n/parkpick` · Pages `https://fsclass-n.github.io/parkpick/`
- 검증: 백엔드 pytest **13** · AI pytest **5** 통과 · 프런트 프로덕션 빌드 성공
- 수치 (모두 **"학습 전 샘플 지표"** 라벨 필수 — 본편 06:53에서 직접 밝힘): mAP50 0.912 · mAP50-95 0.684 · Precision 0.903 · Recall 0.871
- 정직 표기
  - 실데이터 학습 미완료 → 지표는 샘플, 학습 후 같은 자리에 실측값 표시 예정
  - 통계는 **7일치 가상 기록** (본편 06:10)
  - 공공데이터포털 공영주차장 API · OAuth · Gemini 키는 연동 예정/환경 변수 필요
  - 다음 단계: 점유 판별 정확도와 **1초 이내 지연 검증**(미측정), WebSocket 다중 서버 확장
  - 영상 내레이션은 **합성 음성**(`ko-KR-HyunsuMultilingualNeural`)이며, 발표자 홍기흥의 원고를 읽음
- 사용 금지 표현: 응답 속도·지연 수치, 실제 탐지 정확도, 사용자 수·만족도, 주차 시간 절감률, 매출·도입 실적, "실시간 1초 이내" 단정

## 4. 디자인 — "Wayfinding Garage · 지하주차장 사인 시스템"

기존 Pages(어두운 관제실 대시보드 톤)와 **완전히 다른 레이아웃**으로 만듭니다.
페이지 자체가 **하나의 주차장**입니다. 방문자는 진입 램프로 들어와 층을 내려가며(스크롤) 기능을 둘러보고, 출구 정산소에서 자료를 받아 나갑니다.
서비스 UI의 토큰을 그대로 써서 **"서비스·발표자료·포트폴리오가 같은 사인 시스템"**이라는 일관성 자체가 완성도의 근거가 되게 합니다.

### 4.1 컬러 토큰 (서비스 `frontend/src/index.css`에서 가져옴)

| 역할 | 토큰 | 값 |
|---|---|---|
| 아스팔트(다크 층 배경) | `--asphalt` / `--asphalt-2` / `--asphalt-3` | `#060a14` / `#0b1220` / `#111a2b` |
| 콘크리트(라이트 층 배경) | `--concrete` / `--concrete-line` | `#eceef2` / `#d4d8e0` (신규, 대비 4.5:1 확인) |
| 노면 도색(안내 사인·강조) | `--paint` / `--paint-soft` | `#facc15` / `#fde68a` |
| LED 전광판 숫자 | `--led` | `#34f5a1` |
| 브랜드 | `--brand` / `--brand-deep` | `#3a6cf0` / `#1c46b8` |
| 상태 6종 | `--st-empty` … `--st-alert` | 3장 도면 규칙의 값 그대로 |

- 강조색은 **노면 노랑 1종**으로 제한. 상태 색은 **상태를 표시할 때만** 사용 (장식 금지)
- 다크(아스팔트) 층과 라이트(콘크리트) 층을 번갈아 배치해 "층이 바뀌는" 리듬을 만듦

### 4.2 타이포그래피

- 본문·제목: Pretendard Variable(CDN), 실패 시 `"Noto Sans KR", system-ui, "Malgun Gothic"`
- **사인 서체**: 층 번호·주차면 코드·LED 숫자는 `JetBrains Mono`(CDN) → 실패 시 `ui-monospace, Consolas`
- 층 번호(`B1`, `B2`…)는 96–160px 초대형 굵은 글자로, 실제 주차장 기둥 표지처럼 섹션 좌상단에 배치
- 숫자는 `font-variant-numeric: tabular-nums`

### 4.3 시그니처 모티프 (모두 인라인 SVG·CSS로만 구현, 이미지 파일 금지)

1. **진입 차단기(Barrier Gate)** — 첫 로딩 때 히어로 상단의 노랑·검정 사선 차단봉이 0.8초 동안 한 번 올라감. 이후 정지
2. **기둥 표지(Pillar Sign)** — 각 섹션 왼쪽에 `B1 · 관제` 같은 층/구역 표지. 노랑 테두리 + 다크 바탕
3. **노면 표시** — 섹션 사이 구분선은 **차선 점선 + 노란 셰브론(>>>)**, 카드 테두리는 주차선(흰 1px, 한쪽 개방형 "ㄷ"자)
4. **층 인디케이터(엘리베이터 표시판)** — 데스크톱 우측 고정 세로 레일: `1F 입구 · B1 · B2 · B3 · B4 · B5 · EXIT`. 현재 층이 LED 초록으로 켜지고, 레일을 따라 **위에서 본 차 아이콘**이 스크롤 진행률만큼 내려감 (스크롤 진행률 = 경로 안내 메타포). 모바일은 하단 가로 바로 전환
5. **LED 전광판** — 히어로와 영상 섹션에 도트 매트릭스 느낌의 전광판(`--led`, `text-shadow` 글로우는 약하게)
6. **번호 배지 = 주차면 코드** — 단계·카드 번호를 `B1-A01`, `B1-A02`… 형식으로 표기 (실제 도면 코드 규칙)
7. **정산 영수증** — 마지막 자료 섹션을 감열지 영수증 모양(톱니 가장자리, 점선 구분)으로

### 4.4 레이아웃·모션·반응형·접근성

- 최대 폭 1200px, 12컬럼, 층(섹션) 간격 120px(모바일 72px), 카드 모서리 **6–10px**(주차선 느낌의 각진 형태, 둥근 카드 남용 금지)
- 모션: 스크롤 진입 시 `fade-up` 0.5s(IntersectionObserver), 헤더 스크롤 시 반투명 블러, 차단기·LED 깜빡임은 1회/저빈도. `prefers-reduced-motion: reduce`면 **모든 애니메이션·시뮬레이션 자동 재생 중지**
- 반응형: ≥1280 데스크톱(층 레일 표시) · ≥768 태블릿(레일 숨김, 상단 메뉴) · 모바일 1열, 햄버거 → 우측 드로어(서비스와 동일 패턴: 아이콘 햄버거↔X 전환)
- 접근성: 모든 버튼 `aria-label`, 포커스 링 노랑 2px + 오프셋 2px, 대비 4.5:1 이상, 상태를 **색 + 텍스트/아이콘**으로 함께 표시(색약 대응), 영상 자막 트랙

## 5. 페이지 구성 — "주차장을 내려가며 읽는" 층별 레이아웃

| 층 | 섹션 | 구성 | parkpick다운 포인트 |
|---|---|---|---|
| — | 헤더 | 로고(`park` 흰색 + `pick` 노랑, 앞에 P 사인 원형 아이콘) + 메뉴(영상 · 관제 · 유도 · AI · 권한 · 기술 · 팀 · 자료) + `데모 체험` 버튼 | 메뉴 항목에 층 번호를 작게 병기 (`B1 관제`) |
| **1F** | 진입 램프 (히어로) | 아스팔트 배경 + 차단기 + 셰브론. 왼쪽: 슬로건·한 줄 정의·팀 4인 칩·버튼 3개(`10분 영상 보기` · `Mock 데모` · `GitHub`). 오른쪽: **LED 입구 전광판 + 미니 도면** | 아래 5.1 **"라이브 미니 도면"** |
| **B1** | **CCTV 모니터 월 (영상, 핵심)** | 모니터 2대: `CAM-01 · 본편 10:00`, `CAM-02 · 하이라이트 3:00`. poster + 중앙 재생 버튼 + 좌상단 `● REC` + 우상단 타임코드 | 본편 아래 **챕터 레일 = 주차권 타임라인**(6장) |
| **B2** | 실시간 관제 | `monitor.jpg` 큰 화면 + 흐름 3단계 카드 `B2-A01 CCTV 프레임 → B2-A02 AI가 바뀐 면만 전송 → B2-A03 WebSocket 전 화면 반영` + 상태 범례 6종 | 범례 칩은 실제 주차면 모양(세로 직사각형) |
| **B3** | 유도 · 내 차 찾기 | 2열: `guide.jpg`(조건 선택 → 가장 가까운 빈 자리 + 경로, 차면 서버 재추천) / `findcar.jpg`(번호판 인식 결과로 위치·주차 시간·도보 경로) | 섹션 배경에 입구→주차면 **점선 경로 SVG**가 스크롤에 맞춰 그려짐(`stroke-dashoffset`) |
| **B4** | AI 점유 판별 | `monitor-cctv.jpg` + 판별 규칙 다이어그램(ROI 박스와 차량 박스 겹침 ≥ 0.35 → 5프레임 다수결 → 점유 확정) + 샘플 지표 카드 4개(mAP50 0.912 · mAP50-95 0.684 · P 0.903 · R 0.871) | 모든 지표 카드에 주황 `학습 전 샘플 지표` 테이프 라벨. "지나가는 차의 깜빡임을 다수결로 줄인다"를 5칸 프레임 스트립(점유/빈 칸 토글)으로 시각화 |
| **B5** | 권한 · 이중 방어 | 역할 카드 3개(USER · TEST_ADMIN · ADMIN) → 흐름도(화면에서 버튼 비활성 → **미들웨어 403** → 감사 로그) + `admin-users.png`(이메일 마스킹) | 카드 모양 = **출입 카드키**(USER 회색 · TEST_ADMIN 노랑 `READ ONLY` · ADMIN 파랑 `KEY ONLY`) |
| **B5** | 운영 지표 · 리포트 | `reports.jpg` + 문장: pandas 행렬 비교 혼잡도 · Gemini 리포트(실패 시 템플릿) | `7일치 가상 기록` 라벨 |
| **B6** | 화면 갤러리 | 실제 스크린샷 8–10장을 **주차면 그리드**(구역 A–D 라벨, 각 칸 = 주차면 코드 캡션)로 배치. 클릭 시 해당 칸이 **같은 자리에서 확장**(라이트박스 금지, 주변 칸이 밀려나는 방식) | 모든 캡션에 `Netlify Mock 데모 화면 · 가상 데이터` |
| **B6** | 아키텍처 · 기술 선택 | CSS/SVG 다이어그램(브라우저 → Netlify/Render Static → FastAPI(Render Docker) ↔ TiDB Cloud, AI 파이프라인 → `/api/ingest`, `/ws/live` 양방향 점선) + "왜 이 스택인가" 표(4행: FastAPI · TiDB · WebSocket · Render+Netlify+Actions) | 다이어그램 선 = 차선, 노드 = 주차 구역 |
| **B7** | 트러블슈팅 = 이상 이벤트 로그 | 4–6건을 관제 이벤트 로그 행으로: `[주황 이상]` 문제 → 원인 → 해결 → `[초록 처리 완료]` 결과 | 사례: 페이지 이동 시 백화(`window.scrollTo` Promise → useEffect 블록 규칙) · Docker 빌드 실패 → 백엔드 독립 배포 단위 분리 · 반복 에러는 로그의 커밋 번호부터 확인 · Render 무료 플랜 콜드 스타트 → 헬스 별칭 · Windows pip cp949 → utf-8 헤더 · 번들 500kB 경고 → 라우트 lazy 로딩 |
| **B7** | 정직 보드 = 운영 상태 패널 | 3열 램프: **초록 가동 중**(관제·유도·내 차 찾기·권한·CI/CD·Mock 데모) / **노랑 샘플**(AI 지표·7일 통계) / **회색 연동 예정**(실데이터 학습·공공데이터 API·OAuth·Gemini 키·1초 지연 검증·WebSocket 확장) | 면접관 꼬리질문을 미리 막는 장치 |
| **B8** | 팀 | 4인 카드 = **주차 정기권** 모양(이름 · 역할 · 담당 산출물 · 지정 주차면 코드 장식). 홍기흥 카드에 `발표` 배지, 박미금 카드에 `조장` 배지 | 인물 사진 없음, 이니셜 원형 아바타 |
| **EXIT** | 자료 = 정산 영수증 | 영수증 행: 발표자료 PPTX(16장) · 산출물 md 8종 · hwpx 5종 · PDF 19개 · 진행일지 · API 문서 · GitHub · Mock 데모 · 운영 서비스. 맨 아래 "주차 요금 0원 · 감사합니다" 같은 장난 문구 1줄 허용 | 외부 링크 `target="_blank" rel="noopener"` |
| — | 푸터 | `EXIT ↑` 녹색 비상구 표지 SVG, 데이터 출처(AI Hub 주차 관련 이동체 인지 영상 · 공공데이터포털, 가상 데이터 표기), 내레이션 합성 음성 표기, © 2026 parkpick 3조 | 차선 점선 |

### 5.1 히어로 "라이브 미니 도면" (차별화 포인트)

- **실제 도면 규칙**(3장) 그대로 B1 한 층 48면(A–D × 12)을 SVG로 그림 — 좌표 규칙(`x = 140 + idx*60`, 구역 y = A40·B200·C300·D460, 960×580 viewBox)을 `frontend/src/mock/layout.js`에서 옮겨 와 같은 모양이 되게 할 것
- 페이지 내 시뮬레이터가 **4초마다** 무작위로 1–2면을 점유↔빈 자리로 바꾸고, 바뀐 면만 0.3초 깜빡임 → 옆 LED 전광판 숫자(`B1 빈 자리 NN / 48 · EV N · 장애인 N`)가 동시에 갱신 ("바뀐 것만 보낸다"는 설계를 체험)
- 전광판 아래 작은 회색 글씨로 **"페이지 내 시각화 · 실제 데이터 아님"** 필수 표기
- `빈 자리 찾기` 버튼: 입구(40,160)에서 현재 가장 가까운 일반 빈 자리까지 **노란 점선 경로**를 그리고 해당 면을 강조 (서비스 `routeTo` 규칙과 동일한 통로 경유 경로) → 1.5초 뒤 B3(유도) 섹션으로 부드럽게 스크롤하지 않고, 경로만 표시 (스크롤은 사용자가 결정)
- 화면 밖으로 나가면 시뮬레이터 정지(IntersectionObserver), `prefers-reduced-motion`이면 정지 상태로 시작하고 `시뮬레이션 재생` 버튼 제공

## 6. 영상 플레이어 요구사항 (핵심)

### 6.1 데이터 구조 — URL 교체가 쉽게

```js
const VIDEOS = [
  {
    id: 'full',
    cam: 'CAM-01',
    title: '10분 발표·시연 본편',
    desc: 'PPT 발표(문제·아키텍처·AI·권한·CI/CD) → Mock 데모 시연(일반 사용자 · 테스트 관리자) → 실제 서버 → 회고',
    src: 'media/parkpick_final.mp4',
    poster: 'media/video-thumbnail.png',
    track: 'media/parkpick_final.vtt',
    duration: '10:00',
    chapters: [
      { t: 0,   code: 'P-01', label: '문제 정의',       note: '센서 대신 이미 있는 CCTV' },
      { t: 36,  code: 'P-02', label: '아키텍처',        note: '바뀐 결과만 전송 · WebSocket' },
      { t: 64,  code: 'P-03', label: 'AI · 데이터',     note: '5프레임 다수결 · pandas · 리포트' },
      { t: 90,  code: 'P-04', label: '권한 설계',       note: '테스트 관리자 읽기 전용' },
      { t: 134, code: 'P-05', label: 'CI/CD · 트러블슈팅', note: '테스트 통과 후 배포' },
      { t: 180, code: 'D-01', label: '데모 · 전광판',   note: '티커 · 층별 빈 자리' },
      { t: 240, code: 'D-02', label: '실시간 관제',     note: '초록 빈 자리 · 빨강 점유' },
      { t: 280, code: 'D-03', label: 'CCTV AI 재현',    note: '추적 ID · 번호판 가림' },
      { t: 305, code: 'D-04', label: '주차 유도',       note: 'EV · B2 조건 → 경로' },
      { t: 335, code: 'D-05', label: '내 차 찾기',      note: '위치 · 주차 시간 · 도보 경로' },
      { t: 360, code: 'D-06', label: '운영 지표',       note: '7일치 가상 기록' },
      { t: 375, code: 'D-07', label: '권한 차단',       note: '/admin → 메인 복귀' },
      { t: 390, code: 'D-08', label: '테스트 관리자',   note: '읽기 전용 · 마스킹 · 차단' },
      { t: 470, code: 'D-09', label: '이벤트 · 리포트', note: '처리 버튼 차단 · 감사 로그' },
      { t: 505, code: 'S-01', label: '실제 서버',       note: 'Swagger · 자동 테스트' },
      { t: 540, code: 'R-01', label: '회고 · 다음 단계', note: '샘플 지표 · 학습 · 확장' },
    ],
  },
  {
    id: 'highlight',
    cam: 'CAM-02',
    title: '3분 하이라이트',
    desc: '전광판 · 실시간 관제 · CCTV AI · 주차 유도 · 권한 차단',
    src: 'media/parkpick_highlight_3min.mp4',
    poster: 'media/highlight-thumbnail.png',
    track: 'media/parkpick_highlight_3min.vtt',
    duration: '3:00',
  },
];
```

- 챕터 시각은 `parkpick_final.srt` 문장 시작 시각 기준입니다. 작성 후 SRT와 대조해 ±1초 안인지 확인하세요.
- 영상은 **위 2개만** 사용합니다. 60초 하이라이트(`parkpick_highlight.mp4`)는 페이지에 넣지 않습니다(파일은 보존).
- 카드는 `VIDEOS` 배열을 순회해 렌더링합니다. 경로는 모두 **상대 경로**(Pages 하위 경로 `/parkpick/`에서 동작). `media/`는 7.2절에서 배포 시 만들어집니다.

### 6.2 썸네일 → 같은 자리 재생 (모달·페이지 이동 금지)

1. 처음에는 `poster` + 중앙 재생 버튼 + 길이 칩 + `CAM-0N` 라벨만 보입니다. `<video>`는 `preload="none"`으로 미리 받지 않습니다.
2. 클릭하면 **같은 모니터 영역(16:9 고정, `aspect-ratio`)**에서 이미지가 0.3초 크로스페이드로 `<video controls playsinline>`로 바뀌고 즉시 `play()`. 레이아웃 이동(CLS) 없음.
3. 재생 중 모니터 우상단 타임코드가 `currentTime`을 `HH:MM:SS`로 표시하고, `● REC` 점이 1초 주기로 깜빡입니다(reduced-motion이면 고정).
4. 기본 컨트롤: 재생/일시정지 · 음소거 · 전체 화면 · 자막. 키보드(플레이어 포커스 시): Space 재생/정지, M 음소거, F 전체 화면, C 자막, ←/→ 5초 이동.
5. 한 영상이 재생되면 다른 영상은 자동 일시정지.
6. 영상이 끝나면 모니터 위에 **"다시 보기 / 썸네일로"** 두 버튼.
7. **챕터 레일 = 주차권 타임라인**: 본편 모니터 아래 가로 스크롤 띠. 각 칩은 **절취선이 있는 주차권** 모양(`code` + 시각 + `label`, hover 시 `note`). 칩 클릭 → (필요하면 플레이어로 전환 후) `currentTime = t` 재생. 재생 중 현재 챕터 칩은 노랑으로 "입차" 표시, 지난 챕터는 회색 "출차" 표시(`timeupdate`). 레일 위에 전체 10분 진행 막대(차선 모양)를 두고 챕터 위치에 눈금.
8. **다른 섹션에서 바로 재생**: 각 기능 섹션 끝에 `▶ 영상에서 보기 03:52`처럼 버튼을 두고 `playAt('full', t)` 호출 → B1 모니터 위치로 부드럽게 스크롤 후 해당 시점 재생.
   - B2 관제 → 240 · B3 유도 → 305, 내 차 찾기 → 335 · B4 AI → 280 · B5 권한 → 375, 테스트 관리자 → 390 · B6 아키텍처 → 36 · B7 회고 → 540
9. 재생 실패(파일 없음·코덱) 시 썸네일로 돌아가 "영상을 불러오지 못했습니다 · GitHub에서 보기" 링크(`https://github.com/fsclass-n/parkpick/blob/main/docs/video/파일명`) 표시.
10. 모바일: `playsinline`, 탭 한 번으로 재생, 전체 화면은 기본 컨트롤 사용. 챕터 레일은 스와이프.

## 7. 영상 파일 준비 (페이지 작성 전에 수행)

### 7.1 3분 하이라이트 만들기 — 본편의 실제 구간만 사용

새 촬영·가상 화면·새 내레이션 없이 `parkpick_final.mp4`에서 아래 구간을 잘라 이어 붙입니다(합계 180초). 구간마다 0.3초 오디오·비디오 페이드 인/아웃.

| 순서 | 본편 구간 | 길이 | 내용 (SRT 근거) |
|---|---|---|---|
| 1 | 00:00–00:12 | 12초 | 인사 · "CCTV가 빈 자리 안내판이 되는 parkpick" |
| 2 | 03:08–03:30 | 22초 | 티커 · 입구 전광판 · WebSocket 숫자 갱신 |
| 3 | 04:00–04:40 | 40초 | 실시간 관제 — 빈 자리/점유 · 3초 시뮬레이터 · 층 전환 · 이상 이벤트 |
| 4 | 04:40–05:05 | 25초 | CCTV AI 재현 — ROI 겹침 점유 판단 · 번호판 가림 |
| 5 | 05:05–05:35 | 30초 | 주차 유도 — EV · B2 조건 → 경로 → 서버 재추천 |
| 6 | 06:15–06:30 | 15초 | 일반 사용자 `/admin` → 메인 복귀 · 메뉴 미노출 |
| 7 | 07:15–07:35 | 20초 | 테스트 관리자 — 이메일 마스킹 · 권한 변경 차단 · 서버에서 한 번 더 |
| 8 | 09:35–09:51 | 16초 | 마무리 — "이미 있는 CCTV로 빈 자리 안내와 관제를 함께" · 감사 인사 |

```bash
# 출력 규격: 1280×720 · 30fps · H.264(high) · AAC 128k 스테레오 48kHz · +faststart · 목표 30MB 이하
# 구간별 (예: 3번 구간, 시작 240초, 길이 40초)
ffmpeg -y -ss 240 -t 40 -i docs/video/parkpick_final.mp4 \
  -vf "scale=1280:720,fade=t=in:st=0:d=0.3,fade=t=out:st=39.7:d=0.3" \
  -af "afade=t=in:st=0:d=0.3,afade=t=out:st=39.7:d=0.3" \
  -r 30 -c:v libx264 -profile:v high -crf 22 -pix_fmt yuv420p -c:a aac -b:a 128k -ar 48000 -ac 2 part3.mp4
# 8개 구간 동일하게 → concat(재인코딩 없이 -c copy) → -movflags +faststart docs/video/parkpick_highlight_3min.mp4

# 하이라이트 poster: 본편 04:16(층 전환 + 이상 이벤트가 함께 보이는 프레임)
ffmpeg -y -ss 256 -i docs/video/parkpick_final.mp4 -frames:v 1 -vf scale=1280:-2 docs/video/highlight-thumbnail.png

# 자막: 본편 VTT 변환 + 하이라이트 자막은 위 구간표로 SRT를 잘라 시각을 재계산해 생성
ffmpeg -y -i docs/video/parkpick_final.srt docs/video/parkpick_final.vtt
```

- 작업 파일(`part*.mp4`, concat 목록)은 `docs/video/work/`에서 만들고(이미 `.gitignore` 대상), 결과만 커밋합니다.
- 구간 경계가 문장 중간이면 ±1초 안에서 SRT 문장 끝으로 조정하고, 조정 결과를 표로 보고합니다.
- 결과 길이 3:00(±2초), 오디오·자막 싱크와 화면 하단 라벨이 본편과 같은지 확인합니다.
- 하이라이트 자막 VTT(`parkpick_highlight_3min.vtt`)는 Python 스크립트로 생성해도 됩니다. 스크립트를 남긴다면 `docs/video/tools/highlight.py`로 저장합니다.

### 7.2 영상을 Pages에서 재생하려면 (현재 구조에 맞춘 방법)

Pages는 Actions가 **`docs/site`만** 업로드하므로, 영상을 저장소에 **중복 커밋하지 말고** 배포 시점에 아티팩트로 복사합니다.

`.github/workflows/deploy.yml`의 `pages` 잡에서 `upload-pages-artifact` 직전에 단계 하나만 추가합니다(다른 잡·트리거·경로 필터는 건드리지 않음).

```yaml
      - name: Stage media for Pages
        run: |
          mkdir -p docs/site/media
          cp docs/video/parkpick_final.mp4 docs/video/parkpick_highlight_3min.mp4 \
             docs/video/video-thumbnail.png docs/video/highlight-thumbnail.png \
             docs/video/parkpick_final.vtt docs/video/parkpick_highlight_3min.vtt docs/site/media/
```

- 현재 워크플로에는 경로 필터가 없어 `main` push마다 `pages` 잡이 실행됩니다(`needs: [backend, frontend]`, `continue-on-error: true`). 트리거·`needs`는 변경하지 않습니다.
- 로컬 미리보기를 위해 `docs/site/media/`를 `.gitignore`에 추가하고, 로컬에서는 같은 파일을 복사해 확인합니다(커밋 금지).
- 본편은 `+faststart`가 이미 적용되어 있어 챕터 이동(Range 요청)이 빠릅니다. 하이라이트도 반드시 `+faststart`.
- 사이트 용량: 본편 81MB + 하이라이트 ≤30MB + 이미지 → Pages 1GB 제한 이내. `preload="none"`으로 불필요한 트래픽을 막습니다.

## 8. 기술 구현 조건

- 핵심 파일은 **`docs/site/index.html` 하나**(CSS·JS 내장). 외부 의존은 폰트 CDN(Pretendard, JetBrains Mono)만 허용, 실패해도 레이아웃 유지. **Mermaid 등 다이어그램 라이브러리 CDN 제거**, 다이어그램은 인라인 SVG/CSS.
- 프레임워크·빌드 없음. 바닐라 JS(ES2020), 즉시 실행 함수 하나.
- 데이터는 상단에 `VIDEOS`, `FLOORS`(층 레일), `FEATURES`, `ROLES`, `TROUBLES`, `STATUS_BOARD`, `TEAM`, `DOCS`, `GALLERY` 배열로 모으고, 섹션은 배열을 렌더링합니다. 자료가 늘어도 배열만 수정합니다.
- 미니 도면 좌표 함수는 `layout.js`의 `iterLayout`·`routeTo` 규칙을 옮겨 오고, 주석에 출처 파일 경로를 적습니다.
- 이미지: `docs/site/images/`에 필요한 실제 스크린샷만(스톡 사진 `garage-*`·`cctv-wall` 파일은 **사이트 폴더에서 제거하지 말고 참조만 끊을 것** — 삭제는 사용자 확인 후), `loading="lazy"`, `width/height` 지정, `alt`에 화면 이름.
- SEO·공유: `<title>parkpick — CCTV가 빈 자리 안내판이 됩니다</title>`, `meta description`, Open Graph(`og:image` = `https://fsclass-n.github.io/parkpick/media/video-thumbnail.png`), 파비콘은 인라인 SVG(P 사인).
- `lang="ko"`, `<noscript>`에서도 영상 링크·자료 링크는 보이게.
- 성능: 첫 로딩 전송량(영상 제외) 1.5MB 이하 목표, 스크린샷은 1600px 폭 JPEG(q≈80)로 이미 준비된 것 사용.

## 9. README 점검 (수정 최소화)

`README.md`는 이미 포트폴리오형으로 완성되어 있으므로 **재작성하지 않습니다.** 아래만 확인하고 없으면 추가합니다.

```markdown
### 👉 [포트폴리오 바로가기 — https://fsclass-n.github.io/parkpick/](https://fsclass-n.github.io/parkpick/)
```

- 위치: 제목·배지 바로 아래
- README의 영상 링크가 3분 하이라이트를 가리키도록 결과물 표에 1행 추가(`docs/video/parkpick_highlight_3min.mp4`)

## 10. 검증 (완료 전에 모두 수행)

1. 로컬: `docs/video/` 산출물을 `docs/site/media/`에 복사 → `cd docs/site && python -m http.server 8080` → `http://localhost:8080/` (상대 경로만 썼는지 확인)
2. Playwright(Edge)로 데스크톱 1920×1080 · 태블릿 820×1180 · 모바일 390×844 전체 페이지 스크린샷, 콘솔 오류 0건
3. 썸네일 클릭 → **같은 요소 위치**(boundingBox 동일)에서 `video.paused === false`, `currentTime` 증가
4. 챕터 칩 클릭 → `currentTime ≈ t`(±1초), 현재 챕터 표시 변경 / 기능 섹션의 `▶ 영상에서 보기` → 본편 해당 시점 재생 + 스크롤
5. 일시정지·음소거·전체 화면·자막 토글, 키보드 단축키, 종료 시 "다시 보기/썸네일로", 한 영상 재생 시 다른 영상 정지
6. 미니 도면: 4초마다 바뀐 면만 갱신되고 전광판 숫자 = 도면의 빈 면 수, `빈 자리 찾기` 경로가 통로를 따라 그려짐, 화면 밖·reduced-motion에서 정지
7. 네트워크: 첫 로딩에서 mp4 요청 0건(`preload="none"`), 스톡 이미지 요청 0건
8. 링크 전수 검사: 내부 경로 200(`media/*`, `images/*`), 외부 링크(서비스·API·GitHub blob/tree·PPTX) 열림
9. 하이라이트: 길이 180±2초, 8개 구간 경계에 끊김·무음 튐 없음, 자막 싱크
10. 푸시 후 Actions `CI & Deploy`의 GitHub Pages 잡 성공 → `https://fsclass-n.github.io/parkpick/` 200, `media/parkpick_final.mp4` 200·Range 요청 206, 실제 Pages에서 두 영상 재생·챕터 이동 재확인
11. 사실 대조: 페이지의 모든 숫자(96면 · 9테이블 · 13+5 테스트 · 16장 · 샘플 지표 4종)가 3장과 일치, 금지 표현 0건

## 11. 최종 결과물

- `docs/site/index.html` — Wayfinding Garage 포트폴리오(층별 레이아웃, 라이브 미니 도면, CCTV 모니터 월 영상 2개, 같은 자리 재생, 주차권 챕터 레일)
- `.github/workflows/deploy.yml` — `pages` 잡에 미디어 스테이징 단계 1개 추가
- `docs/video/parkpick_highlight_3min.mp4` · `highlight-thumbnail.png` · `parkpick_final.vtt` · `parkpick_highlight_3min.vtt` (+ 선택: `tools/highlight.py`)
- `.gitignore` — `docs/site/media/` 추가
- `README.md` — 포트폴리오 링크·하이라이트 행만 보강
- 최종 보고: 변경 파일 목록, 하이라이트 구간 조정표, 검증 스크린샷 3종, 확인이 필요한 정보(`[확인 필요]`), 남은 작업

---
