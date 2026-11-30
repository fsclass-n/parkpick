# -*- coding: utf-8 -*-
"""parkpick 진행일지·산출물 문서 콘텐츠.

실제 구현 내용(backend/, frontend/, ai/, render.yaml, netlify.toml,
.github/workflows, docs 산출물 md)을 근거로 작성했다.
"""

PROJECT = 'ParkPick'
SUBTITLE = 'ParkPick — K-AI 주차 이동체 인지 영상 기반 AI 주차관제·유도 플랫폼'
COURSE = '[K-Digital] 심화_생성형 AI와 AWS 클라우드를 활용한 풀스택 & 자동화 실무 개발 Final-Project'
TEAM = '3조 · 박미금(조장) · 김모란 · 이오리 · 홍기흥'
SITE = 'https://parkpick.onrender.com · API https://parkpick-api.onrender.com · Demo https://parkpick.netlify.app'
REPO = 'https://github.com/fsclass-n/parkpick'

PERIODS = {
    1: '2026년 11월 23일(월) ~ 11월 24일(화)',
    2: '2026년 11월 25일(수) ~ 11월 27일(금)',
    3: '2026년 11월 30일(월) ~ 12월 09일(수)',
    4: '2026년 12월 10일(목) ~ 12월 17일(목)',
    5: '2026년 12월 18일(금) ~ 12월 21일(월)',
}
STAGE_NAMES = {1: '1단계 기획·분석', 2: '2단계 설계', 3: '3단계 구현',
               4: '4단계 배포', 5: '5단계 피드백'}


def meta(stage):
    return [
        ['프로젝트', SUBTITLE],
        ['과정', COURSE],
        ['단계', STAGE_NAMES[stage]],
        ['기간', PERIODS[stage]],
        ['작성', TEAM],
        ['서비스', SITE],
        ['저장소', REPO],
    ]


# ------------------------------------------------------------------
# 진행일지 (5단계) — 라벨: [줄, ...]
# ------------------------------------------------------------------

