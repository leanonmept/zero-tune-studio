"""제로튠 완성본 미리보기 카드 로컬 검증 — 390x844, API 스텁."""
import json, sys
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


def song(page, title="무지개 숫자 기차"):
    return page.evaluate("""(t) => { const d = JSON.parse(localStorage.getItem('suno-kids-studio-v1'));
        return d.songs.find(s => s.title === t); }""", title)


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
    page.wait_for_timeout(600)
    # ④ 업로드 섹션 열기
    page.click('[data-acc="3"]')
    page.wait_for_timeout(400)
    print("preview state:", page.inner_text("#preview-state"))
    print("preview body:", page.inner_text("#preview-body"))
    assert "합본 미리보기가 여기에 올라옵니다" in page.inner_text("#preview-body")
    page.screenshot(path="/workspace/downloads/suno-studio-verify/preview_empty_local.png")

    # 유튜브 링크 저장
    yt = "https://youtu.be/dQw4w9WgXcQ"
    page.fill("#preview-url", yt)
    page.click("#btn-preview-save")
    page.wait_for_timeout(600)
    print("state:", page.inner_text("#preview-state"), "|", page.inner_text("#preview-body").replace("\n", " / "))
    assert song(page)["previewUrl"] == yt, song(page).get("previewUrl")
    assert "▶ 완성본 미리보기" in page.inner_text("#preview-body")
    href = page.get_attribute("#preview-body a.preview-btn", "href")
    print("href:", href)
    assert href == yt

    # MP4 저장 → video 태그
    mp4 = "https://interactive-examples.mdn.mozilla.net/media/cc0-videos/flower.mp4"
    page.fill("#preview-url", mp4)
    page.click("#btn-preview-save")
    page.wait_for_timeout(1500)
    print("state:", page.inner_text("#preview-state"))
    vid = page.locator("#preview-body video")
    assert vid.count() == 1, "video 태그 없음"
    print("video src:", vid.get_attribute("src"), "controls:", vid.get_attribute("controls") is not None,
          "playsinline:", vid.get_attribute("playsinline") is not None)
    page.screenshot(path="/workspace/downloads/suno-studio-verify/preview_mp4_local.png")

    # 잘못된 주소
    page.fill("#preview-url", "javascript:alert(1)")
    page.click("#btn-preview-save")
    page.wait_for_timeout(400)
    print("toast:", page.inner_text("#toast"))
    assert song(page)["previewUrl"] == mp4, "잘못된 주소가 저장됨"

    # 새로고침 후 유지
    page.reload(wait_until="networkidle")
    page.wait_for_timeout(1200)
    page.locator(".song-card", has_text="무지개 숫자 기차").first.click()
    page.wait_for_timeout(600)
    page.click('[data-acc="3"]')
    page.wait_for_timeout(400)
    print("after reload state:", page.inner_text("#preview-state"), "| sum-3:", page.inner_text("#sum-3"))
    assert page.locator("#preview-body video").count() == 1

    # 지우기 → 안내 문구 복귀
    page.click("#preview-body [data-preview-clear]")
    page.wait_for_timeout(600)
    print("after clear:", page.inner_text("#preview-body").replace("\n", " / "))
    assert "합본 미리보기가 여기에 올라옵니다" in page.inner_text("#preview-body")
    assert song(page)["previewUrl"] == "", song(page).get("previewUrl")

    page.screenshot(path="/workspace/downloads/suno-studio-verify/preview_after_clear_local.png")
    print("콘솔 오류:", errors)
    b.close()
