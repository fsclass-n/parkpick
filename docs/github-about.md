# GitHub Repository 설정 (About · Topics)

**적용 완료** — 아래 값이 git credential 토큰으로 REST API(`PATCH /repos`, `PUT /repos/{}/topics`)를 통해 실제 반영됐습니다.
수정이 필요하면 저장소 우측 **About → ⚙️(Settings)** 에서 직접 편집하거나 아래 gh 명령을 사용합니다.

## Description

```text
주차 이동체 인지 영상 데이터 기반 AI 주차관제·유도 플랫폼 — CCTV 영상 AI로 주차면 점유를 실시간 판별하고 빈 자리 유도·내 차 찾기·AI 운영 리포트를 제공하는 B2B SaaS (FastAPI + React + YOLO)
```

한 문장 버전(짧게 쓸 때):

```text
주차 이동체 인지 영상 기반 AI 주차관제·유도 B2B 플랫폼 (FastAPI + React + YOLO)
```

## Website

```text
https://fsclass-n.github.io/parkpick/
```

보조 링크(README·Pages 본문에 기재): 실제 서비스 https://parkpick.onrender.com , Mock 데모 https://parkpick.netlify.app

## Topics (8개)

```text
fastapi
react
python
computer-vision
yolo
parking
ai
websocket
```

후보(교체용): `tailwindcss`, `opencv`, `b2b-saas`, `tidb`

## gh CLI로 반영하는 경우 (선택)

```bash
gh repo edit fsclass-n/parkpick \
  --description "주차 이동체 인지 영상 데이터 기반 AI 주차관제·유도 플랫폼 — CCTV 영상 AI로 주차면 점유를 실시간 판별하고 빈 자리 유도·내 차 찾기·AI 운영 리포트를 제공하는 B2B SaaS (FastAPI + React + YOLO)" \
  --homepage "https://parkpick.onrender.com" \
  --add-topic fastapi --add-topic react --add-topic python \
  --add-topic computer-vision --add-topic yolo --add-topic parking \
  --add-topic ai --add-topic websocket
```

## 참고: 배지 근거

| 배지 | 근거 |
|---|---|
| CI & Deploy | `.github/workflows/deploy.yml` — 실제 워크플로 배지 |
| Render / Netlify / Pages | 실 서비스·데모·Pages 배포 확인됨 |
| 라이선스 배지 없음 | LICENSE 파일 미포함 — 추가 시 배지 삽입 가능 |
