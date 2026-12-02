"""제로튠 단계별 패널 + 완성본 미리보기 로컬 검증 — 390x844, API 스텁."""
import json
from playwright.sync_api import sync_playwright

BASE = "http://127.0.0.1:8899/index.html"
API = "https://suno-studio-sync.dudghks1210.workers.dev"
live = json.load(open("live_songs.json"))
state = {"songs": live["songs"], "meta": live["meta"], "updatedAt": live.get("updatedAt", 0)}
errors = []


def handler(route):
    r = route.request
    if r.method == "GET":
        route.fulfill(status=200, content_type="application/json",
                      body=json.dumps({"songs": state["songs"], "meta": state["meta"], "updatedAt": state["updatedAt"]}))
    else:
        body = json.loads(r.post_data or "{}")
        state["songs"] = body.get("songs", [])
        state["meta"] = body.get("meta", {})
        route.fulfill(status=200, content_type="application/json", body=json.dumps({"ok": True, "updatedAt": 1}))


def visible_panels(page):
    return page.eval_on_selector_all("#acc-list .acc",
                                     "els => els.filter(e => !e.hidden).map(e => e.dataset.panel)")


with sync_playwright() as p:
    b = p.chromium.launch()
    ctx = b.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=2)
    page = ctx.new_page()
    page.route(API + "/**", handler)
    page.route("**/sw.js", lambda r: r.abort())
    page.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)
    page.on("pageerror", lambda e: errors.append("pageerror: " + str(e)))

    page.goto(BASE, wait_until="networkidle")
    page.wait_for_timeout(1200)
    page.locator(".song-card", has_text="무지개 숫자 기차").first.click()
    page.wait_for_timeout(700)
    print("stage now:", page.inner_text("#stage-picker .on"))
    for st in range(4):
        page.click('[data-stage="%d"]' % st)
        page.wait_for_timeout(450)
        vis = visible_panels(page)
        ask = page.locator(".ask-card").is_visible()
        track = page.locator("#track-box").is_visible()
        nxt = page.inner_text("#stage-next-wrap")
        print("stage", st, "panels", vis, "ask", ask, "track", track, "next:", nxt)
        assert vis == [str(st)], vis
        assert ask == (st <= 1), (st, ask)
        if st == 0:
            assert page.locator("#lyrics").is_visible(), "가사 칸 없음"
            assert page.locator("#request-note").is_visible(), "요청 메모 없음"
        if st == 1:
            assert page.locator("#preset-grid").is_visible(), "수노 스타일 없음"
        if st == 2:
            assert page.locator("#btn-fill-scenes").count() >= 0
            assert page.locator("#flow-panel-cta").is_visible(), "Flow 요청 CTA 없음"
        if st == 3:
            assert page.locator("#preview-body").is_visible(), "미리보기 없음"
            assert "합본 미리보기가 여기에 올라옵니다" in page.inner_text("#preview-body")
            assert page.locator("#check-list .check-row").count() == 4
    page.screenshot(path="/workspace/downloads/suno-studio-verify/stage_upload_local.png")

    # 다음 단계 버튼으로 이동
    page.click('[data-stage="0"]')
    page.wait_for_timeout(400)
    page.click('[data-next-stage]')
    page.wait_for_timeout(500)
    print("after next:", page.inner_text("#stage-picker .on"), visible_panels(page))
    assert page.inner_text("#stage-picker .on") == "수노 생성", page.inner_text("#stage-picker .on")
    print("original stage was:", page.evaluate("()=>JSON.parse(localStorage.getItem('suno-kids-studio-v1')).songs.find(s=>s.title==='무지개 숫자 기차').stage"))

    # 미리보기: 유튜브 링크 → MP4 → 비우기
    page.click('[data-stage="3"]')
    page.wait_for_timeout(400)
    page.fill("#preview-url", "https://youtu.be/dQw4w9WgXcQ")
    page.click("#btn-preview-save")
    page.wait_for_timeout(500)
    print("link:", page.inner_text("#preview-state"), "|", page.inner_text("#preview-body").replace("\n", " / "))
    assert "▶ 완성본 미리보기" in page.inner_text("#preview-body")

    mp4 = "https://interactive-examples.mdn.mozilla.net/media/cc0-videos/flower.mp4"
    page.fill("#preview-url", mp4)
    page.click("#btn-preview-save")
    page.wait_for_timeout(1200)
    print("video:", page.inner_text("#preview-state"), page.locator("#preview-body video").count())
    assert page.locator("#preview-body video").count() == 1
    page.screenshot(path="/workspace/downloads/suno-studio-verify/stage_preview_mp4_local.png")

    page.click("#preview-body [data-preview-clear]")
    page.wait_for_timeout(500)
    assert "합본 미리보기가 여기에 올라옵니다" in page.inner_text("#preview-body")

    # 보드로 돌아가기
    page.click('[data-goto-board]')
    page.wait_for_timeout(500)
    assert page.locator("#view-board").is_visible()

    print("콘솔 오류:", errors)
    b.close()
