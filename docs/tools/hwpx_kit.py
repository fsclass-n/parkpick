# -*- coding: utf-8 -*-
"""HWPX 문서 생성·편집 도구.

- build_deliverable_hwpx: datapick 산출물 스타일(맑은 고딕, 녹색 표 헤더)을 재사용해
  빈 산출물 hwpx 를 내용이 채워진 문서로 만든다.
- fill_journal_hwpx: K-Digital 진행일지 템플릿의 빈 셀(주제/팀원/수행사항 등)을
  행 라벨 기준으로 채운다.

블록 모델(build_section 입력):
  ('h1', text) / ('h2', text) / ('p', text) / ('bullet', text) / ('caption', text)
  ('table', headers, weights, rows, col_kinds)
    headers: list[str] (녹색 헤더 행, 없으면 None)
    weights: list[int] 열 너비 비율 (합계는 자동 정규화, 전체폭 50458)
    rows:    list[list[str]]  셀 내 '\n' 은 문단 분리
    col_kinds: list[str] 'label'|'text'|'center'|'num'
"""
import html
import re
import zipfile
import zlib

PAGE_TEXT_W = 50458  # 본문 텍스트 폭 (HWPUNIT)

# ---- style id refs (datapick 산출물 header.xml 기준) ----
# charPr: 0 body10 #222 / 1 title20 B green / 2 h1 15 B green / 3 h2 12.5 B
#         4 caption 9 grey / 5 th 9.5 B white / 6 td 9.5 / 7 td-label 9.5 B
#         8 header/footer 8.5 grey / 9 subtitle 11 grey
# paraPr: 0 body LEFT160 / 1 bullet LEFT160 / 2 title CENTER130 / 3 h1 LEFT160
#         4 h2 LEFT160 / 5 caption LEFT130 / 6 td LEFT140 / 7 td-c CENTER140
#         8 header RIGHT120 / 9 subtitle CENTER140 / 10 first LEFT100
#         11 footer CENTER120 / 12 tbl-wrap LEFT100 / 13 tbl-wrap LEFT100
# borderFill: 2 thin-box / 3 #1F5C3A dark green / 5 #E8F0EB light green

_P = '<hp:p id="0" paraPrIDRef="{p}" styleIDRef="0" pageBreak="0" columnBreak="0" merged="0"><hp:run charPrIDRef="{c}">{inner}</hp:run></hp:p>'


def esc(t):
    return html.escape(str(t), quote=False)


def para(text, ppr, cpr):
    return _P.format(p=ppr, c=cpr, inner=f'<hp:t>{esc(text)}</hp:t>')


def h1(t):
    return para(t, 3, 2)


def h2(t):
    return para(t, 4, 3)


def body(t):
    return para(t, 0, 0)


def bullet(t):
    return para('•  ' + t, 1, 0)


def caption(t):
    return para(t, 5, 4)


def _cell(text, col, row, width, bf, ppr, cpr, header=0):
    paras = ''.join(
        f'<hp:p id="0" paraPrIDRef="{ppr}" styleIDRef="0" pageBreak="0" columnBreak="0" merged="0">'
        f'<hp:run charPrIDRef="{cpr}"><hp:t>{esc(line)}</hp:t></hp:run></hp:p>'
        for line in str(text).split('\n'))
    return (
        f'<hp:tc name="" header="{header}" hasMargin="1" protect="0" editable="0" dirty="0" '
        f'borderFillIDRef="{bf}"><hp:subList id="" textDirection="HORIZONTAL" lineWrap="BREAK" '
        f'vertAlign="CENTER" linkListIDRef="0" linkListNextIDRef="0" textWidth="0" textHeight="0" '
        f'hasTextRef="0" hasNumRef="0">{paras}</hp:subList>'
        f'<hp:cellAddr colAddr="{col}" rowAddr="{row}"/><hp:cellSpan colSpan="1" rowSpan="1"/>'
        f'<hp:cellSz width="{width}" height="1400"/>'
        f'<hp:cellMargin left="709" right="709" top="567" bottom="567"/></hp:tc>')


_CELL_STYLE = {  # kind -> (borderFill, paraPr, charPr)
    'label': (5, 7, 7),   # light-green label col, bold center
    'text': (2, 6, 6),    # body left
    'center': (2, 7, 6),  # body center
    'num': (2, 8, 6),     # body right (paraPr 8 = RIGHT)
}


