"""장면 클립 생성(자막·구간 라벨·안내 태그) → 이어 붙이기 → 내레이션 합성 → 2-pass 인코딩 → SRT·하이라이트·썸네일."""
import json, os, subprocess, sys, textwrap
sys.path.insert(0, os.path.dirname(__file__))
from scenes import SCENES

HERE = os.path.dirname(os.path.abspath(__file__))
VID = os.path.abspath(os.path.join(HERE, ".."))
WORK = os.path.join(VID, "work")
for d in ("clips", "txt"): os.makedirs(os.path.join(WORK, d), exist_ok=True)
FPS, WEB0 = 30, 180
FONT = "malgunbd.ttf"


def sh(*a, **k):
    r = subprocess.run(a, cwd=WORK, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE, **k)
    if r.returncode: raise SystemExit(r.stderr.decode(errors="ignore")[-1500:])


def dt(textfile, size, fg, box, x, y, enable, bw=12):
    return (f"drawtext=fontfile={FONT}:textfile={textfile}:fontsize={size}:fontcolor={fg}:box=1:boxcolor={box}:boxborderw={bw}"
            f":x={x}:y={y}:line_spacing=2:enable='{enable}'")


def cues_for(sc, info):
    width = 40 if sc["kind"] == "slide" else 34
    out = []
    for text, a, b in info["cues"]:
        lines = textwrap.wrap(text, width)
        chunks = [lines[i:i + 2] for i in range(0, len(lines), 2)]
        total = sum(len("".join(c)) for c in chunks) or 1
        t = a
        for c in chunks:
            d = (b - a) * len("".join(c)) / total
            out.append(("\n".join(c), t, t + d)); t += d
    return out


def make_clip(sc):
    id, dur = sc["id"], sc["end"] - sc["start"]
    info = json.load(open(f"{WORK}/tts/{id}.json", encoding="utf-8"))
    flt = ["fps=30", "scale=1690:950:flags=lanczos,pad=1920:1080:115:0:color=0x0B1220" if sc["kind"] == "slide" else "scale=1920:1080:flags=lanczos", "setsar=1"]
    if id == "s14": flt.append(f"fade=t=out:st={dur - 0.4}:d=0.4")
    if id == "w01": flt.append("fade=t=in:st=0:d=0.4")
    lab = f"txt/{id}_lab.txt"; open(f"{WORK}/{lab}", "w", encoding="utf-8").write(sc["sec"])
    right = sc["kind"] == "slide"
    flt.append(dt(lab, 22 if right else 26, "white", "0x0B1220@0.78", "w-text_w-34" if right else "34", "h-40" if right else "h-52", "1", 7 if right else 9))
    if sc.get("tag"):
        tg = f"txt/{id}_tag.txt"; open(f"{WORK}/{tg}", "w", encoding="utf-8").write(sc["tag"])
        flt.append(dt(tg, 26, "0x0B1220", "0xFFC800@0.95", "34", "h-100", f"between(t,0.6,{min(dur - 0.5, 14)})", 9))
    if sc["kind"] != "slide" or True:
        for k, (txt, a, b) in enumerate(cues_for(sc, info)):
            f = f"txt/{id}_{k}.txt"; open(f"{WORK}/{f}", "w", encoding="utf-8").write(txt)
            flt.append(dt(f, 34, "white", "0x000000@0.62", "(w-text_w)/2", "h-52-text_h" if sc["kind"] == "slide" else "h-112-text_h", f"between(t,{a:.2f},{b + 0.12:.2f})"))
    fs = f"txt/{id}_filter.txt"; open(f"{WORK}/{fs}", "w", encoding="utf-8").write(",".join(flt))
    n = int(round(dur * FPS))
    if sc["kind"] == "slide":
        src = ["-loop", "1", "-framerate", "30", "-t", str(dur), "-i", f"slides/slide_{sc['slide']}.png"]
    else:
        name, off = {"e1": ("rec_docs.webm", "offsets_docs.json"), "e2": ("rec_gh.webm", "offsets_gh.json")}.get(id, ("rec_main.webm", "offsets_main.json"))
        o = json.load(open(f"{WORK}/{off}"))
        ss = o["offset"] if "offset" in o else o["_main"] + (sc["start"] - WEB0)
        src = ["-ss", f"{ss:.3f}", "-t", str(dur + 0.2), "-i", name]
    sh("ffmpeg", "-y", *src, "-/filter:v", fs, "-frames:v", str(n), "-r", "30", "-an",
       "-c:v", "libx264", "-crf", "15", "-preset", "veryfast", "-pix_fmt", "yuv420p", "-g", "30", f"clips/{id}.mp4")
    print("clip", id)


def srt():
    def ts(t): return f"{int(t // 3600):02}:{int(t % 3600 // 60):02}:{int(t % 60):02},{int(t % 1 * 1000):03}"
    out, n = [], 1
    for sc in SCENES:
        info = json.load(open(f"{WORK}/tts/{sc['id']}.json", encoding="utf-8"))
        for txt, a, b in cues_for(sc, info):
            out.append(f"{n}\n{ts(sc['start'] + a)} --> {ts(sc['start'] + b)}\n{txt}\n"); n += 1
    open(f"{VID}/parkpick_final.srt", "w", encoding="utf-8").write("\n".join(out))


def main():
    only = sys.argv[1:]
    for sc in SCENES:
        if not only or sc["id"] in only: make_clip(sc)
    with open(f"{WORK}/clips.txt", "w") as f:
        for sc in SCENES: f.write(f"file 'clips/{sc['id']}.mp4'\n")
    sh("ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", "clips.txt", "-c", "copy", "master_video.mp4")
    X = ["-c:v", "libx264", "-preset", "slow", "-profile:v", "high", "-r", "30", "-b:v", "1000k", "-maxrate", "3000k", "-bufsize", "6000k",
         "-x264-params", "keyint=150:min-keyint=30", "-pix_fmt", "yuv420p"]
    sh("ffmpeg", "-y", "-i", "master_video.mp4", *X, "-pass", "1", "-passlogfile", "pp2", "-an", "-f", "mp4", "NUL")
    sh("ffmpeg", "-y", "-i", "master_video.mp4", "-i", "narration.wav", *X, "-pass", "2", "-passlogfile", "pp2", "-map", "0:v", "-map", "1:a",
       "-c:a", "aac", "-b:a", "128k", "-ar", "48000", "-ac", "2", "-metadata:s:a:0", "language=kor", "-t", "600", "-movflags", "+faststart", f"{VID}/parkpick_final.mp4")
    srt()
    sh("ffmpeg", "-y", "-ss", "240", "-t", "60", "-i", f"{VID}/parkpick_final.mp4", "-vf", "scale=1280:-2", "-c:v", "libx264", "-b:v", "1000k", "-maxrate", "2000k",
       "-bufsize", "4000k", "-c:a", "aac", "-b:a", "96k", "-movflags", "+faststart", f"{VID}/parkpick_highlight.mp4")
    sh("ffmpeg", "-y", "-ss", "262", "-i", f"{VID}/parkpick_final.mp4", "-frames:v", "1", f"{VID}/video-thumbnail.png")
    print("done")


if __name__ == "__main__":
    main()
