# -*- coding: utf-8 -*-
"""reportlab 기반 PDF 렌더러.

동일한 블록 모델(HWPX 생성에 쓴 것)을 PDF 로 변환한다.
- render_deliverable_pdf(path, doc_title, subtitle, meta_rows, blocks)
- render_journal_pdf(path, title, rows)   rows: [(label, [lines])]
- render_markdown_pdf(path, md_text)
"""
import re

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (BaseDocTemplate, Frame, PageTemplate,
                                Paragraph, Spacer, Table, TableStyle)

FONT = 'Malgun'
FONT_B = 'MalgunB'
GREEN = colors.HexColor('#1F5C3A')
GREEN_TXT = colors.HexColor('#1B5E3B')
LGREEN = colors.HexColor('#E8F0EB')
LGREEN2 = colors.HexColor('#F6F8F7')
GREY = colors.HexColor('#6B7280')
GRID = colors.HexColor('#B9C4BD')
INK = colors.HexColor('#222222')

_STYLES = {}


def _init():
    if _STYLES:
        return
    pdfmetrics.registerFont(TTFont(FONT, r'C:\Windows\Fonts\malgun.ttf'))
    pdfmetrics.registerFont(TTFont(FONT_B, r'C:\Windows\Fonts\malgunbd.ttf'))
    _STYLES.update({
        'title': ParagraphStyle('title', fontName=FONT_B, fontSize=20, leading=26,
                                alignment=1, textColor=GREEN_TXT, spaceAfter=4),
        'subtitle': ParagraphStyle('subtitle', fontName=FONT, fontSize=11, leading=15,
                                   alignment=1, textColor=colors.HexColor('#4B5563'),
                                   spaceAfter=14),
        'h1': ParagraphStyle('h1', fontName=FONT_B, fontSize=15, leading=24,
                             textColor=GREEN_TXT, spaceBefore=16, spaceAfter=10),
        'h2': ParagraphStyle('h2', fontName=FONT_B, fontSize=12.5, leading=20,
                             textColor=INK, spaceBefore=8, spaceAfter=4),
        'body': ParagraphStyle('body', fontName=FONT, fontSize=10, leading=16,
                               textColor=INK, alignment=4, spaceAfter=4),
        'bullet': ParagraphStyle('bullet', fontName=FONT, fontSize=10, leading=16,
                                 textColor=INK, leftIndent=10, spaceAfter=3),
        'caption': ParagraphStyle('caption', fontName=FONT, fontSize=9, leading=12,
                                  textColor=GREY, spaceBefore=3, spaceAfter=10),
        'th': ParagraphStyle('th', fontName=FONT_B, fontSize=9.5, leading=13.5,
                             alignment=1, textColor=colors.white),
        'tdl': ParagraphStyle('tdl', fontName=FONT_B, fontSize=9.5, leading=13.5,
                              alignment=1, textColor=INK),
        'td': ParagraphStyle('td', fontName=FONT, fontSize=9.5, leading=13.5,
                             textColor=INK),
        'tdc': ParagraphStyle('tdc', fontName=FONT, fontSize=9.5, leading=13.5,
                              alignment=1, textColor=INK),
        'tdr': ParagraphStyle('tdr', fontName=FONT, fontSize=9.5, leading=13.5,
                              alignment=2, textColor=INK),
        'head': ParagraphStyle('head', fontName=FONT, fontSize=8.5, leading=11,
                               alignment=2, textColor=GREY),
    })


def _esc(t):
    return str(t).replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')


def _pstyle(kind):
    return {'label': 'tdl', 'text': 'td', 'center': 'tdc', 'num': 'tdr'}[kind]


