# -*- coding: utf-8 -*-
"""parkpick 산출물·진행일지 문서 빌드.

실행: .venv/Scripts/python docs/tools/build_docs.py

1) 진행일지 5종 hwpx — 템플릿의 빈 셀 채우기(표 양식·메타데이터 유지)
2) 산출물 5종 hwpx — datapick 스타일 도너로 본문 생성
3) docs/pdf/ — 진행일지·산출물(hwpx+md) 동일 내용 PDF 변환
"""
import glob
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
os.chdir(ROOT)
sys.path.insert(0, HERE)

import content_parkpick as C  # noqa: E402
import hwpx_kit as K          # noqa: E402
import pdf_kit as P           # noqa: E402

K._REF_SEC = os.path.join(HERE, '_ref_sec0.xml')
_REF_HEADER = os.path.join(HERE, '_ref_header.xml')

PDF_DIR = os.path.join('docs', 'pdf')
os.makedirs(PDF_DIR, exist_ok=True)

STAGE_LABEL = {1: '수행과제', 2: '수행과제'}


def build_journals():
    print('== 진행일지 hwpx 채우기 ==')
    for j in C.JOURNALS:
        src = j['src']
        K.fill_journal_hwpx(src, src, j['fills'])
        print('  filled', src)


def build_deliverables():
    print('== 산출물 hwpx 생성 ==')
    header_xml = open(_REF_HEADER, encoding='utf-8').read()
    for d in C.DELIVERABLES:
        sec = K.build_section(d['doc_title'], C.SUBTITLE, C.meta(d['stage']),
                              d['blocks'])
        K.repack_hwpx(d['out'], d['out'], sec,
                      C.SUBTITLE[:60],
                      head_renames={'DataPick': 'ParkPick'},
                      header_xml=header_xml)
        print('  built', d['out'])


# ---------- PDF ----------

JOURNAL_ORDER = ['수행과제', '도달목표', '지시사항', '수행사항', '미수행사항',
                 '수행결과', '마감회의', '문제점', '미해결 사항및 과제', '차기 주제']
STAGE_META = [
    ('1', '1단계 기획·분석', '프로젝트_진행일지_1단계_기획분석'),
    ('2', '2단계 설계', '프로젝트_진행일지_2단계_설계'),
    ('3', '3단계 구현', '프로젝트_진행일지_3단계_구현'),
    ('4', '4단계 배포', '프로젝트_진행일지_4단계_배포'),
    ('5', '5단계 피드백', '프로젝트_진행일지_5단계_피드백'),
]
DOC_TITLES = {
    1: '프로젝트 진행일지 — 1단계 기획·분석',
    2: '프로젝트 진행일지 — 2단계 설계',
    3: '프로젝트 진행일지 — 3단계 구현',
    4: '프로젝트 진행일지 — 4단계 배포',
    5: '프로젝트 진행일지 — 5단계 피드백',
}


def build_pdfs():
    print('== PDF 변환 ==')
    # 1) 진행일지 5종
    for i, j in enumerate(C.JOURNALS, 1):
        fills = j['fills']
        top = [('단계', C.STAGE_NAMES[i]), ('기간', C.PERIODS[i]),
               ('조', '3 조'), ('주제', ' '.join(fills['주제'])),
               ('팀원', ' '.join(fills['팀원']))]
        rows = [(k, fills[k]) for k in JOURNAL_ORDER if k in fills]
        rows.append(('보 고 자', ['조휘일 (서명)']))
        out = os.path.join(PDF_DIR, f'프로젝트_진행일지_{i}단계_{STAGE_META[i-1][1].split()[1]}.pdf')
        P.render_journal_pdf(out, DOC_TITLES[i], top, rows)
        print('  pdf', out)
    # 2) 산출물 5종 (hwpx 와 동일 모델)
    for d in C.DELIVERABLES:
        out = os.path.join(PDF_DIR, os.path.basename(d['out']).replace('.hwpx', '.pdf'))
        P.render_deliverable_pdf(out, d['doc_title'], C.SUBTITLE,
                                 C.meta(d['stage']), d['blocks'])
        print('  pdf', out)
    # 3) md 산출물 + 진행일지 md
    md_files = sorted(glob.glob('docs/산출물/*.md')) + ['docs/프로젝트_진행일지/진행일지.md']
    for f in md_files:
        txt = open(f, encoding='utf-8').read()
        title = os.path.splitext(os.path.basename(f))[0]
        out = os.path.join(PDF_DIR, title + '.pdf')
        P.render_markdown_pdf(out, txt, title)
        print('  pdf', out)


def verify():
    print('== 검증 ==')
    import zipfile
    for f in glob.glob('docs/*.hwpx') + glob.glob('docs/산출물/*.hwpx'):
        z = zipfile.ZipFile(f)
        x = z.read('Contents/section0.xml').decode('utf-8')
        n = len(re.findall(r'<hp:t[^>]*>([^<]+)</hp:t>', x))
        ok = x.endswith('</hs:sec>') and x.startswith('<?xml')
        print(f'  {f}: runs={n} wellformed_head={ok}')
    for f in sorted(glob.glob(PDF_DIR + '/*.pdf')):
        sz = os.path.getsize(f)
        print(f'  {f}: {sz//1024}KB')


if __name__ == '__main__':
    build_journals()
    build_deliverables()
    build_pdfs()
    verify()