JOURNALS = [
    {
        'src': 'docs/프로젝트_진행일지_1단계_기획분석.hwpx',
        'fills': {
            '주제': ['K-AI 주차 이동체 인지 영상 기반', 'AI 주차관제·유도 플랫폼 기획'],
            '팀원': ['박미금(조장)', '홍기흥·김모란·이오리'],
            '수행과제': [
                '· 서비스 콘셉트·프로젝트명(ParkPick) 확정',
                '· 주차관제 시장·유사 서비스 조사 (카카오T 주차, 아이파킹, 모두의주차장)',
                '· AI Hub 주차 관련 이동체 인지 영상 데이터셋 구조 분석',
                '· 요구사항 정의서·요구사항 명세서 작성',
                '· 기술 스택 선정 및 단계별 일정 수립',
            ],
            '도달목표': [
                '· B2B 주차관제 SaaS 범위와 사용자 3유형(일반·운영 관리자·테스트 관리자) 확정',
                '· 기능 요구사항 FR-01~FR-14, 비기능 요구사항 NFR-01~NFR-07 도출',
            ],
            '지시사항': [
                '· 과정 주제: AI 모델 및 K-AI 데이터 분석을 통한 기업 수요 반영 비즈니스 플랫폼 구축',
                '· AI Hub 등 공공 데이터 출처와 외부 API 연동 계획을 문서에 명시',
            ],
            '수행사항': [
                '· 주차장 CCTV를 AI로 분석해 빈 자리 안내·관제하는 B2B 서비스로 주제 확정',
                '· AI Hub 데이터셋 라벨 스키마(객체·클래스·바운딩 박스) 조사, YOLO 변환 방식 검토',
                '· 사용자 권한 모델 확정: 일반 사용자 / 운영 관리자(보안 키) / 테스트 관리자(읽기 전용)',
                '· 기술 스택 선정: FastAPI·React(Vite)·Tailwind v4·TiDB·YOLO·ByteTrack·Gemini',
                '· 팀 역할 분담: 박미금(PM·프런트), 홍기흥(백엔드·인프라·발표), 김모란(AI), 이오리(데이터·문서)',
            ],
            '미수행사항': [
                '· AI Hub 실 데이터 다운로드(활용 신청·승인 절차 필요)',
                '· TiDB Cloud 클러스터 생성 및 접속 정보 확보',
            ],
            '수행결과': [
                '· 산출물 01 기획·분석 문서(요구사항·시나리오·기술 스택·일정·위험) 완성',
                '· 요구사항 정의서·요구사항 명세서 md 작성',
            ],
            '마감회의': [
                '· 관제 화면은 다크 테마, 일반 화면은 라이트 테마 기본으로 합의',
                '· 테스트 관리자는 화면 열람만 허용하고 쓰기는 서버에서 차단하기로 결정',
            ],
            '문제점': [
                '· 공공데이터 주차장 API가 지역 한정(예: 성동구)이라 대상 주차장 위치에 맞는 API 재선정 필요',
                '· 차량 번호판 개인정보 이슈 → 조회·열람 시 마스킹 방침 수립',
            ],
            '미해결 사항및 과제': [
                '· AI Hub 데이터 활용 승인 일정 확인',
                '· Google·Naver·Kakao OAuth 클라이언트 등록 일정',
            ],
            '차기 주제': ['시스템 아키텍처·DB·API·화면 설계'],
        },
    },
    {
        'src': 'docs/프로젝트_진행일지_2단계_설계.hwpx',
        'fills': {
            '주제': ['ParkPick 시스템·데이터·API·', '화면 설계'],
            '팀원': ['박미금(조장)', '홍기흥·김모란·이오리'],
            '수행과제': [
                '· 시스템 설계서·화면 설계서·플랫폼 표준 아키텍처/UIUX 가이드 작성',
                '· DB 스키마·API 명세·권한 모델·실시간 채널 설계',
                '· AI 추론 파이프라인(탐지→추적→점유 판별→번호판 OCR) 설계',
            ],
            '도달목표': [
                '· 구현에 바로 착수 가능한 수준의 설계 산출물 완성',
                '· 프런트·백엔드·AI 경계와 데이터 계약(API·WebSocket 스키마) 확정',
            ],
            '지시사항': [
                '· 권한 검증은 반드시 백엔드가 최종 수행, 프런트는 표시 목적으로만 분기',
                '· 대용량 영상·모델 가중치는 Git 제외, 외부 저장소로 관리',
            ],
            '수행사항': [
                '· React–FastAPI–AI 모듈 3계층 구조와 요청 흐름 설계',
                '· 주차면 6상태(빈자리·점유·장애인·전기차·예약·이상)와 상태 컬러 시스템 정의',
                '· JWT role 클레임(user/admin/test_admin)과 테스트 관리자 미들웨어 차단 설계',
                '· 주차장 도면 그리드 좌표 규칙 설계(backend layout.py ↔ frontend mock 동기화)',
                '· WebSocket 실시간 점유·이벤트 푸시 채널, REST API 20여 개 엔드포인트 명세',
                '· 화면 설계: 홈·로그인·관제·유도·내차찾기·리포트·마이페이지·관리자 5종',
            ],
            '미수행사항': [
                '· 실 CCTV 영상 ROI 좌표 캘리브레이션(샘플 영상 확보 후 수행)',
            ],
            '수행결과': [
                '· 시스템 설계서·화면 설계서·UI/UX 표준 가이드 완성',
                '· 디렉터리 구조·환경 변수 규칙·브랜치 전략 문서화',
            ],
            '마감회의': [
                '· API 응답 스키마(주차면·요약·유도·리포트)를 프런트 Mock 서버와 동일하게 유지하기로 합의',
            ],
            '문제점': [
                '· 프런트 Mock 과 백엔드 응답이 어긋날 위험 → mock/server.js 를 API 계약으로 관리',
            ],
            '미해결 사항및 과제': [
                '· TiDB vs SQLite 이중 지원 구성 방법 검토(DATABASE_URL 전환)',
            ],
            '차기 주제': ['백엔드·프런트엔드·AI 모듈 구현 및 단위 테스트'],
        },
    },
    {
        'src': 'docs/프로젝트_진행일지_3단계_구현.hwpx',
        'fills': {
            '주제': ['ParkPick 전체 기능 구현', '(백엔드·프런트·AI·테스트)'],
            '팀원': ['박미금(조장)', '홍기흥·김모란·이오리'],
            '수행과제': [
                '· FastAPI 백엔드: 인증·권한·주차·관리자·WebSocket·수집·리포트 API',
                '· React 프런트엔드: 공통 레이아웃·12개 화면·Mock 모드',
                '· AI 모듈: 라벨 변환·점유 판별·번호판 OCR·마스킹·추론 파이프라인',
                '· 단위 테스트(pytest)와 프런트 빌드 검증',
            ],
            '도달목표': [
                '· 로컬에서 회원가입→로그인→관제→유도→리포트 전 과정 동작',
                '· 테스트 관리자 쓰기 차단이 서버에서 403으로 강제되는 것 검증',
            ],
            '지시사항': [
                '· 비밀 키는 .env 로만 관리, .env.example 에 키 이름과 설명만 기재',
                '· requirements.txt 는 backend/ai 디렉터리별로 분리 관리',
            ],
            '수행사항': [
                '· 백엔드: JWT 인증·OAuth 콜백·테스트 계정·관리자 미들웨어(test_admin 쓰기 403)·',
                '  주차 요약/주차면/유도/내차찾기 API·WebSocket·점유 수집·Gemini 리포트·감사 로그',
                '· 프런트: 헤더/GNB/모바일 드로어/푸터/Top버튼 공통 레이아웃, Split 로그인·',
                '  소셜 버튼·비밀번호 규칙, 관제 다크 테마, 주차면 맵, 관리자 5화면, 읽기 전용 배지',
                '· AI: AI Hub 라벨→YOLO 변환, ROI 점유 판별(프레임 디바운싱), 번호판 OCR 추상화,',
                '  번호판·얼굴 블러 마스킹, 영상 추론 파이프라인 스캐폴딩',
                '· 테스트: 백엔드 pytest 13건, AI 테스트 5건 작성·통과',
            ],
            '미수행사항': [
                '· 실 YOLO 가중치 학습(데이터셋 미확보로 스캐폴딩까지)',
                '· 공공데이터 주차장 API 실연동(키 발급 대기)',
            ],
            '수행결과': [
                '· 백엔드 테스트 13/13, AI 5/5 통과, 프런트 프로덕션 빌드 성공',
                '· 모니터·리포트·관리자 라우트 lazy 로딩으로 초기 번들 분할',
                '· 시드 데이터(층·구역·주차면·이벤트·리포트)로 데모 시나리오 확보',
            ],
            '마감회의': [
                '· 최신 Chromium 의 window.scrollTo 가 Promise 를 반환해 useEffect 클린업 오류 발생',
                '  → 콜백을 블록{} 으로 작성하는 규칙을 AGENTS.md 에 추가',
                '· 모바일 드로어가 헤더 높이로 잘리는 문제 수정 확인',
            ],
            '문제점': [
                '· TestClient.delete(json=) 미지원 버전 → 호환 방식으로 테스트 수정',
                '· 시드 데이터 누락(B1-C05)으로 인한 AttributeError → 시드 로직 보정',
                '· Windows pip 의 requirements 인코딩(cp949) 오류 → utf-8 헤더 주석으로 해결',
            ],
            '미해결 사항및 과제': [
                '· Gemini·OAuth·공공데이터 키 등록 후 실연동 검증',
                '· AI Hub 실 데이터로 mAP 정량 평가',
            ],
            '차기 주제': ['Render·Netlify·GitHub Pages 배포 및 CI/CD 자동화'],
        },
    },
    {
        'src': 'docs/프로젝트_진행일지_4단계_배포.hwpx',
        'fills': {
            '주제': ['ParkPick 프로덕션 배포', '(Render·Netlify·CI/CD)'],
            '팀원': ['박미금(조장)', '홍기흥·김모란·이오리'],
            '수행과제': [
                '· Render Blueprint 로 API·정적 사이트 배포, 자동 배포(checksPass) 구성',
                '· Netlify 데모 배포, GitHub Actions CI·GitHub Pages 안내 페이지',
                '· Docker/Dockerfile·nginx 설정, 배포 검증',
            ],
            '도달목표': [
                '· main 푸시 시 테스트 통과 후 자동 배포되는 파이프라인 완성',
                '· Deploy Hook 없이 Git 연동 배포(서비스별 변경 경로 필터) 동작',
            ],
            '지시사항': [
                '· RENDER_*_DEPLOY_HOOK 사용 금지 → 저장소 연동·checksPass 방식으로 자동 배포',
                '· 배포 환경 비밀 값은 플랫폼 대시보드에만 등록',
            ],
            '수행사항': [
                '· render.yaml: parkpick-api(web)·parkpick(static) 분리, 빌드 필터·헬스체크 경로 설정',
                '· netlify.toml: frontend/ 변경 시에만 빌드, SPA 리라이트·Mock 데모 모드',
                '· GitHub Actions: pytest(백엔드·AI)→프런트 빌드→GitHub Pages(docs/site) 배포',
                '· 헬스체크 별칭 추가(/health·/healthz·HEAD /api/health)로 외부 감시 대응',
                '· backend/Dockerfile·frontend/Dockerfile+nginx.conf·docker-compose.yml 작성',
                '· .env.example 정비, Render 대시보드 환경 변수 등록 절차 정리',
            ],
            '미수행사항': [
                '· TiDB 전환(DATABASE_URL 연결) — 현재 SQLite 로 동작 중',
            ],
            '수행결과': [
                '· Pages·Netlify·Render 프런트 HTTP 200 확인, Actions 워크플로 통과',
                '· 백엔드·프런트·문서가 각각 독립 배포 단위로 분리됨',
            ],
            '마감회의': [
                '· Render 무료 티어 콜드 스타트로 API 첫 응답이 늦는 현상 공유',
                '  → 헬스체크 별칭과 주기적 ping(외부 감시)으로 대응하기로 합의',
            ],
            '문제점': [
                '· Render API 가 health 체크에 100초 이상 응답하지 않는 현상 → 원인(슬립·빌드 지연) 점검',
            ],
            '미해결 사항및 과제': [
                '· 백엔드 슬립 방지(유료 플랜 또는 외부 감시)',
                '· 커스텀 도메인·HTTPS 인증서, 로그·알림 채널 정비',
            ],
            '차기 주제': ['UI 개편·권한 보강·발표자료·시연 영상 제작(피드백 단계)'],
        },
    },
    {
        'src': 'docs/프로젝트_진행일지_5단계_피드백.hwpx',
        'fills': {
            '주제': ['운영 피드백 반영 및', '발표 산출물 제작'],
            '팀원': ['박미금(조장)', '홍기흥·김모란·이오리'],
            '수행과제': [
                '· UI 전면 개편(관제실×노면 표시 콘셉트)과 요구사항 충족 여부 점검',
                '· 발표자료(pptx)·10분 발표 영상·하이라이트·자막 제작',
                '· HWPX 산출물 5종·진행일지 완성, 최종 회고',
            ],
            '도달목표': [
                '· 요구사항(FR·NFR) 충족 여부를 표로 점검하고 잔여 과제를 명문화',
                '· 발표에 바로 사용할 수 있는 자료·영상·문서 완성',
            ],
            '지시사항': [
                '· 검증되지 않은 수치·가짜 데이터는 화면과 문서에 넣지 않음(샘플 표기)',
            ],
            '수행사항': [
                '· 홈 대개편: 히어로·LED 전광판(LedSign)·실시간 티커(LiveTicker)·갤러리형 섹션',
                '· 헤더·푸터·관리자 레이아웃 정비, favicon 추가, 모바일 드로어 개선',
                '· 발표자료 pptx 자동 제작 파이프라인(docs/pptx_build: 캡처→슬라이드 렌더)',
                '· 발표 영상 제작 도구(docs/video/tools: 장면 녹화·TTS·자막·합성),',
                '  본편 parkpick_final.mp4·60초 하이라이트·SRT 자막 산출',
                '· 요구사항 명세서·단계별 산출물(hwpx)·진행일지 정리, 회고 작성',
            ],
            '미수행사항': [
                '· AI Hub 실 데이터 학습·정량 mAP 평가(향후 과제로 이월)',
            ],
            '수행결과': [
                '· 발표자료·영상·자막·산출물 문서 완성, main 브랜치 반영',
                '· UI 개편 후 주요 화면 스크린샷·콘솔 오류 0건 확인',
            ],
            '마감회의': [
                '· 발표는 홍기흥(백엔드·인프라)이 진행, 시연은 Netlify 데모 기준으로 구성',
            ],
            '문제점': [
                '· 발표 영상 장면 타이밍·TTS 내레이션 속도 조정에 반복 작업 발생',
            ],
            '미해결 사항및 과제': [
                '· 실 CCTV 연동·모델 고도화·TiDB 전환·다중 주차장(테넌트) 지원',
            ],
            '차기 주제': ['최종 발표(12/22~23 주)'],
        },
    },
]


