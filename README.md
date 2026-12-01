# ParkPick — 주차 이동체 영상 데이터 기반 AI 주차관제·유도 플랫폼

[![CI & Deploy](https://github.com/fsclass-n/parkpick/actions/workflows/deploy.yml/badge.svg)](https://github.com/fsclass-n/parkpick/actions/workflows/deploy.yml)
![Python 3.11](https://img.shields.io/badge/Python_3.11-3776AB?style=flat-square&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=flat-square&logo=fastapi&logoColor=white)
![React 19](https://img.shields.io/badge/React_19-61DAFB?style=flat-square&logo=react&logoColor=black)
![Tailwind CSS v4](https://img.shields.io/badge/Tailwind_v4-06B6D4?style=flat-square&logo=tailwindcss&logoColor=white)
![Render](https://img.shields.io/badge/Render_deployed-46E3B7?style=flat-square&logo=render&logoColor=black)
![Netlify](https://img.shields.io/badge/Netlify_demo-00C7B7?style=flat-square&logo=netlify&logoColor=white)
![GitHub Pages](https://img.shields.io/badge/GitHub_Pages-222222?style=flat-square&logo=githubpages&logoColor=white)

> **주차장 CCTV 영상을 AI 이동체 탐지·추적으로 분석해 주차면 점유를 실시간 판별하고, 빈 자리 안내·관제 대시보드·AI 운영 리포트를 제공하는 B2B 주차관제 SaaS**

**과정 주제** AI 모델 및 K-AI 데이터 분석을 통한 기업 수요 반영 비즈니스 플랫폼 구축 · **팀** 3조 (4인)

---

## 01. 프로젝트 소개

대형 주차장에서 운전자는 빈 자리를 찾아 배회하고, 운영사는 수십 대의 CCTV를 사람이 상시 주시할 수 없습니다. **ParkPick**은 기존 주차장 CCTV와 AI Hub '주차 관련 이동체 인지 영상' 등 K-AI 공공 데이터셋으로 학습하는 객체 탐지·추적 모델을 결합해, 차량·보행자·이륜차 등 이동체를 실시간 인식하고 주차면 점유 상태를 판별합니다.

- **운전자**: 입구에서 가장 가까운 빈 주차면과 진입 경로를 안내받고, 차량 번호로 '내 차 찾기'까지 가능
- **운영 관리자**: 실시간 관제 대시보드, 장기·불법·역주행 이상 이벤트 알림, Gemini 기반 AI 운영 리포트
- **체험 사용자**: 별도 가입 없이 '테스트 관리자'로 관리자 화면을 읽기 전용으로 열람

**핵심 가치** — 별도 센서 설치 없이 기존 CCTV만으로 주차면 상태를 디지털화해, 주차장 회전율·혼잡도 데이터를 운영 의사결정 근거로 전환합니다.

## 02. 핵심 기능

| 기능 | 설명 | 구현 방식 |
|---|---|---|
| **실시간 주차 관제** | 층·구역·주차면 맵에서 빈자리/점유/장애인/전기차/예약/이상 6종 상태를 색상으로 표시 | WebSocket 푸시 + SVG 주차면 맵, 관제 다크 테마 |
| **주차 유도** | 입구 기준 가장 가까운 빈 주차면 추천과 진입 경로 안내 | 도면 그리드 좌표 + 거리순 추천 API |
| **내 차 찾기** | 차량 번호 입력 시 인식된 주차 위치·입차 시각 조회 | 번호판 인식 결과와 주차면 좌표 연결 |
| **영상 분석 뷰** | CCTV 프레임 위 탐지 바운딩 박스·추적 ID 오버레이 | 샘플 영상 시뮬레이션(실 스트림 연동 인터페이스 확보) |
| **AI 운영 리포트** | 점유율·회전율·혼잡도 통계와 Gemini 운영 리포트 자동 생성 | pandas 집계 + Gemini API(키 없으면 템플릿 대체) |
| **3단계 권한 모델** | 일반 사용자 / 운영 관리자(보안 키) / 테스트 관리자(읽기 전용) | JWT role 클레임 + 미들웨어 쓰기 403 차단 |

## 03. 프로젝트 결과물

| 구분 | 자료 | 링크 |
|---|---|---|
| 🌐 서비스 | Render 프런트엔드 | https://parkpick.onrender.com |
| 🎮 데모 | Netlify Mock 데모 (백엔드 불필요) | https://parkpick.netlify.app |
| ⚙️ API | Backend API · Swagger `/docs` | https://parkpick-api.onrender.com |
| 📖 소개 | 프로젝트 포트폴리오 페이지 | https://fsclass-n.github.io/parkpick/ |
| 🎬 시연 | 10분 발표·시연 영상 / 3분 · 60초 하이라이트 | [본편](docs/video/parkpick_final.mp4) · [3분 하이라이트](docs/video/parkpick_highlight_3min.mp4) · [60초](docs/video/parkpick_highlight.mp4) · [자막](docs/video/parkpick_final.srt) |
| 📊 발표 | 온라인 발표 · 발표자료 PPTX | [온라인 발표 보기](https://fsclass-n.github.io/parkpick/present.html) · [PPTX 다운로드](docs/프로젝트_발표자료.pptx) |
| 📄 산출물 | 진행일지·산출물(hwpx)·PDF | [docs/](docs/README.md) · [docs/pdf/](docs/pdf) |
| 💻 소스 | 소스코드 | https://github.com/fsclass-n/parkpick |

## 04. 서비스 시연

[![parkpick 10분 발표·시연](docs/images/demo-thumbnail.png)](docs/video/parkpick_final.mp4)

> 10분 본편(1080p, 내레이션 홍기흥): 0:00 PPT 발표 → 3:00 일반 사용자 시연 → 6:30 테스트 관리자 시연 → 9:00 회고·Q&A

| 홈·실시간 현황 | 주차 관제 맵 |
|---|---|
| ![홈](docs/images/main.jpg) | ![관제](docs/images/monitor.jpg) |
| **CCTV 영상 분석** | **주차 유도** |
| ![영상분석](docs/images/monitor-cctv.jpg) | ![유도](docs/images/guide.jpg) |
| **내 차 찾기** | **모바일 드로어** |
| ![내차찾기](docs/images/findcar.jpg) | ![모바일](docs/images/mobile-drawer.jpg) |

**테스트 계정으로 바로 체험 가능합니다.**

| 구분 | 이메일 | 비밀번호 | 권한 |
|---|---|---|---|
| 일반 사용자 | user@parkpick.com | User1234! | 관제·유도·내 차 찾기·리포트 (차량 12가3456) |
| 테스트 관리자 | testadmin@parkpick.com | Admin1234! | 관리자 화면 **읽기 전용** — 쓰기 시도 시 403·번호판 마스킹 |

## 05. 기술 스택

| 영역 | 기술 | 선택 이유·역할 |
|---|---|---|
| **Frontend** | React 19 · Vite · Tailwind CSS v4 · React Router · Recharts · FontAwesome | 컴포넌트 기반 관제 대시보드, 디자인 토큰(주차 상태 컬러 시스템), 라우트 lazy 로딩 |
| **Backend** | Python 3.11 · FastAPI · SQLAlchemy 2.0 · Pydantic v2 · PyJWT | 비동기 REST + WebSocket 동시 제공, `/docs` 자동 문서, 요청 검증과 응답 스키마 공유 |
| **Database** | TiDB Cloud (MySQL 호환) / SQLite | `DATABASE_URL` 하나로 로컬(SQLite)↔운영(TiDB) 전환하는 동일 코드 |
| **AI / Data** | OpenCV · NumPy · Ultralytics YOLO · ByteTrack 계열 추적 · OCR 추상화 · pandas | AI Hub 라벨→YOLO 변환, ROI 점유 판별(프레임 디바운싱), 번호판 OCR·마스킹 |
| **Generative AI** | Google Gemini | 점유·이벤트 데이터 기반 일/주간 운영 리포트 자동 생성 |
| **Infra** | Docker · Render Blueprint · Netlify · GitHub Actions · GitHub Pages | Deploy Hook 없는 Git 연동 자동 배포, 서비스별 변경 경로 필터 |

## 06. 시스템 아키텍처

```mermaid
flowchart LR
    subgraph 클라이언트
        FE["React SPA<br/>홈·관제·유도·내차찾기·관리자"]
    end
    subgraph "Backend (FastAPI)"
        RT["REST API<br/>auth·parking·reports·stats·admin"]
        MW["권한 미들웨어<br/>test_admin 쓰기 403"]
        WS["WebSocket /ws/live"]
        IG["수집 API /api/ingest"]
    end
    subgraph "AI 파이프라인"
        CV["탐지·추적 (YOLO·ByteTrack)"]
        OCC["ROI 점유 판별<br/>프레임 디바운싱"]
        OCR["번호판 OCR·마스킹"]
    end
    DB[("TiDB / SQLite<br/>users·spaces·logs·events·reports")]
    EXT["Gemini 리포트<br/>공공데이터 주차장 API"]

    FE -- "REST · JWT" --> MW --> RT
    FE <-. "실시간 푸시" .-> WS
    CV --> OCC --> IG --> RT
    OCR --> IG
    RT --> DB
    RT --> EXT
    RT --> WS
```

## 07. 데이터베이스 설계 (ERD)

```mermaid
erDiagram
    users ||--o{ audit_logs : performs
    parking_lots ||--|{ floors : has
    floors ||--|{ zones : has
    zones ||--|{ spaces : has
    spaces ||--o{ occupancy_logs : records
    spaces ||--o{ events : raises
    users {
        int id PK
        string email
        string role "user / admin / test_admin"
    }
    spaces {
        int id PK
        string code "B1-A01"
        string status "free·occupied·disabled·ev·reserved·alert"
        int x1 "도면 그리드 좌표"
    }
    occupancy_logs {
        int id PK
        string plate_masked "12가 ****"
        datetime occupied_at
    }
    events {
        int id PK
        string type "장기·불법·역주행·위험"
        string status "open·ack·resolved"
    }
    reports {
        int id PK
        string period "daily·weekly"
        text content "Gemini/템플릿"
    }
```

설계 특징: 주차장 도면 좌표(x1·y1·x2·y2·lane)를 `backend/app/services/layout.py`와 `frontend/src/mock/layout.js`가 같은 규칙으로 공유하고, 개인정보(번호판)는 저장 시점부터 마스킹 컬럼으로 관리합니다.

## 08. 프로젝트 구조

```
parkpick/
├── backend/                 # FastAPI API 서버 (자기완비: requirements·Dockerfile)
│   ├── app/
│   │   ├── routers/         # auth·parking·ingest·reports·ws
│   │   ├── services/        # audit·stats·masking·layout·oauth
│   │   ├── middleware.py    # test_admin 쓰기 403 (최종 방어선)
│   │   ├── deps.py·security.py·realtime.py·models.py·seed.py
│   │   └── main.py          # /api/health·/health·/healthz
│   └── tests/               # pytest 13건
├── frontend/                # React + Vite + Tailwind v4 (자기완비: Dockerfile)
│   ├── src/pages/           # 홈·로그인·관제·유도·내차찾기·리포트·마이페이지·admin 5종
│   ├── src/components/      # Layout·Header·ParkingMap·VideoAnalysisView·LedSign…
│   ├── src/mock/            # server.js·layout.js — 백엔드 없는 데모
│   └── src/lib/             # api·realtime(재연결)·config
├── ai/                      # 탐지·추적·점유·OCR·마스킹·라벨 변환·학습 (자기완비)
│   ├── occupancy.py         # ROI 점유 판별 + 프레임 디바운싱
│   ├── convert_aihub_labels.py  # AI Hub JSON → YOLO
│   └── tests/               # pytest 5건
├── docs/                    # 산출물·진행일지·pdf·발표자료·영상·site·tools
├── .github/workflows/       # deploy.yml — CI(pytest·빌드) + Pages 배포
├── render.yaml              # Render Blueprint (API + Static, checksPass)
├── netlify.toml             # Netlify 데모(frontend 변경 시만 빌드)
└── docker-compose.yml
```

## 09. 핵심 기능 구현

**3단계 권한·읽기 전용 테스트 관리자** — JWT에 `role: test_admin` 클레임을 심고, `middleware.py`가 `POST·PUT·PATCH·DELETE` 요청을 403으로 일괄 차단합니다. 프런트엔드의 버튼 비활성·토스트는 UX 보조이고 서버가 최종 방어선입니다. 테스트 관리자 응답은 `services/masking.py`로 번호판(12가 \*\*\*\*)·이메일을 마스킹합니다.

**실시간 점유 파이프라인** — AI 워커가 `/api/ingest/occupancy`로 탐지 결과를 유입하면 백엔드가 `Space.status`와 `occupancy_logs`를 갱신하고 `/ws/live` 구독자에게 브로드캐스트합니다. `occupancy.py`는 단발 탐지가 아닌 N프레임 디바운싱으로 점유를 확정해 트럭 통과·보행자 지나감 같은 오탐을 걸러냅니다.

**백엔드 없는 프런트 데모(Mock)** — `mock/server.js`가 API 응답·WebSocket·권한을 시뮬레이션하고, 도면 좌표 규칙은 백엔드 `layout.py`와 동일하게 유지합니다. 덕분에 Netlify 정적 배포만으로도 전 화면을 시연할 수 있습니다.

## 10. 기술적 문제 해결

| Problem → Solution | 내용 |
|---|---|
| **페이지 이동 시 화면이 하얗게 됨** | 최신 Chromium의 `window.scrollTo`가 Promise를 반환해 `useEffect` 클린업으로 해석되던 문제 → 콜백을 블록`{}`으로 작성하는 규칙을 AGENTS.md에 명문화, 재발 방지 |
| **모바일 드로어가 헤더 높이로 잘림** | 드로어 높이가 뷰포트가 아닌 헤더로 제한되는 레이아웃 문제 → 오버레이·높이 구조 수정, 실기기 크기로 스크린샷 검증 |
| **`TestClient.delete(json=)` TypeError** | 설치된 Starlette 버전이 delete의 `json` 인자 미지원 → 호환 호출 방식으로 테스트 수정, 버전 의존성 명시 |
| **시드 데이터 AttributeError (B1-C05)** | 주차면 생성 순서와 코드 불일치로 `None.status` 접근 → 시드 데이터·로직 보정, 테스트로 회귀 확인 |
| **pip requirements 인코딩 오류** | Windows pip 24가 requirements.txt를 cp949로 읽어 한글 주석에서 실패 → 첫 줄 `# -*- coding: utf-8 -*-` 선언으로 해결 |
| **Render API 응답 지연(콜드 스타트)** | 무료 티어 슬립으로 `/api/health`가 외부 체크에서 100초 초과 → `/health`·`/healthz`·HEAD 별칭 추가, 외부 감시 도구 대응 방향 정리 |
| **프런트 초기 번들 500kB 경고** | Vite 빌드 청크 경고 → 관제·리포트·관리자 라우트 `lazy()` 로딩으로 초기 번들 분할 |

## 11. 성능 개선

- **초기 번들 분할**: `React.lazy`로 무거운 라우트(관제·리포트·관리자·리포트 패널)를 지연 로딩해 초기 로드에 필요한 청크를 분리 — Vite 청크 경고(>500kB) 해소
- **점유 판별 안정화**: 단발 탐지가 아닌 N프레임 디바운싱으로 일시적 오탐(지나가는 차량·사람)에 의한 상태 깜빡임 억제 — `ai/tests` 케이스로 검증
- **측정이 필요한 항목**: API 응답 시간, WebSocket 동시 연결 수, 모델 추론 FPS·정량 mAP는 실데이터 환경 확보 후 계측 예정 (임의 수치 미기재)

## 12. 팀원 역할 및 기여도

| 이름 | 역할 | 직접 구현·기여 |
|---|---|---|
| **박미금 (조장)** | PM / 프런트엔드·UI/UX | 프로젝트 총괄, 공통 레이아웃(헤더·드로어·푸터·Top 버튼), 로그인 Split·주차면 맵·관제 대시보드·관리자 화면, '관제실×노면 표시' UI 개편 |
| **홍기흥 (발표)** | 백엔드 & 인프라 | FastAPI 전체(인증·권한 미들웨어·주차·수집·리포트·WS), 시드·감사 로그, Docker·render.yaml·netlify.toml·CI/CD, 발표 영상 내레이션 |
| **김모란** | AI 모델링 (CV) | ai/ 패키지 — 라벨 변환·점유 디바운싱·OCR·마스킹·추론 스캐폴딩·테스트 |
| **이오리** | 데이터 분석 & 문서화 | pandas 통계, 공공데이터·Gemini 프롬프트, 산출물·진행일지·발표자료 |

**협업 방식**: `main(배포)·dev(통합)·feature/*` 브랜치 + PR 리뷰(최종 승인 조장), 모델 추론 API는 김모란+홍기흥, 대시보드 통계는 이오리+박미금 페어로 진행했습니다.

## 13. 실행 방법

```bash
# 0) 환경 변수 (키 이름·설명은 .env.example 참고)
cp .env.example .env

# 1) 백엔드 (Python 3.11)
python -m venv .venv
.venv/Scripts/activate            # macOS/Linux: source .venv/bin/activate
pip install -r backend/requirements.txt   # AI 추론/학습: -r ai/requirements.txt
cd backend && uvicorn app.main:app --reload    # http://localhost:8000/docs

# 2) 프런트엔드
cd frontend && npm install && npm run dev       # http://localhost:5173
#    백엔드 없이 Mock 데모: VITE_USE_MOCK=true npm run dev

# 3) 테스트
cd backend && python -m pytest -q       # API·권한·읽기전용·WS·통계 (13건)
python -m pytest -q ai/tests            # 점유·OCR·라벨 변환 (5건)
cd frontend && npm run build

# 4) Docker 통합 실행
docker compose up --build
```

## 14. 자동 배포 (Deploy Hook 미사용)

`main` push → GitHub Actions CI 통과 → 각 플랫폼 Git 연동으로 자동 배포됩니다.

| 대상 | 방식 | 개별 배포 조건 |
|---|---|---|
| Render API / 프런트 | `render.yaml` Blueprint, `autoDeployTrigger: checksPass` | `rootDir` + `buildFilter` (`backend/**`·`frontend/**`) |
| Netlify 데모 | `netlify.toml` Git 연동 | `frontend/` 변경 시에만 빌드 |
| GitHub Pages | Actions 배포 잡 | `docs/site` → Pages |

**최초 1회 설정**: Render(New → Blueprint → 이 저장소 → `sync:false` 비밀 값 입력) · Netlify(Import from Git → 사이트명 `parkpick`) · GitHub(Settings → Pages → GitHub Actions).

## 15. 향후 개선 사항

- AI Hub 실 데이터 확보 후 YOLO 학습·정량 mAP 평가, 실 CCTV ROI 캘리브레이션·스트림 연동
- TiDB Cloud 전환(`DATABASE_URL`)·시드/마이그레이션 정비, 백엔드 슬립 방지
- OAuth·공공데이터 주차장·Gemini 실키 연동 검증
- 다중 주차장(테넌트)·알림 채널·모바일 앱 확장

## 📄 문서

- [플랫폼 표준 아키텍처·UI/UX 가이드](docs/산출물/플랫폼_표준_아키텍처_UIUX_가이드.md) · [요구사항 정의서](docs/산출물/요구사항_정의서.md) · [요구사항 명세서](docs/산출물/요구사항_명세서.md)
- [시스템 설계서](docs/산출물/시스템_설계서.md) · [화면 설계서](docs/산출물/화면_설계서.md) · [AI 모델 성능 평가서](docs/산출물/AI_모델_성능_평가서.md) · [데이터 분석 보고서](docs/산출물/데이터_분석_보고서.md)
- [단계별 산출물(hwpx)](docs/산출물) · [프로젝트 진행일지](docs/프로젝트_진행일지/진행일지.md) · [PDF 모음](docs/pdf) · [작업 기록](docs/md/) · [GitHub About 설정안](docs/github-about.md)
