"""장면별 내레이션 합성(edge-tts, 남성 신경망 음성). 문장 사이 0.35초 쉼, 장면 시간을 넘으면 속도 자동 조정."""
import asyncio, json, os, re, subprocess, sys, wave
import numpy as np
import edge_tts
sys.path.insert(0, os.path.dirname(__file__))
from scenes import SCENES, PRON

WORK = os.path.join(os.path.dirname(__file__), "..", "work")
OUT = os.path.join(WORK, "tts"); os.makedirs(OUT, exist_ok=True)
VOICE, RATE, PITCH, GAP, LEAD, SR = "ko-KR-HyunsuMultilingualNeural", "-6%", "-2Hz", 0.35, 0.3, 48000
VF = "highpass=f=80,acompressor=threshold=-20dB:ratio=2.5:attack=5:release=80,equalizer=f=3000:t=q:w=1.2:g=2"


def split(text):
    return [s.strip() for s in re.split(r"(?<=[.?!])\s+", text) if s.strip()]


def pron(s):
    for a, b in PRON: s = s.replace(a, b)
    return s


def run(*a): subprocess.run(a, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


def read(p):
    with wave.open(p) as w: return np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16)


def write(p, a):
    with wave.open(p, "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(a.astype(np.int16).tobytes())


async def synth(sc):
    parts, cues, pos = [np.zeros(int(LEAD * SR), dtype=np.int16)], [], LEAD
    for i, sent in enumerate(split(sc["text"])):
        mp3, wav = f"{OUT}/{sc['id']}_{i}.mp3", f"{OUT}/{sc['id']}_{i}.wav"
        await edge_tts.Communicate(pron(sent), VOICE, rate=RATE, pitch=PITCH).save(mp3)
        run("ffmpeg", "-y", "-i", mp3, "-ar", str(SR), "-ac", "1", "-af", VF, wav)
        a = read(wav); dur = len(a) / SR
        cues.append((sent, pos, pos + dur)); parts += [a, np.zeros(int(GAP * SR), dtype=np.int16)]; pos += dur + GAP
    audio = np.concatenate(parts)
    dur_total = len(audio) / SR - GAP
    room = (sc["end"] - sc["start"]) - 0.6
    f = 1.0
    if dur_total > room:
        f = dur_total / room
        raw = f"{OUT}/{sc['id']}_raw.wav"; write(raw, audio)
        run("ffmpeg", "-y", "-i", raw, "-filter:a", f"atempo={f:.4f}", "-ar", str(SR), f"{OUT}/{sc['id']}_fit.wav")
        audio = read(f"{OUT}/{sc['id']}_fit.wav")
        cues = [(t, a / f, b / f) for t, a, b in cues]
    write(f"{OUT}/{sc['id']}.wav", audio)
    json.dump(dict(cues=cues, speed=f, dur=len(audio) / SR, room=room), open(f"{OUT}/{sc['id']}.json", "w", encoding="utf-8"), ensure_ascii=False)
    print(f"{sc['id']:4} speed x{f:.2f} narration {len(audio)/SR:5.1f}s / scene {sc['end']-sc['start']}s")


async def main():
    for sc in SCENES:
        if not sys.argv[1:] or sc["id"] in sys.argv[1:]: await synth(sc)
    total = np.zeros(int(600 * SR) + SR, dtype=np.float32)
    for sc in SCENES:
        a = read(f"{OUT}/{sc['id']}.wav").astype(np.float32); s = int(sc["start"] * SR); total[s:s + len(a)] += a
    write(f"{WORK}/narration_raw.wav", np.clip(total, -32768, 32767))
    run("ffmpeg", "-y", "-i", f"{WORK}/narration_raw.wav", "-af", "loudnorm=I=-16:TP=-1.5:LRA=11", "-ar", "48000", "-ac", "2", f"{WORK}/narration.wav")
    print("narration.wav done")

asyncio.run(main())
