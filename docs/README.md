# docs/ — 프로젝트 문서 및 산출물 (총괄: 이오리)

| 폴더/파일 | 내용 |
|---|---|
| `md/` | 진행된 작업 내용 누적 기록 |
| `프로젝트_진행일지/` | 일정 및 단계별 진행 내역 (`진행일지.md`) |
| `프로젝트_진행일지_N단계_*.hwpx` | K-Digital 진행일지 양식(표 유지) 1~5단계 |
| `산출물/` | 산출물 hwpx 5종(01 기획분석·02 설계·03 구현·04 배포·05 피드백) + 요구사항 정의서·명세서, 화면·시스템 설계서, AI 모델 성능 평가서, 데이터 분석 보고서, 플랫폼 표준 가이드(md) |
| `pdf/` | 진행일지·산출물의 동일 내용 PDF (진행일지 5종 + 산출물 hwpx 5종 + 산출물 md 전체) |
| `site/` | GitHub Pages 프로젝트 안내 페이지 |
| `pptx_build/` | 발표자료 pptx 자동 제작 도구(캡처·렌더) |
| `video/` | 발표 영상(본편·하이라이트·자막) 및 제작 도구 |
| `tools/` | HWPX/PDF 문서 생성 도구 (`build_docs.py` — 진행일지 채우기·산출물 생성·PDF 변환) |
| `프로젝트_발표자료.pptx` | 최종 발표 자료 |

## 문서 재생성

```bash
.venv/Scripts/python -m pip install reportlab
.venv/Scripts/python docs/tools/build_docs.py
```

- 진행일지 hwpx: 템플릿 표·기간·보고자 메타데이터를 유지한 채 라벨 셀만 채운다.
- 산출물 hwpx: `_ref_sec0.xml`·`_ref_header.xml`(맑은 고딕·녹색 표 스타일)로 본문 생성.
- PDF: reportlab + 맑은 고딕으로 동일 내용 변환. 내용 수정은 `tools/content_parkpick.py`.
