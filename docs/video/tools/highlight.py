# -*- coding: utf-8 -*-
"""본편 SRT 로 3분 하이라이트용 VTT 생성 + 본편 VTT 변환 (Pages <track> 용).

사용: python docs/video/tools/highlight.py
"""
import re
from pathlib import Path

VID = Path(__file__).resolve().parent.parent
SEGS = [(0, 12), (188, 22), (240, 40), (280, 25), (305, 30), (375, 15), (435, 20), (575, 16)]


def sec(t):
    h, m, rest = t.split(":")
    s, ms = rest.replace(",", ".").split(".")
    return int(h) * 3600 + int(m) * 60 + int(s) + int(ms) / 1000


def vtt_ts(x):
    return f"{int(x // 3600):02d}:{int(x % 3600 // 60):02d}:{x % 60:06.3f}"


def cues():
    out = []
    for blk in re.split(r"\n\s*\n", (VID / "parkpick_final.srt").read_text(encoding="utf-8").strip()):
        ln = blk.splitlines()
        a, b = [sec(x.strip()) for x in ln[1].split("-->")]
        out.append((a, b, " ".join(ln[2:])))
    return out


def main():
    cs = cues()
    full = ["WEBVTT", ""] + [f"{vtt_ts(a)} --> {vtt_ts(b)}\n{t}\n" for a, b, t in cs]
    (VID / "parkpick_final.vtt").write_text("\n".join(full), encoding="utf-8")
    hl, off = ["WEBVTT", ""], 0.0
    for s, d in SEGS:
        for a, b, t in cs:
            lo, hi = max(a, s), min(b, s + d)
            if hi - lo >= 0.8:
                hl.append(f"{vtt_ts(off + lo - s)} --> {vtt_ts(off + hi - s)}\n{t}\n")
        off += d
    (VID / "parkpick_highlight_3min.vtt").write_text("\n".join(hl), encoding="utf-8")
    print("cues:", len(cs), "highlight cues:", len(hl) // 3)


if __name__ == "__main__":
    main()