# ------------------------------------------------------------------
# 산출물 5종
# ------------------------------------------------------------------

DELIVERABLES = [
    # ============================ 01 기획·분석 ============================
    {
        'out': 'docs/산출물/01_기획분석_산출물.hwpx',
        'doc_title': 'ParkPick  ·  01. 기획·분석 산출물',
        'stage': 1,
        'blocks': [
            ('h1', '1. 프로젝트 개요 및 추진 목적'),
            ('p', 'ParkPick 은 주차장 CCTV 영상을 AI 객체 탐지·추적 모델로 분석해 차량·보행자·이륜차 등 이동체를 실시간으로 인식하고, 주차면 점유 상태를 판별해 운전자에게 빈 자리를 안내하고 관리자에게 관제 대시보드를 제공하는 B2B 주차관제 플랫폼이다. AI Hub의 \'주차 관련 이동체 인지 영상\' 등 K-AI 공공 데이터셋으로 모델을 학습하고, 점유율·회전율·혼잡도 데이터를 분석해 Gemini 기반 AI 운영 리포트까지 자동 생성하는 것을 목표로 한다.'),
            ('table', ['항목', '내용'], [18, 82], [
                ['핵심 가치', '주차면 상태를 영상 AI로 실시간 판별하고 빈 자리까지 안내해, 주차장 회전율과 이용자 편의를 동시에 높인다'],
                ['추진 목적', 'K-AI 데이터셋·객체 탐지/추적·클라우드 배포를 하나의 서비스로 통합해 실무형 주차관제 플랫폼을 4인 팀으로 구현'],
                ['대상 사용자', '주차장 이용 운전자(일반 사용자), 주차장 운영 관리자, 기능 체험용 테스트 관리자'],
                ['입력', '주차장 CCTV 영상·프레임, ROI(주차면) 좌표, AI 추론 결과(JSON), 차량 번호'],
                ['출력', '실시간 주차면 상태·주차 유도·이벤트 알림·AI 운영 리포트·통계 대시보드'],
                ['결과물', '운영 서비스(Render)·데모(Netlify)·API 문서·소스 코드·발표자료·발표 영상·안내 페이지(Pages)'],
            ], ['label', 'text']),
            ('h1', '2. 배경 및 문제 정의'),
            ('table', ['문제', '현상', '해결 방향'], [22, 38, 40], [
                ['빈 자리 탐색 낭비', '운전자가 주차장을 배회하며 빈 자리를 찾아 시간·연료·혼잡을 유발', '점유 상태를 실시간 계산해 가장 가까운 빈 주차면과 진입 경로를 안내'],
                ['수기 관제의 한계', 'CCTV 모니터를 사람이 상시 주시할 수 없어 장기·불법 주차를 놓침', 'AI 이동체 탐지·추적으로 이상 이벤트를 자동 감지·알림'],
                ['점유 데이터 부재', '시간대별 혼잡도·회전율이 기록되지 않아 요금·운영 정책 근거가 없음', '점유 이력을 수집해 pandas 통계와 AI 리포트로 제공'],
                ['내 차 위치 분실', '대형 주차장에서 주차 위치를 잊어버리는 민원 다발', '번호판 인식 결과와 주차면 좌표를 연결한 \'내 차 찾기\''],
                ['개인정보 노출 위험', 'CCTV 영상 속 번호판·얼굴이 관제 화면에 그대로 노출', '조회·체험 계정에 마스킹(12가 ****)·영상 블러 적용'],
            ], ['label', 'text', 'text']),
            ('h1', '3. 목표 및 핵심 기능'),
            ('h2', '3.1 프로젝트 목표'),
            ('bullet', '주차장 영상에서 이동체를 탐지·추적하고 ROI 기준으로 주차면 점유를 판별(프레임 디바운싱 포함)'),
            ('bullet', '일반 사용자(실시간 현황·유도·내 차 찾기), 운영 관리자(CRUD·모니터링·리포트), 테스트 관리자(읽기 전용) 3권한 분리'),
            ('bullet', 'WebSocket 실시간 푸시와 REST API 로 현황·유도·이벤트·리포트 제공'),
            ('bullet', 'Gemini 운영 리포트(키 미등록 시 템플릿 대체)와 pandas 기반 점유율·회전율·혼잡도 통계'),
            ('bullet', 'Netlify Mock 데모로 백엔드 없이 UI 시연 가능, Git 푸시 기반 자동 배포'),
            ('h2', '3.2 핵심 기능'),
            ('table', ['기능', '설명', '구현 위치'], [20, 52, 28], [
                ['인증·권한', '이메일·OAuth 3사·테스트 계정 로그인, JWT role 클레임, 테스트 관리자 쓰기 403', 'routers/auth.py · middleware.py'],
                ['실시간 관제', '층·구역·주차면 맵의 상태 색상 표시와 WebSocket 실시간 갱신', 'pages/Monitor.jsx · routers/ws.py'],
                ['주차 유도', '입구에서 가장 가까운 빈 주차면 추천과 경유 경로 안내', 'routers/parking.py · pages/Guide.jsx'],
                ['내 차 찾기', '차량 번호 입력 시 인식된 주차 위치·입차 시각 조회', 'pages/FindCar.jsx'],
                ['영상 분석', 'CCTV 프레임 위 탐지 박스·추적 ID 오버레이 뷰(샘플 시뮬레이션)', 'components/VideoAnalysisView.jsx'],
                ['AI 추론 파이프라인', '탐지→추적→ROI 점유 판별→번호판 OCR→마스킹 모듈', 'ai/occupancy.py · plate_ocr.py · masking.py'],
                ['통계·리포트', '점유율·회전율·혼잡도 집계, Gemini 운영 리포트 생성·열람', 'services/stats.py · routers/reports.py'],
                ['관리자', '회원·권한 관리, 이벤트 처리, 모델·카메라 설정, 감사 로그', 'pages/admin/* · routers/parking.py'],
            ], ['label', 'text', 'text']),
            ('h1', '4. 대상 사용자 및 사용자 요구사항'),
            ('table', ['사용자', '주요 업무', '요구사항', '반영 기능'], [18, 28, 28, 26], [
                ['운전자(일반 사용자)', '주차장 이용·출차', '빈 자리 위치를 바로 알고 싶다, 내 차 위치를 찾고 싶다', '주차 유도, 내 차 찾기, 실시간 현황'],
                ['주차장 운영 관리자', '관제·이벤트 대응·운영 보고', '이상 이벤트 알림, 점유·회전율 통계, 보고서 자동화', '이벤트 관제, 대시보드, AI 리포트'],
                ['시설 관리 주체(B2B)', '주차 운영 효율화', 'CCTV 기반 무인 관제, 권한별 화면 분리', '관리자/테스트 관리자 권한 모델'],
                ['체험 사용자(면접관)', '기능 확인', '가입·설정 없이 관리자 화면을 안전하게 열람', '테스트 관리자 로그인(읽기 전용)'],
            ], ['label', 'text', 'text', 'text']),
            ('h1', '5. 데이터·이벤트 정의'),
            ('h2', '5.1 주차면 상태 정의'),
            ('table', ['상태', '의미', '화면 표시'], [18, 52, 30], [
                ['free', '비어 있음(주차 가능)', '그린'],
                ['occupied', '점유 중', '레드'],
                ['disabled', '장애인 전용', '블루'],
                ['ev', '전기차 충전 구역', '시안'],
                ['reserved', '예약·임시 지정', '옐로'],
                ['alert', '이상 이벤트(장기·불법·역주행 등)', '오렌지 점멸'],
            ], ['center', 'text', 'center']),
            ('h2', '5.2 이벤트·데이터 소스'),
            ('table', ['구분', '정의', '비고'], [22, 48, 30], [
                ['이상 이벤트', '장기 주차, 불법 주차, 역주행, 보행자 위험 접근', '관제 알림·처리 상태 관리'],
                ['AI 입력 데이터', 'AI Hub \'주차 관련 이동체 인지 영상\'(차량·보행자·이륜차 라벨)', '학습은 향후 과제, 변환기는 구현'],
                ['외부 데이터', '공공데이터포털 공영주차장 정보(주변 주차장 비교 예정)', '키 발급 후 연동'],
                ['점유 이력', '주차면별 점유 시작·해제 시각 로그', '회전율·혼잡도 분석 원천'],
            ], ['label', 'text', 'text']),
            ('h1', '6. 기능 요구사항'),
            ('table', ['번호', '구분', '요구사항', '우선', '상태'], [10, 12, 54, 10, 14], [
                ['FR-01', '회원', '이메일 가입·로그인(JWT), 비밀번호 규칙(대·소문자+숫자+특수문자 8자 이상) 화면·서버 검증', '상', '완료'],
                ['FR-02', '회원', 'Google·Naver·Kakao OAuth 로그인 버튼·콜백 구조', '중', '완료'],
                ['FR-03', '회원', '일반 사용자·테스트 관리자 원클릭 테스트 로그인', '상', '완료'],
                ['FR-04', '권한', '운영 관리자(보안 키)·테스트 관리자(읽기 전용)·일반 사용자 권한 분리, 쓰기 403은 서버 강제', '상', '완료'],
                ['FR-05', '관제', '층·구역·주차면 맵 상태 표시, 상태별 색상·범례, WebSocket 실시간 갱신', '상', '완료'],
                ['FR-06', '유도', '가장 가까운 빈 주차면 추천·진입 경로 안내', '상', '완료'],
                ['FR-07', '영상', '이동체 탐지 박스·추적 ID 오버레이 분석 뷰(샘플 시뮬레이션)', '중', '완료'],
                ['FR-08', '내 차 찾기', '차량 번호로 주차 위치·입차 시각 조회, 테스트 관리자 마스킹', '상', '완료'],
                ['FR-09', 'AI', 'AI Hub 라벨→YOLO 변환, ROI 점유 판별(디바운싱), 번호판 OCR·마스킹 모듈', '상', '완료'],
                ['FR-10', '통계', '점유율·회전율·혼잡도·시간대 입출차 집계 API와 차트', '중', '완료'],
                ['FR-11', '리포트', 'Gemini 일·주간 운영 리포트 생성·열람(키 없으면 템플릿)', '중', '완료'],
                ['FR-12', '관리자', '회원 목록·권한 변경, 이벤트 처리, 카메라·모델 설정, 감사 로그', '상', '완료'],
                ['FR-13', '공통', '공통 레이아웃·모바일 드로어·Top 버튼·토스트, 반응형', '중', '완료'],
                ['FR-14', '데모', 'Netlify Mock 모드(백엔드 없이 전 화면 시연)', '중', '완료'],
            ], ['center', 'center', 'text', 'center', 'center']),
            ('caption', '※ 상태는 최종 점검(5단계) 기준이며, 근거는 산출물 05 의 \'요구사항 충족 여부\'에 정리하였다.'),
            ('h1', '7. 비기능 요구사항'),
            ('table', ['번호', '항목', '요구사항', '상태'], [10, 14, 62, 14], [
                ['NFR-01', '실시간성', '점유 변경→WebSocket 푸시→화면 반영이 수 초 이내', '완료'],
                ['NFR-02', '보안', 'JWT 인증, PBKDF2 해시, 비밀 값 .env 관리, 권한 서버 강제, 테스트 관리자 마스킹', '완료'],
                ['NFR-03', '가용성', 'AI·외부 키 미등록 시에도 템플릿 리포트·Mock 경로로 서비스 지속', '완료'],
                ['NFR-04', '정합성', '백엔드 API 와 프런트 Mock 응답 스키마 일치(layout 규칙 공유)', '완료'],
                ['NFR-05', '배포', '서비스별 변경 경로만 검증·배포, Deploy Hook 없는 Git 연동 자동 배포', '완료'],
                ['NFR-06', '문서화', '단계별 산출물·진행일지·작업 기록(docs/md) 누적 관리', '완료'],
                ['NFR-07', '투명성', '미검증 수치·가짜 데이터는 화면·문서에 \'샘플\'로 표기', '완료'],
            ], ['center', 'center', 'text', 'center']),
            ('h1', '8. 서비스 운영 및 활용 시나리오'),
            ('table', ['시나리오', '사용자', '처리 절차', '결과'], [16, 16, 44, 24], [
                ['S1. 주차 유도', '운전자', '입구 접근 → 빈 주차면 추천 → 경로 따라 이동 → 주차', '점유 갱신·탐색 시간 단축'],
                ['S2. 내 차 찾기', '운전자', '차량 번호 입력 → 인식된 주차면·입차 시각 확인 → 위치로 이동', '출차 지연·민원 감소'],
                ['S3. 이벤트 관제', '운영 관리자', '장기·불법·역주행 이벤트 알림 → 화면에서 확인 → 처리 상태 변경', '무인 관제·대응 이력'],
                ['S4. 운영 리포트', '운영 관리자', '일/주간 리포트 생성 → 점유율·혼잡도·AI 소견 열람', '운영 의사결정 근거'],
                ['S5. 기능 체험', '면접관', '테스트 관리자 버튼 로그인 → 관리자 화면 열람(쓰기는 403)', '안전한 데모 체험'],
            ], ['label', 'center', 'text', 'text']),
            ('h1', '9. 프로젝트 범위 및 제외 범위'),
            ('table', ['구분', '항목', '비고'], [12, 52, 36], [
                ['포함', '회원·OAuth·3권한·관제·유도·내차찾기·리포트·통계·관리자', '권한은 서버에서 강제'],
                ['포함', 'AI 파이프라인(라벨 변환·점유 판별·OCR·마스킹) 스캐폴딩·테스트', '실 학습은 데이터 확보 후'],
                ['포함', 'Render·Netlify·Pages 배포, CI/CD, Mock 데모, 발표 산출물', '변경 영역만 배포'],
                ['제외', '실 CCTV 스트림 연동·실차 번호판 인식 운영', '인터페이스·마스킹까지 구현'],
                ['제외', 'YOLO 실 학습·정량 mAP', '샘플 지표로 표기, 향후 과제'],
                ['제외', '요금 결제·다중 주차장(테넌트)·예약 정산', '범위 외'],
            ], ['center', 'text', 'text']),
            ('h1', '10. 기술 스택 선정'),
            ('table', ['구분', '선택', '근거'], [16, 42, 42], [
                ['Backend', 'Python 3.11 · FastAPI · SQLAlchemy 2.0 · Pydantic v2 · PyJWT', '비동기 API·WebSocket, /docs 자동 생성, 요청 검증'],
                ['Frontend', 'React 19 · Vite · Tailwind CSS v4 · React Router · Recharts · FontAwesome', '컴포넌트화·디자인 토큰·차트·반응형'],
                ['AI', 'OpenCV · NumPy · Ultralytics YOLO · ByteTrack 계열 추적 · OCR 추상화', '이동체 탐지·추적·점유 판별 파이프라인'],
                ['데이터', 'pandas · NumPy, TiDB(MySQL 호환) / SQLite', '점유율·회전율 분석, URL 만 바꿔 같은 코드'],
                ['AI 연동', 'Google Gemini(리포트), 공공데이터포털 주차장 API', '운영 리포트 자동화·주변 주차장 비교'],
                ['Infra', 'Docker · Render · Netlify · GitHub Actions · GitHub Pages', 'Blueprint 자동 배포·CI·정적 안내 페이지'],
            ], ['label', 'text', 'text']),
            ('h1', '11. 개발 일정 및 단계별 계획'),
            ('table', ['단계', '기간', '주요 산출물', '상태'], [20, 22, 44, 14], [
                ['1단계 기획·분석', '11/23 ~ 11/24', '요구사항 정의·명세, 기술 스택·일정 확정', '완료'],
                ['2단계 설계', '11/25 ~ 11/27', '아키텍처·DB·API·화면·권한 설계', '완료'],
                ['3단계 구현', '11/30 ~ 12/09', '백엔드·프런트·AI 구현, 단위 테스트', '완료'],
                ['4단계 배포', '12/10 ~ 12/17', 'Render·Netlify·Pages 배포, CI/CD, 운영 점검', '완료'],
                ['5단계 피드백', '12/18 ~ 12/21', 'UI 개편·발표자료·영상·회고·향후 계획', '완료'],
            ], ['label', 'center', 'text', 'center']),
            ('h1', '12. 위험 요소 및 대응'),
            ('table', ['위험', '영향', '대응'], [24, 30, 46], [
                ['AI 모델 미학습', '점유 판별 정확도 미검증', 'ROI 규칙 기반 판별 + 모듈 테스트, 지표는 \'샘플\' 표기'],
                ['번호판 개인정보', '민감 정보 노출', '테스트 관리자·조회 응답 마스킹, 영상 블러 모듈'],
                ['LLM 키 미등록·장애', '리포트 생성 실패', '템플릿 리포트 대체 경로로 서비스 지속'],
                ['공개 테스트 계정 악용', '데이터·권한 변조', '서버 측 쓰기 403 강제 + 감사 로그'],
                ['Render 무료 티어 슬립', '첫 요청 지연', '헬스체크 별칭·외부 감시, 유료 플랜 검토'],
            ], ['label', 'text', 'text']),
        ],
    },
    # ============================ 02 설계 ============================
    {
        'out': 'docs/산출물/02_설계_산출물.hwpx',
        'doc_title': 'ParkPick  ·  02. 설계 산출물',
        'stage': 2,
        'blocks': [
            ('h1', '1. 설계 개요'),
            ('p', 'ParkPick 은 React 프런트엔드, FastAPI 백엔드, AI 추론 모듈의 3계층으로 설계했다. 프런트엔드는 REST·WebSocket 으로 백엔드와 통신하고, 백엔드는 SQLAlchemy 로 DB(SQLite 로컬·TiDB/MySQL 운영)를 사용하며, AI 추론 결과는 수집 API 로 유입돼 주차면 상태를 갱신한다. 권한 검증은 백엔드 미들웨어가 최종 수행하고, 프런트엔드는 표시 목적의 분기만 담당한다.'),
            ('h1', '2. 시스템 아키텍처'),
            ('table', ['계층', '구성 요소', '기술·역할'], [16, 40, 44], [
                ['Presentation', 'React SPA — 홈·로그인·관제·유도·내차찾기·리포트·마이페이지·관리자', 'React 19·Vite·Tailwind v4, Mock 모드 내장'],
                ['API', 'FastAPI 라우터 — auth·parking·ingest·reports·ws', 'Pydantic 검증, JWT 인증, /docs 자동 문서'],
                ['Service', '감사 로그·통계·마스킹·OAuth·레이아웃 좌표 서비스', 'services/audit·stats·masking·layout.py'],
                ['Persistence', 'User·ParkingLot·Floor·Zone·Space·OccupancyLog·Event·Report·AuditLog', 'SQLAlchemy 2.0, SQLite↔TiDB 전환'],
                ['AI', '탐지·추적·ROI 점유·OCR·마스킹·라벨 변환', 'ai/ 패키지, 수집 API 로 결과 유입'],
                ['Infra', 'Render(API·Static)·Netlify(데모)·GitHub Actions·Pages', 'render.yaml·netlify.toml·deploy.yml'],
            ], ['label', 'text', 'text']),
            ('h1', '3. 데이터베이스 설계'),
            ('table', ['테이블', '용도', '주요 컬럼'], [22, 34, 44], [
                ['users', '회원·권한', 'email·password_hash·role(user/admin/test_admin)·provider'],
                ['parking_lots', '주차장', 'name·code·address·total_spaces'],
                ['floors / zones', '층·구역', 'lot_id·name·sort_order'],
                ['spaces', '주차면', 'zone_id·code·type·status·좌표(x1,y1,x2,y2)·lane'],
                ['occupancy_logs', '점유 이력', 'space_id·plate(masked)·occupied_at·released_at·source'],
                ['events', '이상 이벤트', 'space_id·type·severity·status·detected_at'],
                ['reports', 'AI 운영 리포트', 'period·title·summary·content·generated_by'],
                ['audit_logs', '관리자 감사 로그', 'actor·action·target·detail·created_at'],
            ], ['label', 'text', 'text']),
            ('h1', '4. API 설계'),
            ('table', ['구분', 'Method · 경로', '설명', '권한'], [12, 34, 38, 16], [
                ['헬스', 'GET /api/health (별칭 /health·/healthz)', '서비스 상태 확인', '공개'],
                ['인증', 'POST /api/auth/signup · /login · /login/test · /login/test-admin', '가입·로그인·테스트 계정', '공개'],
                ['인증', 'GET /api/auth/oauth/{provider} · callback', 'Google·Naver·Kakao OAuth', '공개'],
                ['주차', 'GET /api/parking/summary · /spaces · /spaces/{id}', '요약·주차면 현황', '로그인'],
                ['주차', 'GET /api/parking/guide · /find-car?plate=', '유도 추천·내 차 위치', '로그인'],
                ['이벤트', 'GET /api/parking/events', '최근 이상 이벤트', '로그인'],
                ['통계', 'GET /api/stats/dashboard', '점유율·회전율·혼잡도 집계', '로그인'],
                ['수집', 'POST /api/ingest/occupancy · /events', 'AI 추론 점유·이벤트 유입', '시스템 키'],
                ['리포트', 'POST /api/reports/generate · GET /api/reports', 'Gemini/템플릿 리포트', '로그인·관리자'],
                ['관리자', 'GET/PATCH /api/admin/users · /spaces · /events · /settings', '회원·주차면·이벤트·설정 CRUD', 'admin'],
                ['실시간', 'WS /ws/live', '점유·이벤트 푸시 채널', '로그인'],
            ], ['label', 'text', 'text', 'center']),
            ('caption', '※ POST·PUT·PATCH·DELETE 요청에서 role=test_admin 이면 미들웨어가 403으로 차단한다.'),
            ('h1', '5. 인증·권한 설계'),
            ('h2', '5.1 권한 모델'),
            ('table', ['권한', '진입 방식', '가능 범위'], [18, 34, 48], [
                ['user', '이메일 가입·OAuth·테스트 계정', '현황·유도·내차찾기·리포트·마이페이지'],
                ['admin', 'ADMIN_SECRET_KEY·ADMIN_TOKEN 검증', '모든 데이터 CRUD·회원 권한 변경·설정·감사 로그'],
                ['test_admin', '로그인 화면 테스트 관리자 버튼', '관리자 화면 열람 전용, 쓰기 시 403·마스킹 표시'],
            ], ['label', 'text', 'text']),
            ('h2', '5.2 차단 흐름'),
            ('bullet', 'JWT 발급 시 role 클레임 포함, deps.py 의 get_current_user/require_admin 으로 인증·권한 해석'),
            ('bullet', 'middleware.py 가 test_admin 의 쓰기 메서드를 403으로 일괄 차단(최종 방어선)'),
            ('bullet', '프런트엔드는 TEST ADMIN 배지·버튼 비활성·토스트로 안내(UX 보조 수단)'),
            ('bullet', '관리자 주요 작업은 audit_logs 에 기록, 테스트 관리자 응답은 번호판·이메일 마스킹'),
            ('h1', '6. 실시간·수집 설계'),
            ('table', ['흐름', '설계'], [24, 76], [
                ['추론 → 상태', 'AI 워커가 프레임 탐지→추적→ROI 점유 판별 후 /api/ingest/occupancy 로 유입, 백엔드가 Space 상태·OccupancyLog 갱신'],
                ['상태 → 화면', '상태 변경 시 realtime 모듈이 /ws/live 구독자에게 {type, space, event} 브로드캐스트'],
                ['프런트 재연결', 'realtime.js 가 지수 백오프로 재연결, Mock 모드는 타이머 기반 시뮬레이션'],
                ['이벤트', '장기·불법·역주행 규칙 위반 시 events 적재 → 관제 알림 → 관리자 처리 상태 관리'],
            ], ['label', 'text']),
            ('h1', '7. AI 추론 파이프라인 설계'),
            ('table', ['단계', '모듈', '설명'], [14, 30, 56], [
                ['1', 'convert_aihub_labels.py', 'AI Hub JSON 라벨 → YOLO txt 변환·dataset.yaml 생성'],
                ['2', 'detect/track (train.py)', 'YOLO 탐지·ByteTrack 추적 스캐폴딩, mAP 평가 진입점'],
                ['3', 'occupancy.py', '탐지 박스↔주차면 ROI IoU 판정 + N프레임 디바운싱으로 점유 확정'],
                ['4', 'plate_ocr.py', '번호판 영역 OCR 추상화(EasyOCR/PaddleOCR 교체형)'],
                ['5', 'masking.py', '번호판·얼굴 영역 블러, 열람 응답 문자열 마스킹(12가 ****)'],
            ], ['center', 'label', 'text']),
            ('h1', '8. 화면 설계'),
            ('table', ['경로', '화면', '권한', '설명'], [18, 18, 14, 50], [
                ['/', '홈', '공개', '서비스 소개·실시간 현황 요약·기능 진입'],
                ['/login', '로그인', '공개', 'Split 화면·테스트 계정·OAuth 3사·비밀번호 규칙'],
                ['/monitor', '실시간 관제', '로그인', '주차면 맵·이벤트·영상 분석 뷰(다크 테마)'],
                ['/guide', '주차 유도', '로그인', '빈 자리 추천·경로 안내'],
                ['/find-car', '내 차 찾기', '로그인', '번호 조회→주차 위치·입차 시각'],
                ['/reports', '운영 리포트', '로그인', 'AI 리포트 목록·상세'],
                ['/mypage', '마이페이지', '로그인', '내 정보·차량·이용 이력'],
                ['/admin', '관리자', 'admin·test_admin', '대시보드·회원·이벤트·설정(읽기 전용 분기)'],
                ['/policy', '정책', '공개', '이용약관·개인정보·영상정보처리 방침'],
            ], ['center', 'label', 'center', 'text']),
            ('h1', '9. UI 표준'),
            ('table', ['항목', '표준'], [20, 80], [
                ['그리드·여백', '12컬럼 반응형(Desktop ≥1280 / Tablet ≥768 / Mobile), 8px 스페이싱 스케일'],
                ['타이포', '제목·본문 웹 폰트 이원화, H1 32 / H2 24 / H3 20 / Body 16 / Caption 13'],
                ['컬러', '주차 상태 6색(그린·레드·블루·시안·옐로·오렌지) + 관제 다크 테마'],
                ['공통', 'Layout(헤더·푸터) 고정, 모바일 햄버거↔X·우→좌 드로어, 원형 Top 버튼'],
                ['권한 표시', 'TEST ADMIN 배지·읽기 전용 버튼 비활성·토스트 안내'],
            ], ['label', 'text']),
            ('h1', '10. 배포 설계'),
            ('table', ['대상', '방식', '트리거'], [24, 46, 30], [
                ['Backend API', 'Render Web Service(uvicorn, rootDir backend)', 'main 푸시 + checksPass'],
                ['Frontend', 'Render Static Site(frontend 빌드) + Netlify 데모(Mock)', 'frontend/ 변경 시'],
                ['문서 안내', 'GitHub Pages(docs/site)', 'Actions 배포 잡'],
                ['CI', 'GitHub Actions — pytest·npm 빌드', 'push·PR'],
            ], ['label', 'text', 'text']),
        ],
    },
    # ============================ 03 구현 ============================
    {
        'out': 'docs/산출물/03_구현_산출물.hwpx',
        'doc_title': 'ParkPick  ·  03. 구현 산출물',
        'stage': 3,
        'blocks': [
            ('h1', '1. 구현 범위'),
            ('p', '설계 산출물을 바탕으로 백엔드(FastAPI)·프런트엔드(React)·AI 모듈(ai/)을 구현하고 단위 테스트로 검증했다. 인증·3권한·관제·유도·내 차 찾기·리포트·관리자 기능이 로컬에서 end-to-end 로 동작하며, Netlify 데모용 Mock 서버도 포함한다.'),
            ('h1', '2. 백엔드 구현'),
            ('table', ['모듈', '구현 내용', '위치'], [20, 52, 28], [
                ['인증', '가입·로그인·JWT 발급, 비밀번호 규칙 검증, OAuth 콜백·테스트 계정', 'routers/auth.py · security.py'],
                ['권한', 'role 클레임 해석 deps, test_admin 쓰기 403 미들웨어', 'deps.py · middleware.py'],
                ['주차', '요약·주차면 목록/상태·유도 추천(입구 거리순)·내 차 찾기·이벤트', 'routers/parking.py'],
                ['수집', 'AI 점유·이벤트 수집 → Space·OccupancyLog 갱신 → WS 브로드캐스트', 'routers/ingest.py · realtime.py'],
                ['통계', '점유율·회전율·시간대 혼잡도 집계(pandas)', 'services/stats.py'],
                ['리포트', 'Gemini 리포트 생성·목록, 키 없으면 템플릿 대체', 'routers/reports.py'],
                ['관리자', '회원 목록·권한 변경·주차면·이벤트·설정 CRUD·감사 로그', 'routers/parking.py · services/audit.py'],
                ['실시간', '/ws/live 점유·이벤트 푸시', 'routers/ws.py'],
                ['마스킹', '테스트 관리자 응답 번호판·이메일 마스킹', 'services/masking.py'],
                ['시드', '층·구역·주차면·이벤트·리포트 데모 데이터', 'app/seed.py'],
            ], ['label', 'text', 'text']),
            ('h1', '3. 프런트엔드 구현'),
            ('table', ['화면', '구현 내용', '위치'], [20, 52, 28], [
                ['공통 레이아웃', '헤더(GNB·알림·프로필)·푸터·Top 버튼·모바일 드로어, 권한별 메뉴·TEST ADMIN 배지', 'components/Layout·Header·TopButton'],
                ['로그인', 'Split 화면·테스트 계정 버튼·OAuth 3사 버튼·비밀번호 규칙 UI', 'pages/Login.jsx'],
                ['관제', '주차면 맵 상태 색상·이벤트 패널·영상 분석 뷰·WebSocket 갱신·다크 테마', 'pages/Monitor.jsx · ParkingMap·VideoAnalysisView'],
                ['유도·내 차 찾기', '빈 자리 추천·경로 표시 / 번호 조회·위치 결과 카드', 'pages/Guide.jsx · FindCar.jsx'],
                ['리포트·마이페이지', '리포트 목록·본문 패널 / 내 정보·차량·이용 이력', 'pages/Reports·MyPage·ReportPanel'],
                ['관리자', '대시보드·회원·이벤트·설정 화면, 읽기 전용 버튼 비활성·토스트', 'pages/admin/*'],
                ['Mock 모드', 'VITE_USE_MOCK 로 API·WS·권한 시뮬레이션, layout.js 좌표 동기화', 'mock/server.js · mock/layout.js'],
                ['성능', '관제·리포트·관리자 라우트 lazy 로딩으로 초기 번들 분할', 'src/App.jsx'],
            ], ['label', 'text', 'text']),
            ('h1', '4. AI·분석 구현'),
            ('table', ['모듈', '구현 내용', '검증'], [26, 48, 26], [
                ['라벨 변환', 'AI Hub JSON → YOLO 형식 변환·dataset.yaml', 'ai/tests 변환 케이스'],
                ['점유 판별', '탐지 박스×ROI IoU + N프레임 디바운싱으로 점유 확정', 'occupancy 테스트 5건'],
                ['번호판 OCR', '엔진 추상화 + 후처리(정규식 정제·신뢰도)', '단위 테스트'],
                ['마스킹', '번호판·얼굴 블러, 문자열 마스킹 규칙', '단위 테스트'],
                ['추론 파이프라인', '프레임→탐지→추적→점유→수집 전송 스캐폴딩', '구조 검증'],
            ], ['label', 'text', 'text']),
            ('h1', '5. Mock 데모 모드'),
            ('p', '백엔드 없이도 전 화면을 시연할 수 있도록 mock/server.js 가 API 응답·테스트 계정·권한(읽기 전용 토스트)·WebSocket 시뮬레이션을 흉내 낸다. 주차장 도면 좌표는 backend/app/services/layout.py 와 mock/layout.js 가 같은 규칙을 공유한다.'),
            ('h1', '6. 테스트 및 품질'),
            ('table', ['영역', '도구', '케이스', '결과'], [22, 18, 44, 16], [
                ['백엔드', 'pytest + TestClient', '헬스·인증·권한(403)·주차·유도·리포트·관리자 등 13건', '13/13 통과'],
                ['AI', 'pytest', '점유 판별(디바운싱)·마스킹·라벨 변환 등 5건', '5/5 통과'],
                ['프런트', 'vite build', '프로덕션 빌드·라우트 청크 분할', '성공'],
                ['브라우저', '수동·스모크', '주요 화면 렌더·콘솔 오류 0건·읽기 전용 토스트', '확인'],
            ], ['label', 'center', 'text', 'center']),
            ('h1', '7. 트러블슈팅'),
            ('table', ['문제', '원인', '해결'], [26, 32, 42], [
                ['화면 이동 시 백화 현상', 'useEffect 콜백이 값(Promise) 반환 — 최신 Chromium scrollTo', '콜백을 블록{}으로 작성 규칙화(AGENTS.md)'],
                ['모바일 메뉴 잘림', '드로어가 헤더 높이로 제한', '높이·오버레이 구조 수정'],
                ['TestClient.delete(json=) 오류', 'Starlette 버전이 json 인자 미지원', '호환 호출 방식으로 테스트 수정'],
                ['시드 오류(B1-C05)', '주차면 생성 순서·코드 불일치', '시드 데이터·로직 보정'],
                ['pip 인코딩 오류', 'Windows pip 24 의 cp949 파일 읽기', 'requirements 첫 줄 utf-8 헤더 주석 유지'],
            ], ['label', 'text', 'text']),
            ('h1', '8. 구현 산출물'),
            ('table', ['구분', '산출물'], [20, 80], [
                ['백엔드', 'backend/app(routers·services·models·security·middleware·realtime·seed) + backend/tests'],
                ['프런트엔드', 'frontend/src(pages·components·context·lib·mock) + 설정(vite·tailwind·nginx)'],
                ['AI', 'ai/(convert_aihub_labels·train·occupancy·plate_ocr·masking·dataset.yaml) + ai/tests'],
                ['기타', 'docker-compose·Dockerfile×2·.env.example·AGENTS.md·README.md'],
            ], ['label', 'text']),
        ],
    },
    # ============================ 04 배포 ============================
    {
        'out': 'docs/산출물/04_배포_산출물.hwpx',
        'doc_title': 'ParkPick  ·  04. 배포 산출물',
        'stage': 4,
        'blocks': [
            ('h1', '1. 배포 개요'),
            ('p', 'main 브랜치 푸시를 기준으로 CI 테스트가 통과하면 각 배포 대상이 변경 영역만 자동 배포되도록 구성했다. Deploy Hook(URL 호출) 방식은 사용하지 않고, 각 플랫폼의 Git 연동과 Render 의 autoDeployTrigger: checksPass 로 자동화한다.'),
            ('table', ['서비스', '플랫폼', 'URL', '트리거'], [20, 18, 42, 20], [
                ['Backend API', 'Render (Web)', 'https://parkpick-api.onrender.com', 'backend·requirements 변경 + CI 통과'],
                ['Frontend', 'Render (Static)', 'https://parkpick.onrender.com', 'frontend/ 변경 + CI 통과'],
                ['Demo (Mock)', 'Netlify', 'https://parkpick.netlify.app', 'frontend/ 변경 시'],
                ['프로젝트 안내', 'GitHub Pages', 'https://fsclass-n.github.io/parkpick/', 'docs/site 배포 잡'],
            ], ['label', 'center', 'text', 'text']),
            ('h1', '2. Render 배포 설정'),
            ('table', ['항목', 'parkpick-api', 'parkpick (Static)'], [22, 39, 39], [
                ['타입', 'web (uvicorn)', 'static site'],
                ['루트 디렉터리', 'backend/', 'frontend/'],
                ['빌드', 'pip install -r requirements.txt', 'npm ci && npm run build → dist'],
                ['시작·발행', 'uvicorn app.main:app --host 0.0.0.0 --port $PORT', 'publishPath dist'],
                ['헬스체크', '/api/health (별칭 /health·/healthz)', '-'],
                ['자동 배포', 'autoDeployTrigger: checksPass', 'autoDeployTrigger: checksPass'],
            ], ['label', 'text', 'text']),
            ('bullet', 'Deploy Hook 미사용: 저장소 연동 + CI 체크 통과 시점 배포'),
            ('bullet', '빌드 필터로 backend·requirements / frontend 변경 시에만 각 서비스 배포'),
            ('h1', '3. Netlify·GitHub Pages·CI'),
            ('table', ['구분', '설정'], [22, 78], [
                ['Netlify', 'netlify.toml — base frontend, VITE_USE_MOCK 데모, SPA 리라이트, frontend 변경 시 빌드'],
                ['GitHub Pages', '.github/workflows/deploy.yml — docs/site 를 Pages 로 배포'],
                ['CI', 'Actions — 백엔드·AI pytest → 프런트 npm build, push·PR 트리거'],
            ], ['label', 'text']),
            ('h1', '4. 환경 변수 관리'),
            ('table', ['변수', '용도', '등록 위치'], [30, 42, 28], [
                ['JWT_SECRET_KEY', 'JWT 서명', 'Render 대시보드 / .env'],
                ['ADMIN_SECRET_KEY · ADMIN_TOKEN', '운영 관리자 인증', 'Render 대시보드 / .env'],
                ['DATABASE_URL', 'TiDB/MySQL (기본 SQLite)', 'Render 대시보드 / .env'],
                ['GEMINI_API_KEY', 'AI 리포트 생성', 'Render 대시보드 / .env'],
                ['PUBLIC_DATA_API_KEY', '공공데이터 주차장 API', 'Render 대시보드 / .env'],
                ['GOOGLE/NAVER/KAKAO_*', 'OAuth 클라이언트', 'Render 대시보드 / .env'],
                ['VITE_API_URL · VITE_USE_MOCK', '프런트 API·데모 스위치', '빌드 환경 / .env'],
            ], ['label', 'text', 'center']),
            ('caption', '※ 비밀 값은 소스·번들에 넣지 않고 .env.example 에 이름·설명만 기재한다.'),
            ('h1', '5. 컨테이너 배포'),
            ('table', ['항목', '내용'], [22, 78], [
                ['backend/Dockerfile', 'python:3.11 기반 uvicorn 이미지, .dockerignore 로 캐시·시크릿 제외'],
                ['frontend/Dockerfile + nginx.conf', '빌드 → nginx 정적 서빙, SPA fallback·/api 프록시'],
                ['docker-compose.yml', 'api·web 로컬 통합 기동'],
            ], ['label', 'text']),
            ('h1', '6. 배포 검증 결과'),
            ('table', ['대상', '방법', '결과'], [30, 34, 36], [
                ['GitHub Pages', 'GET / HTTP 상태', '200 정상'],
                ['Netlify 데모', 'GET / HTTP 상태·Mock 화면', '200 정상'],
                ['Render 프런트', 'GET / HTTP 상태', '200 정상'],
                ['Render API', 'GET /api/health', '콜드 스타트로 지연 → 별칭·감시 보강'],
                ['CI', 'Actions 워크플로', 'pytest·빌드 통과'],
            ], ['label', 'text', 'text']),
            ('h1', '7. 운영 점검·트러블슈팅'),
            ('table', ['이슈', '내용', '조치'], [24, 40, 36], [
                ['API 응답 지연', '무료 티어 슬립·콜드 스타트로 /api/health 응답 100초 초과 관측', '헬스체크 별칭(/health·/healthz·HEAD) 추가, 외부 감시(UptimeRobot) 방식 안내'],
                ['배포 단위 충돌', '한 커밋이 여러 서비스를 동시에 바꿀 수 있음', '서비스별 빌드 필터·rootDir 분리'],
                ['프런트 번들 경고', '초기 번들 500kB 초과', 'lazy 로딩으로 라우트 청크 분할'],
            ], ['label', 'text', 'text']),
            ('h1', '8. 향후 운영 과제'),
            ('bullet', 'TiDB Cloud 전환(DATABASE_URL) 및 시드·마이그레이션 정비'),
            ('bullet', '백엔드 슬립 방지(유료 플랜 또는 감시 ping)·로그·알림 채널'),
            ('bullet', '커스텀 도메인·HTTPS, 프리뷰 환경 구성'),
        ],
    },
    # ============================ 05 피드백 ============================
    {
        'out': 'docs/산출물/05_피드백_산출물.hwpx',
        'doc_title': 'ParkPick  ·  05. 피드백 산출물',
        'stage': 5,
        'blocks': [
            ('h1', '1. 피드백 단계 개요'),
            ('p', '배포된 서비스를 실사용 관점으로 점검하고, 요구사항 충족 여부를 확인한 뒤 UI·권한·문서를 보강했다. 발표에 필요한 자료(pptx)·시연 영상·자막을 제작하고 프로젝트 회고와 향후 계획을 정리했다.'),
            ('h1', '2. 요구사항 충족 여부'),
            ('table', ['구분', '충족', '비고'], [16, 12, 72], [
                ['기능(FR-01~14)', '14/14', '인증·3권한·관제·유도·내차찾기·영상·통계·리포트·관리자·데모 모두 구현'],
                ['비기능(NFR-01~07)', '7/7', '실시간·보안·가용성·정합성·배포·문서화·투명성'],
                ['배포', '3/4', 'Pages·Netlify·Render 프런트 200, API 는 콜드 스타트 지연 보강'],
                ['AI 실학습', '부분', '파이프라인·테스트 완료, 실 데이터 학습·정량 mAP 는 향후 과제'],
            ], ['label', 'center', 'text']),
            ('h1', '3. UI·UX 개선'),
            ('table', ['개선', '내용'], [26, 74], [
                ['콘셉트', '\'관제실 × 노면 표시\' — 히어로·LED 전광판(LedSign)·실시간 티커(LiveTicker)로 현장감 강화'],
                ['레이아웃', '헤더·푸터 정비, 관리자 레이아웃 개선, favicon 추가'],
                ['모바일', '드로어 높이·오버레이 수정, 햄버거↔X 전환 유지'],
                ['안정성', 'useEffect 클린업 규칙 정착(콜백 블록{}), 주요 화면 콘솔 오류 0건'],
            ], ['label', 'text']),
            ('h1', '4. 권한·보안 보강'),
            ('table', ['항목', '조치'], [26, 74], [
                ['읽기 전용 강제', 'test_admin 쓰기 요청을 미들웨어에서 403 차단(프런트 우회 불가)'],
                ['마스킹', '테스트 관리자 응답 번호판(12가 ****)·이메일 마스킹, 영상 블러 모듈'],
                ['감사 로그', '권한 변경·설정 변경·삭제 등 관리자 작업을 audit_logs 에 기록'],
                ['비밀 관리', '키는 .env·플랫폼 대시보드에만, 예시는 .env.example'],
            ], ['label', 'text']),
            ('h1', '5. 발표 산출물 제작'),
            ('table', ['산출물', '내용', '위치'], [24, 46, 30], [
                ['발표자료 pptx', '캡처→슬라이드 자동 렌더 파이프라인, 팀 구성(박미금 조장·홍기흥 발표) 반영', 'docs/프로젝트_발표자료.pptx · docs/pptx_build'],
                ['발표 영상', '10분 본편(내레이션 홍기흥)·60초 하이라이트·SRT 자막·제작 도구', 'docs/video/'],
                ['문서', '진행일지 5단계·산출물 5종(hwpx)·요구사항 명세서·진행일지 md', 'docs/'],
                ['안내 페이지', '프로젝트 소개 GitHub Pages', 'docs/site/index.html'],
            ], ['label', 'text', 'text']),
            ('h1', '6. 점검·테스트 결과'),
            ('table', ['영역', '결과'], [24, 76], [
                ['백엔드·AI 테스트', 'pytest 13 + 5 전부 통과'],
                ['프런트 빌드·화면', '빌드 성공, 주요 화면 스크린샷·콘솔 오류 0건'],
                ['권한 동작', '테스트 관리자 쓰기 시도 시 403·읽기 전용 토스트 확인'],
                ['배포 엔드포인트', 'Pages·Netlify·Render 프런트 200, API 헬스 별칭 보강'],
            ], ['label', 'text']),
            ('h1', '7. 프로젝트 회고'),
            ('table', ['구분', '내용'], [18, 82], [
                ['잘된 점', 'Mock 모드로 백엔드 없이 전 화면 시연 가능 · 권한 모델(3종)과 서버 강제 차단 · 문서·코드 동시 관리(AGENTS.md 규칙) · 자동 배포 파이프라인'],
                ['아쉬운 점', '실 AI Hub 학습·정량 지표 부재 · 무료 티어 콜드 스타트 · 실 CCTV ROI 캘리브레이션 미수행'],
                ['배운 점', 'API 계약을 Mock 과 백엔드가 공유하는 설계의 효과 · useEffect 반환값·테스트 클라이언트 버전 호환 등 환경 이슈 대응'],
            ], ['label', 'text']),
            ('h1', '8. 향후 계획'),
            ('bullet', 'AI Hub 데이터 승인 후 YOLO 학습·mAP 평가, 실 CCTV ROI 캘리브레이션·스트림 연동'),
            ('bullet', 'TiDB 전환, OAuth·공공데이터·Gemini 실키 연동 검증'),
            ('bullet', '다중 주차장(테넌트)·요금제·알림 채널 고도화'),
            ('bullet', 'docs/pdf 에 산출물 PDF 게시, 발표 피드백 반영'),
        ],
    },
]