def _make_table(headers, weights, rows, kinds, avail_w):
    ncol = len(weights)
    tot = sum(weights)
    cw = [avail_w * w / tot for w in weights]
    data = []
    spans = []
    if headers:
        data.append([Paragraph(_esc(h), _STYLES['th']) for h in headers])
    for row in rows:
        line = []
        for c, cellv in enumerate(row):
            st = _STYLES[_pstyle(kinds[c] if kinds else 'text')]
            line.append(Paragraph(_esc(cellv).replace('\n', '<br/>'), st))
        data.append(line)
    t = Table(data, colWidths=cw, repeatRows=1 if headers else 0)
    cmds = [
        ('GRID', (0, 0), (-1, -1), 0.6, GRID),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('TOPPADDING', (0, 0), (-1, -1), 4),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 4),
        ('LEFTPADDING', (0, 0), (-1, -1), 7),
        ('RIGHTPADDING', (0, 0), (-1, -1), 7),
    ]
    if headers:
        cmds += [('BACKGROUND', (0, 0), (-1, 0), GREEN)]
    if kinds:
        label_cols = [i for i, k in enumerate(kinds) if k == 'label']
        for c in label_cols:
            r0 = 1 if headers else 0
            cmds.append(('BACKGROUND', (c, r0), (c, -1), LGREEN))
        # zebra for readability on wide tables
        if ncol >= 3:
            r0 = 1 if headers else 0
            for r in range(r0, len(data)):
                if (r - r0) % 2 == 1:
                    cmds.append(('BACKGROUND', (0, r), (-1, r), LGREEN2))
                    for c in label_cols:
                        cmds.append(('BACKGROUND', (c, r), (c, r), LGREEN))
    t.setStyle(TableStyle(cmds))
    return t


class _Doc(BaseDocTemplate):
    def __init__(self, path, running=''):
        super().__init__(path, pagesize=A4, leftMargin=16 * mm, rightMargin=16 * mm,
                         topMargin=20 * mm, bottomMargin=18 * mm, title=running)
        frame = Frame(self.leftMargin, self.bottomMargin, self.width, self.height, id='f')
        self._running = running
        self.addPageTemplates([PageTemplate(id='p', frames=[frame],
                                            onPage=self._deco)])

    def _deco(self, canv, doc):
        canv.saveState()
        canv.setFont(FONT, 8.5)
        canv.setFillColor(GREY)
        canv.drawRightString(A4[0] - 16 * mm, A4[1] - 12 * mm, self._running)
        canv.setStrokeColor(GRID)
        canv.setLineWidth(0.5)
        canv.line(16 * mm, A4[1] - 14 * mm, A4[0] - 16 * mm, A4[1] - 14 * mm)
        canv.drawCentredString(A4[0] / 2, 10 * mm, f'- {doc.page} -')
        canv.restoreState()


def _flow_of_blocks(blocks, avail_w):
    flow = []
    for b in blocks:
        k = b[0]
        if k == 'table':
            _, headers, weights, rows, kinds = b
            flow.append(_make_table(headers, weights, rows, kinds, avail_w))
            flow.append(Spacer(1, 10))   # 표 아래 제목 사이 여백
        elif k == 'caption':
            flow.append(Paragraph(_esc(b[1]), _STYLES['caption']))
        elif k == 'bullet':
            flow.append(Paragraph('•&nbsp;&nbsp;' + _esc(b[1]), _STYLES['bullet']))
        else:
            st = {'h1': 'h1', 'h2': 'h2', 'p': 'body'}[k]
            flow.append(Paragraph(_esc(b[1]), _STYLES[st]))
    return flow


def render_deliverable_pdf(path, doc_title, subtitle, meta_rows, blocks):
    _init()
    doc = _Doc(path, doc_title)
    flow = [Paragraph(_esc(doc_title.split('·', 1)[-1].strip()), _STYLES['title']),
            Paragraph(_esc(subtitle), _STYLES['subtitle']),
            _make_table(['항목', '내용'], [18, 82], meta_rows,
                        ['label', 'text'], doc.width),
            Spacer(1, 10)]
    flow += _flow_of_blocks(blocks, doc.width)
    doc.build(flow)


