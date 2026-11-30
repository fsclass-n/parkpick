"""시연 화면 자동 녹화 (Playwright + Chrome). 장면 시간(scenes.py)에 맞춰 동작하고, 장면별 시작 오프셋을 offsets.json 에 저장합니다.
사전 준비: docs/video/work/dist 에 Mock 빌드, `npx vite preview --outDir ../docs/video/work/dist --port 4173` 실행."""
import json, math, os, shutil, sys, time
from playwright.sync_api import sync_playwright

WORK = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "work"))
BASE = "http://localhost:4173"
W, H = 1920, 1080
WEB0 = 180  # 영상 03:00 = 시연 시작
ACTIONS_URL = "https://github.com/fsclass-n/parkpick/actions/runs/45544091233"
DOCS_URL = "https://parkpick-api.onrender.com/docs"

INIT = """
(() => {
  const add = () => {
    if (document.getElementById('__cur')) return;
    const c = document.createElement('div'); c.id = '__cur';
    c.style.cssText = 'position:fixed;left:1500px;top:900px;width:40px;height:40px;margin:-20px 0 0 -20px;border-radius:50%;background:rgba(255,200,0,.30);border:3px solid #FFC800;z-index:2147483647;pointer-events:none';
    document.documentElement.appendChild(c);
    const st = document.createElement('style');
    st.textContent = '@keyframes __ring{from{transform:scale(.6);opacity:.95}to{transform:scale(2.4);opacity:0}}@keyframes __hl{0%{opacity:0}20%{opacity:1}80%{opacity:1}100%{opacity:0}} main{min-height:100vh}';
    document.documentElement.appendChild(st);
    window.addEventListener('mousemove', e => { c.style.left = e.clientX + 'px'; c.style.top = e.clientY + 'px'; }, true);
    window.addEventListener('mousedown', e => {
      const r = document.createElement('div');
      r.style.cssText = `position:fixed;left:${e.clientX}px;top:${e.clientY}px;width:40px;height:40px;margin:-20px 0 0 -20px;border-radius:50%;border:3px solid #FFC800;z-index:2147483646;pointer-events:none;animation:__ring .5s ease-out forwards`;
      document.documentElement.appendChild(r); setTimeout(() => r.remove(), 600);
    }, true);
    window.__hl = (x, y, w, h, ms = 1600) => {
      const d = document.createElement('div');
      d.style.cssText = `position:fixed;left:${x - 6}px;top:${y - 6}px;width:${w + 12}px;height:${h + 12}px;border:3px solid #34F5A0;border-radius:12px;box-shadow:0 0 14px rgba(52,245,160,.5);z-index:2147483645;pointer-events:none;animation:__hl ${ms}ms ease-in-out forwards`;
      document.documentElement.appendChild(d); setTimeout(() => d.remove(), ms + 100);
    };
  };
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', add); else add();
})();
"""


class Rec:
    def __init__(self, page, S, E):
        self.p, self.S, self.E = page, S, E

    def at(self, off):
        d = self.S + off - time.monotonic()
        if d > 0: time.sleep(d)
        elif d < -0.5: print(f"   ! 지연 {-d:.1f}s (offset {off})")

    def done(self):
        self.at(self.E - self.S)

    def box(self, loc):
        try:
            loc.first.wait_for(state="visible", timeout=4000)
            return loc.first.bounding_box()
        except Exception as e:
            print("   ! 요소 없음:", str(loc)[-110:]); return None

    def mv(self, loc, dur=0.7, dx=0.5, dy=0.5):
        b = self.box(loc) if not isinstance(loc, dict) else loc
        if not b: return None
        tx, ty = b["x"] + b["width"] * dx, b["y"] + b["height"] * dy
        sx, sy = getattr(self, "pos", (1500, 900))
        n = max(int(dur / 0.03), 1)
        for i in range(1, n + 1):
            t = i / n; e = t * t * (3 - 2 * t)
            self.p.mouse.move(sx + (tx - sx) * e, sy + (ty - sy) * e); time.sleep(dur / n)
        self.pos = (tx, ty); return b

    def hl(self, loc, ms=1600):
        b = self.box(loc) if not isinstance(loc, dict) else loc
        if b: self.p.evaluate("([x,y,w,h,ms])=>window.__hl(x,y,w,h,ms)", [b["x"], b["y"], b["width"], b["height"], ms])

    def click(self, loc, dur=0.7, pause=0.9):
        b = self.mv(loc, dur)
        if b:
            time.sleep(0.25); self.p.mouse.down(); time.sleep(0.06); self.p.mouse.up(); time.sleep(pause)
        return b

    def smooth_scroll(self, y, dur=1.0):
        self.p.evaluate(f"window.scrollTo({{top:{y},behavior:'smooth'}})"); time.sleep(dur)

    def scroll_to(self, loc, dur=1.2, offset=90):
        try:
            y = loc.first.evaluate("el => el.getBoundingClientRect().top + window.scrollY")
            self.smooth_scroll(max(y - offset, 0), dur)
        except Exception: print("   ! 스크롤 대상 없음")


