"""제로튠 휴지통(복원·영구삭제) 로컬 검증 — 390x844, API는 스텁."""
import json, sys, urllib.request
from playwright.sync_api import sync_playwright

BASE = "http://127.0.0.1:8899/index.html"
API = "https://suno-studio-sync.dudghks1210.workers.dev"

# 실제 운영 KV의 곡 2개를 그대로 스텁 데이터로 사용
live = json.load(open("live_songs.json"))
state = {"songs": live["songs"], "meta": live["meta"], "updatedAt": live.get("updatedAt", 0)}
puts = []

console_errors = []


def handler(route):
    r = route.request
    if r.method == "GET":
        route.fulfill(status=200, content_type="application/json",
                      body=json.dumps({"songs": state["songs"], "meta": state["meta"], "updatedAt": state["updatedAt"]}))
    else:
        body = json.loads(r.post_data or "{}")
        state["songs"] = body.get("songs", [])
        state["meta"] = body.get("meta", {})
        puts.append({"songs": len(state["songs"]), "trash": len((state["meta"] or {}).get("trash") or []),
                     "deleted": len((state["meta"] or {}).get("deleted") or {})})
        route.fulfill(status=200, content_type="application/json", body=json.dumps({"ok": True, "updatedAt": 1}))


def board_titles(page):
    return page.eval_on_selector_all("#song-list .card-title", "els => els.map(e => e.textContent.trim())")


def meta(page):
    return page.evaluate("() => { const d = JSON.parse(localStorage.getItem('suno-kids-studio-v1')); return {trash: d.meta.trash || [], deleted: d.meta.deleted || {}, songs: d.songs.map(s => s.title)}; }")


def swipe_delete(page, title):
    card = page.locator(".song-card", has_text=title).first
    box = card.bounding_box()
    page.mouse.move(box["x"] + box["width"] - 20, box["y"] + box["height"] / 2)
    page.mouse.down()
    for i in range(1, 9):
        page.mouse.move(box["x"] + box["width"] - 20 - i * 14, box["y"] + box["height"] / 2)
    page.mouse.up()
    page.wait_for_timeout(400)
    page.locator(".swipe-del", has_text="삭제").first.click()
    page.wait_for_timeout(500)


with sync_playwright() as p:
    b = p.chromium.launch()
    ctx = b.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=2)
    page = ctx.new_page()
    page.route(API + "/**", handler)
    page.route("**/sw.js", lambda r: r.abort())
    page.on("console", lambda m: console_errors.append(m.text) if m.type == "error" else None)
    page.on("pageerror", lambda e: console_errors.append("pageerror: " + str(e)))
    page.on("dialog", lambda d: d.accept())

    page.goto(BASE, wait_until="networkidle")
    page.wait_for_timeout(1200)
    print("boot songs:", board_titles(page))

    # 1) 임시 곡 생성
    page.click("#btn-new")
    page.fill("#new-title", "휴지통 테스트 곡")
    page.click("#btn-create")
    page.wait_for_timeout(600)
    page.click("#btn-back")
    page.wait_for_timeout(400)
    print("after create:", board_titles(page))

    # 2) 스와이프 삭제 → 휴지통
    swipe_delete(page, "휴지통 테스트 곡")
    m = meta(page)
    print("after swipe delete: songs", m["songs"], "trash", [(t["title"], t["deletedAt"]) for t in m["trash"]], "deleted", m["deleted"])
    assert "휴지통 테스트 곡" not in m["songs"], "삭제 후 보드에 남음"
    assert [t["title"] for t in m["trash"]] == ["휴지통 테스트 곡"], "휴지통에 안 들어감"
    tid = m["trash"][0]["id"]
    assert tid not in m["deleted"], "삭제만으로 tombstone이 생김"
    print("toast:", page.inner_text("#toast"))

    # 3) 설정 → 🗑️ 휴지통 (1)
    page.click("#btn-settings")
    page.wait_for_timeout(400)
    row = page.inner_text("#sheet-settings .sheet-row:has(#btn-trash)")
    print("settings row:", " / ".join(row.split("\n")))
    assert "(1)" in row, "휴지통 개수 표시 없음"
    page.click("#btn-trash")
    page.wait_for_timeout(500)
    print("trash sheet:", page.inner_text("#sheet-trash").replace("\n", " | "))
    page.screenshot(path="/workspace/downloads/suno-studio-verify/trash_modal_local.png")

    # 4) 복원
    page.click("#trash-list [data-restore]")
    page.wait_for_timeout(700)
    m = meta(page)
    print("after restore: songs", m["songs"], "trash", m["trash"])
    assert "휴지통 테스트 곡" in m["songs"], "복원 안 됨"
    assert not m["trash"], "복원 후 휴지통에 남음"
    print("trash sheet now:", page.inner_text("#trash-list").replace("\n", " | "))
    page.click("#sheet-trash [data-close]")
    page.wait_for_timeout(400)
    print("board after restore:", board_titles(page))

    # 5) 두 번 삭제해서 비우기 테스트 (스와이프 + 곡 메뉴 삭제)
    swipe_delete(page, "휴지통 테스트 곡")
    page.locator(".song-card", has_text="달님 자장가").first.click()
    page.wait_for_timeout(500)
    page.click("#btn-song-menu")
    page.wait_for_timeout(400)
    page.click("#btn-delete")
    page.wait_for_timeout(900)
    m = meta(page)
    print("after menu delete: songs", m["songs"], "trash", [t["title"] for t in m["trash"]], "deleted", m["deleted"])
    assert len(m["trash"]) == 2 and "달님 자장가" not in m["songs"], "곡 메뉴 삭제가 휴지통으로 안 감"
    print("menu-deleted tombstone:", m["deleted"].get(next(t["id"] for t in m["trash"] if t["title"] == "달님 자장가")))

    page.click("#btn-settings")
    page.wait_for_timeout(300)
    page.click("#btn-trash")
    page.wait_for_timeout(400)
    page.click("#btn-trash-empty")
    page.wait_for_timeout(900)
    m = meta(page)
    print("after empty: songs", m["songs"], "trash", m["trash"], "deleted", list(m["deleted"].keys()))
    assert not m["trash"], "비우기 후 휴지통이 남음"
    for t in ["휴지통 테스트 곡", "달님 자장가"]:
        pass
    page.screenshot(path="/workspace/downloads/suno-studio-verify/trash_empty_local.png")
    page.click("#sheet-trash [data-close]")
    page.wait_for_timeout(300)
    print("board after empty:", board_titles(page))

    # 6) 새로고침 후에도 유지(휴지통 비어 있고 곡 2개)
    page.reload(wait_until="networkidle")
    page.wait_for_timeout(1200)
    m = meta(page)
    print("after reload: songs", m["songs"], "trash", len(m["trash"]))
    assert m["songs"] == ["무지개 숫자 기차"], m["songs"]  # 달님 자장가 영구 삭제됨(스텁 상태)
    print("PUT 기록:", puts[-4:])
    print("콘솔 오류:", console_errors)
    b.close()