def render_journal_pdf(path, title, top_rows, rows):
    """top_rows: 메타 [(label,value)] / rows: [(label,[lines])]."""
    _init()
    doc = _Doc(path, title)
    flow = [Paragraph(_esc(title), _STYLES['title']), Spacer(1, 6)]
    meta = [[Paragraph(_esc(l), _STYLES['tdl']),
             Paragraph(_esc(v), _STYLES['td'])] for l, v in top_rows]
    t = Table(meta, colWidths=[doc.width * 0.22, doc.width * 0.78])
    t.setStyle(TableStyle([
        ('GRID', (0, 0), (-1, -1), 0.6, GRID),
        ('BACKGROUND', (0, 0), (0, -1), colors.HexColor('#EDEDED')),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('TOPPADDING', (0, 0), (-1, -1), 5), ('BOTTOMPADDING', (0, 0), (-1, -1), 5),
        ('LEFTPADDING', (0, 0), (-1, -1), 8),
    ]))
    flow += [t, Spacer(1, 10)]
    data = [[Paragraph(_esc(l), _STYLES['tdl']),
             Paragraph('<br/>'.join(_esc(x) for x in v), _STYLES['td'])]
            for l, v in rows]
    t2 = Table(data, colWidths=[doc.width * 0.22, doc.width * 0.78], repeatRows=0)
    t2.setStyle(TableStyle([
        ('GRID', (0, 0), (-1, -1), 0.6, GRID),
        ('BACKGROUND', (0, 0), (0, -1), colors.HexColor('#EDEDED')),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('TOPPADDING', (0, 0), (-1, -1), 5), ('BOTTOMPADDING', (0, 0), (-1, -1), 5),
        ('LEFTPADDING', (0, 0), (-1, -1), 8),
    ]))
    flow.append(t2)
    doc.build(flow)


# ---------- markdown → pdf ----------

def render_markdown_pdf(path, md_text, title=None):
    _init()
    doc = _Doc(path, title or '')
    lines = md_text.splitlines()
    flow = []
    i = 0
    in_code = False
    code_buf = []
    tbl_buf = []

    def flush_tbl():
        nonlocal tbl_buf
        rows = [r for r in tbl_buf if not re.match(r'^\s*\|[\s:|-]+\|\s*$', r)]
        if rows:
            parsed = [[c.strip() for c in r.strip().strip('|').split('|')] for r in rows]
            headers = parsed[0] if len(parsed) > 1 else None
            body_rows = parsed[1:] if headers else parsed
            ncol = len(parsed[0])
            kinds = ['text'] * ncol
            if ncol >= 2:
                kinds[0] = 'label'
            flow.append(_make_table(headers, [1] * ncol, body_rows, kinds, doc.width))
            flow.append(Spacer(1, 8))
        tbl_buf = []

    while i < len(lines):
        ln = lines[i]
        if ln.strip().startswith('```'):
            if in_code:
                in_code = False
                for c in code_buf:
                    flow.append(Paragraph(_esc(c) if c.strip() else '&nbsp;',
                                          ParagraphStyle('code', fontName=FONT,
                                                         fontSize=8.5, leading=11,
                                                         leftIndent=14, textColor=INK,
                                                         backColor=LGREEN2)))
                code_buf = []
            else:
                flush_tbl(); in_code = True
            i += 1
            continue
        if in_code:
            code_buf.append(ln); i += 1; continue
        if ln.strip().startswith('|'):
            tbl_buf.append(ln); i += 1; continue
        if tbl_buf:
            flush_tbl()
        s = ln.strip()
        if not s:
            i += 1; continue
        s = re.sub(r'\*\*(.+?)\*\*', r'\1', s)
        s = re.sub(r'`([^`]+)`', r'\1', s)
        if s.startswith('# '):
            flow.append(Paragraph(_esc(s[2:]), _STYLES['title']))
        elif s.startswith('## '):
            flow.append(Paragraph(_esc(s[3:]), _STYLES['h1']))
        elif s.startswith('### '):
            flow.append(Paragraph(_esc(s[4:]), _STYLES['h2']))
        elif s.startswith('#### '):
            flow.append(Paragraph(_esc(s[5:]), _STYLES['h2']))
        elif s.startswith('>'):
            flow.append(Paragraph(_esc(s.lstrip('> ')), _STYLES['caption']))
        elif re.match(r'^[-*+] ', s):
            flow.append(Paragraph('•&nbsp;&nbsp;' + _esc(s[2:]), _STYLES['bullet']))
        elif re.match(r'^\d+[.)] ', s):
            flow.append(Paragraph(_esc(s), _STYLES['bullet']))
        else:
            flow.append(Paragraph(_esc(s), _STYLES['body']))
        i += 1
    if tbl_buf:
        flush_tbl()
    doc.build(flow)