def new_ctx(pw, name):
    d = os.path.join(WORK, "rec_" + name)
    shutil.rmtree(d, ignore_errors=True)
    br = pw.chromium.launch(channel="chrome", headless=True, args=["--hide-scrollbars", "--force-device-scale-factor=1"])
    ctx = br.new_context(viewport={"width": W, "height": H}, record_video_dir=d, record_video_size={"width": W, "height": H}, locale="ko-KR")
    ctx.add_init_script(INIT)
    return br, ctx, d


def finish(br, ctx, page, d, name):
    page.close(); ctx.close(); br.close()
    f = [x for x in os.listdir(d) if x.endswith(".webm")][0]
    os.replace(os.path.join(d, f), os.path.join(WORK, f"rec_{name}.webm"))


def sc_map():
    sys.path.insert(0, os.path.dirname(__file__))
    from scenes import SCENES
    return {s["id"]: s for s in SCENES}


def main_run(pw, only=None):
    sm = sc_map()
    br, ctx, d = new_ctx(pw, "main")
    page = ctx.new_page(); created = time.monotonic()
    page.goto(BASE, wait_until="networkidle"); time.sleep(3.0)
    T0 = time.monotonic()
    offsets = {"_main": T0 - created}
    r = Rec(page, T0, T0)

    def scene(id):
        s = sm[id]; r.S, r.E = T0 + s["start"] - WEB0, T0 + s["end"] - WEB0
        print(f"[{id}] {s['start']}-{s['end']}")
        r.at(0)

    BT = lambda t: page.locator("button, [role=tab]").filter(has_text=t).first
    # w01 홈: 배너·티커
    scene("w01")
    r.mv(page.get_by_text("Netlify 데모 환경").first, 1.0); r.hl(page.get_by_text("Netlify 데모 환경").first)
    r.at(6); r.mv(page.get_by_text("LIVE OPS").first, 1.0); r.hl(page.locator("div.group").first, 2200)
    r.done()
    # w02 히어로 전광판
    scene("w02")
    led = page.get_by_text("PARKING GUIDANCE").first
    r.mv(led, 1.0, 0.3, 0.5); r.hl(page.locator("section").first.locator("div.rounded-2xl, div.rounded-3xl").last, 2400)
    r.at(10); r.mv(page.get_by_text("지금 빈 자리").first, 1.0); r.hl(page.get_by_text("지금 빈 자리").first)
    r.done()
    # w03 로그인 화면
    scene("w03")
    r.click(page.get_by_role("link", name="로그인").first); time.sleep(1.0)
    c1 = page.get_by_role("button", name="일반 사용자 체험")
    r.mv(c1, 0.8); r.hl(c1, 1800)
    r.at(7); c2 = page.get_by_role("button", name="테스트 관리자 로그인"); r.mv(c2, 0.8); r.hl(c2, 1800)
    r.at(11); r.mv(page.get_by_text("실제 관리자").first, 0.8); r.hl(page.get_by_text("실제 관리자").first, 1800)
    r.done()
    # w04 일반 사용자 체험
    scene("w04")
    r.click(c1, 0.8, 1.5)
    r.done()
    # w05 실시간 관제
    scene("w05")
    r.click(page.get_by_role("link", name="실시간 관제").first); time.sleep(1.2)
    r.smooth_scroll(330, 1.2)
    r.mv(page.get_by_text("전체 점유율").first, 0.8); r.hl(page.get_by_text("전체 점유율").first.locator("xpath=ancestor::div[contains(@class,'card') or contains(@class,'rounded')][1]"), 1800)
    r.at(9); r.click(BT("B2층"), 0.9); r.at(14); r.click(BT("B1층"), 0.8)
    r.at(20); ev = page.get_by_text("이벤트 관제").first; r.mv(ev, 1.0); r.hl(ev.locator("xpath=ancestor::div[contains(@class,'card') or contains(@class,'rounded') or contains(@class,'pp-')][1]"), 2400)
    r.at(30); r.mv({"x": 700, "y": 560, "width": 10, "height": 10}, 1.5)
    r.done()
    # w06 CCTV 영상 분석 뷰
    scene("w06")
    r.scroll_to(page.get_by_text("영상 분석 뷰").first, 1.4)
    r.click(BT("CCTV-B1-B"), 0.9); r.at(8); r.click(BT("CCTV-B1-C"), 0.8)
    r.at(14); r.mv({"x": 900, "y": 700, "width": 10, "height": 10}, 1.2)
    r.done()
    # w07 주차 유도
    scene("w07")
    r.click(page.get_by_role("link", name="주차 유도").first); time.sleep(1.0)
    r.smooth_scroll(330, 1.0)
    r.at(5); r.click(BT("전기차 충전"), 0.9)
    r.at(10); r.click(BT("B2층"), 0.8)
    r.at(14); r.click(BT("다시 추천받기"), 0.8)
    r.at(19); r.mv(page.get_by_text("추천 주차면").first, 1.0); r.hl(page.get_by_text("추천 주차면").first.locator("xpath=ancestor::div[contains(@class,'card') or contains(@class,'rounded') or contains(@class,'pp-')][1]"), 2400)
    r.at(25); r.mv({"x": 1150, "y": 560, "width": 10, "height": 10}, 1.2)
    r.done()
    # w08 내 차 찾기
    scene("w08")
    r.click(page.get_by_role("link", name="내 차 찾기").first); time.sleep(1.0)
    r.smooth_scroll(330, 1.0)
    r.at(4); r.click(BT("12가3456"), 0.9)
    r.at(8); r.click(BT("위치 조회"), 0.9)
    r.at(13); r.mv(page.get_by_text("입차 시각").first, 1.0); r.hl(page.get_by_text("입차 시각").first.locator("xpath=ancestor::div[contains(@class,'card') or contains(@class,'rounded') or contains(@class,'pp-')][1]"), 2200)
    r.at(19); r.mv({"x": 1150, "y": 560, "width": 10, "height": 10}, 1.2)
    r.done()
    # w09 운영 리포트
    scene("w09")
    r.click(page.get_by_role("link", name="운영 리포트").first); time.sleep(1.0)
    r.smooth_scroll(340, 1.2); r.at(6); r.mv({"x": 700, "y": 600, "width": 10, "height": 10}, 1.2)
    r.at(9); r.smooth_scroll(700, 1.4)
    r.done()
    # w10 /admin 차단
    scene("w10")
    page.evaluate("window.scrollTo(0,0)"); time.sleep(0.8)
    r.mv({"x": 960, "y": 12, "width": 10, "height": 10}, 1.0)
    page.goto(BASE + "/admin", wait_until="networkidle"); time.sleep(1.5)
    nav = page.locator("nav[aria-label='주 메뉴']")
    r.mv(nav, 1.0); r.hl(nav, 2600)
    r.done()
    # w11 로그아웃 → 테스트 관리자
    scene("w11")
    r.click(page.locator("header button:has(span.w-8.h-8)").first, 0.8, 0.8)
    r.click(page.get_by_role("button", name="로그아웃").locator("visible=true").first, 0.7, 1.5)
    if "/login" not in page.url: r.click(page.get_by_role("link", name="로그인").first, 0.8, 1.0)
    r.click(BT("테스트 관리자 로그인"), 0.8, 1.8)
    badge = page.get_by_text("TEST ADMIN").locator("visible=true").first; r.mv(badge, 0.9); r.hl(badge, 2200)
    r.done()
    # w12 관리자 대시보드
    scene("w12")
    r.click(page.locator("nav[aria-label='주 메뉴'] a").filter(has_text="관리자").first, 0.8, 1.2)
    r.smooth_scroll(330, 1.0)
    r.at(5); k = page.get_by_text("이동체 탐지 정확도").first; r.mv(k, 0.9); r.hl(k.locator("xpath=ancestor::div[contains(@class,'card') or contains(@class,'rounded') or contains(@class,'pp-')][1]"), 2200)
    r.at(14); r.smooth_scroll(700, 1.4); r.at(18); r.mv(page.get_by_text("AI 모델 성능").first, 1.0); r.hl(page.get_by_text("AI 모델 성능").first.locator("xpath=ancestor::div[contains(@class,'card') or contains(@class,'rounded') or contains(@class,'pp-')][1]"), 2600)
    r.done()
    # w13 회원 관리
    scene("w13")
    page.evaluate("window.scrollTo(0,0)")
    r.click(page.get_by_role("link", name="회원 관리"), 0.8, 1.2)
    r.smooth_scroll(330, 1.0)
    r.at(6); em = page.locator("td").filter(has_text="*").first; r.mv(em, 1.0); r.hl(em, 2200)
    r.at(11); inp = page.get_by_placeholder("이름·이메일 검색"); r.click(inp, 0.8, 0.3); page.keyboard.type("박미금", delay=220)
    r.at(18); page.once("dialog", lambda dlg: dlg.accept())
    b = page.locator("table button").first; r.click(b, 0.9, 0.3)
    r.at(21); t = page.get_by_text("읽기 전용입니다").locator("visible=true").first; r.hl(t, 2600)
    r.done()
    # w14 이벤트 관제
    scene("w14")
    page.evaluate("window.scrollTo(0,0)")
    r.click(page.get_by_role("link", name="이벤트 관제").first, 0.8, 1.2)
    r.smooth_scroll(330, 1.0)
    r.at(5); r.click(BT("미처리"), 0.8, 0.8)
    r.at(10); r.click(page.locator("table button").first, 0.9, 0.5); r.at(13); r.hl(page.get_by_text("읽기 전용입니다").locator("visible=true").first, 2400)
    r.done()
    # w15 AI 운영 리포트 → 시스템 설정
    scene("w15")
    page.evaluate("window.scrollTo(0,0)")
    r.click(page.get_by_role("link", name="AI 운영 리포트"), 0.8, 1.5)
    r.at(6); r.click(page.get_by_role("link", name="시스템 설정"), 0.8, 1.0)
    r.at(9); r.scroll_to(page.get_by_text("감사 로그").first, 1.6, 100)
    r.done()
    offsets["_end"] = time.monotonic() - created
    finish(br, ctx, page, d, "main")
    json.dump(offsets, open(os.path.join(WORK, "offsets_main.json"), "w"))