def table(headers, weights, rows, col_kinds=None, tbl_id=1001, wrap_ppr=12):
    """표를 감싸는 <hp:p> 블록 생성."""
    ncol = len(weights)
    tot = sum(weights)
    widths = [w * PAGE_TEXT_W // tot for w in weights]
    widths[-1] += PAGE_TEXT_W - sum(widths)
    if col_kinds is None:
        col_kinds = ['text'] * ncol
    nrows = len(rows) + (1 if headers else 0)
    out = [f'<hp:tbl id="{tbl_id}" zOrder="1" numberingType="TABLE" textWrap="TOP_AND_BOTTOM" '
           f'textFlow="BOTH_SIDES" lock="0" dropcapstyle="None" pageBreak="NONE" repeatHeader="1" '
           f'rowCnt="{nrows}" colCnt="{ncol}" cellSpacing="0" borderFillIDRef="2" noAdjust="0">'
           f'<hp:sz width="{PAGE_TEXT_W}" widthRelTo="ABSOLUTE" height="{nrows * 1400}" '
           f'heightRelTo="ABSOLUTE" protect="0"/><hp:pos treatAsChar="1" affectLSpacing="0" '
           f'flowWithText="1" allowOverlap="0" holdAnchorAndSO="0" vertRelTo="PARA" '
           f'horzRelTo="COLUMN" vertAlign="TOP" horzAlign="LEFT" vertOffset="0" horzOffset="0"/>'
           f'<hp:outMargin left="0" right="0" top="0" bottom="0"/>'
           f'<hp:inMargin left="709" right="709" top="567" bottom="567"/>']
    r = 0
    if headers:
        out.append('<hp:tr>' + ''.join(
            _cell(t, c, 0, widths[c], 3, 7, 5, header=1)
            for c, t in enumerate(headers)) + '</hp:tr>')
        r = 1
    for ri, row in enumerate(rows):
        tcs = ''.join(
            _cell(row[c], c, ri + r, widths[c], *_CELL_STYLE[col_kinds[c]])
            for c in range(ncol))
        out.append(f'<hp:tr>{tcs}</hp:tr>')
    out.append('</hp:tbl>')
    return (f'<hp:p id="0" paraPrIDRef="{wrap_ppr}" styleIDRef="0" pageBreak="0" '
            f'columnBreak="0" merged="0"><hp:run charPrIDRef="0">'
            + ''.join(out) + '<hp:t/></hp:run></hp:p>')


_BLOCK_FN = {'h1': h1, 'h2': h2, 'p': body, 'bullet': bullet, 'caption': caption}


def build_section(doc_title, subtitle, meta_rows, blocks):
    """섹션 XML 전체 생성. head(페이지설정+머리말+꼬리말)는 ref 템플릿을 재사용."""
    ref = open(_REF_SEC, encoding='utf-8').read()
    head = ref[:ref.find('<hp:p id="0" paraPrIDRef="2"')]
    head = head.replace('DataPick  ·  01. 기획·분석 산출물', doc_title, 1)
    parts = [head,
             para(doc_title.split('·', 1)[-1].strip(), 2, 1),
             para(subtitle, 9, 9),
             table(['항목', '내용'], [18, 82], meta_rows,
                   ['label', 'text'], tbl_id=1001)]
    tid = 1002
    for b in blocks:
        if b[0] == 'table':
            _, headers, weights, rows, kinds = b
            parts.append(table(headers, weights, rows, kinds, tbl_id=tid))
            tid += 1
        else:
            parts.append(_BLOCK_FN[b[0]](b[1]))
    return ''.join(parts) + '</hs:sec>'


_REF_SEC = None  # set by caller (datapick donor section0.xml)


def repack_hwpx(donor, out_path, section_xml, preview_text, head_renames=None,
                header_xml=None):
    """donor hwpx 를 열어 section0.xml 을 교체하고 out_path 로 저장.

    donor 와 out_path 가 같아도 되도록 전체를 먼저 메모리에 읽는다.
    header_xml 을 주면 Contents/header.xml 도 교체한다."""
    zin = zipfile.ZipFile(donor)
    entries = [(item, zin.read(item.filename)) for item in zin.infolist()]
    zin.close()
    zout = zipfile.ZipFile(out_path, 'w', zipfile.ZIP_DEFLATED)
    for item, data in entries:
        if item.filename == 'Contents/section0.xml':
            data = section_xml.encode('utf-8')
        elif item.filename == 'Contents/header.xml' and header_xml:
            data = header_xml.encode('utf-8')
        elif item.filename == 'Preview/PrvText.txt':
            data = preview_text.encode('utf-8')
        elif head_renames:
            try:
                txt = data.decode('utf-8')
            except UnicodeDecodeError:
                txt = None
            if txt is not None:
                for a, b in head_renames.items():
                    txt = txt.replace(a, b)
                data = txt.encode('utf-8')
        zi = zipfile.ZipInfo(item.filename, item.date_time)
        zi.compress_type = zipfile.ZIP_STORED if item.filename == 'mimetype' else zipfile.ZIP_DEFLATED
        zi.external_attr = item.external_attr
        zout.writestr(zi, data)
    zout.close()


# ---------- 진행일지 채우기 ----------

def _fill_cell(tc_xml, lines):
    """빈 셀(tc) 안의 첫 hp:p 를 여러 문단으로 교체."""
    m = re.search(
        r'<hp:p id="0" paraPrIDRef="(\d+)"[^>]*><hp:run charPrIDRef="(\d+)"/>'
        r'(?:<hp:linesegarray>.*?</hp:linesegarray>)?</hp:p>', tc_xml, re.S)
    if not m:
        # 일부 셀은 paraPr 가 다른 형태일 수 있음 — 첫 hp:p 를 통째로 교체
        m = re.search(r'<hp:p id="0" paraPrIDRef="(\d+)"[^>]*>.*?</hp:p>',
                      tc_xml, re.S)
    if not m:
        raise ValueError('빈 셀 문단을 찾지 못함')
    ppr, cpr = m.group(1), (m.group(2) if m.lastindex >= 2 else '0')
    newps = ''.join(
        f'<hp:p id="0" paraPrIDRef="{ppr}" styleIDRef="0" pageBreak="0" columnBreak="0" '
        f'merged="0"><hp:run charPrIDRef="{cpr}"><hp:t>{esc(ln)}</hp:t></hp:run></hp:p>'
        for ln in lines)
    return tc_xml[:m.start()] + newps + tc_xml[m.end():]


def fill_journal_hwpx(src_path, out_path, fills):
    """fills: {라벨: [줄,...]}. 라벨 예: '주제','팀원','수행과제',..."""
    zin = zipfile.ZipFile(src_path)
    x = zin.read('Contents/section0.xml').decode('utf-8')
    trs = list(re.finditer(r'<hp:tr>(.*?)</hp:tr>', x, re.S))
    done = set()
    for label, lines in fills.items():
        want = re.sub(r'\s+', '', label)
        hit = False
        for m in trs:
            tr = m.group(0)
            # 라벨 셀(빈 run 이 없는 tc)의 텍스트를 이어 붙여 비교
            tcs = list(re.finditer(r'<hp:tc\b.*?</hp:tc>', tr, re.S))
            label_txt = ''
            for tc in tcs:
                if not re.search(r'<hp:run charPrIDRef="\d+"/>', tc.group(0)):
                    label_txt += ''.join(
                        re.findall(r'<hp:t[^>]*>([^<]*)</hp:t>', tc.group(0)))
            label_txt = re.sub(r'\s+', '', html.unescape(label_txt))
            if want != label_txt and want not in label_txt:
                continue
            # 값 셀: 빈 run 을 가진 tc
            for tc in tcs:
                if re.search(r'<hp:run charPrIDRef="\d+"/>', tc.group(0)):
                    newtc = _fill_cell(tc.group(0), lines)
                    new_tr = tr[:tc.start()] + newtc + tr[tc.end():]
                    x = x[:m.start()] + new_tr + x[m.end():]
                    trs = list(re.finditer(r'<hp:tr>(.*?)</hp:tr>', x, re.S))
                    hit = True
                    done.add(label)
                    break
            if hit:
                break
        if not hit:
            print(f'  [warn] 라벨 미발견: {label}')
    repack_hwpx(src_path, out_path, x, _journal_preview(fills))
    zin.close()


def _journal_preview(fills):
    subj = fills.get('주제', [''])[0]
    return subj[:60]