def ext_run(pw, name, url, scene_id, setup=None, actions=None):
    sm = sc_map(); s = sm[scene_id]; dur = s["end"] - s["start"]
    br, ctx, d = new_ctx(pw, name)
    page = ctx.new_page(); created = time.monotonic()
    page.goto(url, wait_until="networkidle", timeout=90000); time.sleep(2.0)
    if setup: setup(page)
    T0 = time.monotonic(); r = Rec(page, T0, T0 + dur)
    print(f"[{scene_id}] {dur}s")
    if actions: actions(r, page)
    r.done()
    off = T0 - created
    finish(br, ctx, page, d, name)
    json.dump({"offset": off}, open(os.path.join(WORK, f"offsets_{name}.json"), "w"))


def docs_actions(r, page):
    r.mv({"x": 900, "y": 300, "width": 10, "height": 10}, 1.0)
    r.at(4); r.smooth_scroll(520, 2.0); r.at(9); r.smooth_scroll(1000, 2.0); r.at(14); r.smooth_scroll(1500, 2.0)


def gh_actions(r, page):
    r.mv({"x": 800, "y": 420, "width": 10, "height": 10}, 1.0)
    r.at(4); r.smooth_scroll(260, 1.5)


if __name__ == "__main__":
    which = sys.argv[1] if len(sys.argv) > 1 else "all"
    with sync_playwright() as pw:
        if which in ("all", "main"): main_run(pw)
        if which in ("all", "ext"):
            ext_run(pw, "docs", DOCS_URL, "e1", actions=docs_actions)
            ext_run(pw, "gh", ACTIONS_URL, "e2", actions=gh_actions)
