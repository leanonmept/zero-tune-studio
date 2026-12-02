"""제로튠 라이브 검증 — 🗑 휴지통 + 🗂 단계별 패널 + 🎞️ 완성본 미리보기 (390x844, 실제 GitHub Pages/KV)."""
import json, sys, time
from playwright.sync_api import sync_playwright

URL = "https://leanonmept.github.io/zero-tune-studio/?v=v7verify"
KEY = "sk_UqH4huK-6BR2uWOtiVb6ENAoaKbUeP0efCs0z8M5xFY"
API = "https://suno-studio-sync.dudghks1210.workers.dev"
SHOT = "/workspace/downloads/suno-studio-verify/"
errors = []


def kv(page):
    return page.evaluate("""async (k) => {
      const r = await fetch('https://suno-studio-sync.dudghks1210.workers.dev/songs',
        { headers: { 'x-studio-key': k }, cache: 'no-store' });
      return await r.json();
    }""", KEY)


def wait_kv(page, pred, timeout=15):
    last = None
    for _ in range(timeout):
        last = kv(page)
        try:
            if pred(last):
                return last
        except Exception:
            pass
        time.sleep(1)
    return last


def local(page):
    return page.evaluate("""() => { const d = JSON.parse(localStorage.getItem('suno-kids-studio-v1'));
      return { songs: d.songs.map(s => ({ id: s.id, title: s.title, stage: s.stage, previewUrl: s.previewUrl || '' })),
               trash: (d.meta.trash || []).map(t => ({ id: t.id, title: t.title, deletedAt: t.deletedAt })),
               deleted: Object.keys(d.meta.deleted || {}) }; }""")


def board_titles(page):
    return page.eval_on_selector_all("#song-list .card-title", "els => els.map(e => e.textContent.trim())")


def swipe_delete(page, title):
    card = page.locator(".song-card", has_text=title).first
    box = card.bounding_box()
    page.mouse.move(box["x"] + box["width"] - 20, box["y"] + box["height"] / 2)
    page.mouse.down()
    for i in range(1, 9):
        page.mouse.move(box["x"] + box["width"] - 20 - i * 14, box["y"] + box["height"] / 2)
    page.mouse.up()
    page.wait_for_timeout(450)
    page.locator(".swipe-del", has_text="삭제").first.click()
    page.wait_for_timeout(900)


with sync_playwright() as p:
    b = p.chromium.launch()
    ctx = b.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=2)
    page = ctx.new_page()
    page.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)
    page.on("pageerror", lambda e: errors.append("pageerror: " + str(e)))
    page.on("dialog", lambda d: d.accept())

    page.goto(URL, wait_until="networkidle")
    page.wait_for_timeout(2000)
    print("boot:", board_titles(page))

    # ---------- 1) 임시 곡 생성 ----------
    page.click("#btn-new")
    page.fill("#new-title", "휴지통 확인용")
    page.click("#btn-create")
    page.wait_for_timeout(800)
    page.click("#btn-back")
    page.wait_for_timeout(600)
    print("after create:", board_titles(page))

    # ---------- 2) 스와이프 삭제 → 휴지통 ----------
    swipe_delete(page, "휴지통 확인용")
    print("toast:", page.inner_text("#toast").replace("\n", " "))
    st = local(page)
    print("local after delete:", st)
    assert [t["title"] for t in st["trash"]] == ["휴지통 확인용"], st["trash"]
    tid = st["trash"][0]["id"]
    assert tid not in st["deleted"], "삭제만으로 tombstone"
    k = wait_kv(page, lambda d: any(t.get("id") == tid for t in (d["meta"].get("trash") or [])))
    print("KV trash:", [(t.get("title"), t.get("deletedAt")) for t in (k["meta"].get("trash") or [])],
          "| KV deleted has id:", tid in (k["meta"].get("deleted") or {}))
    assert any(t.get("id") == tid for t in (k["meta"].get("trash") or [])), "KV로 동기화 안 됨"

    # ---------- 3) 설정 → 휴지통 목록 + 스크린샷 ----------
    page.click("#btn-settings")
    page.wait_for_timeout(500)
    print("settings row:", " / ".join(page.inner_text("#sheet-settings .sheet-row:has(#btn-trash)").split("\n")))
    page.click("#btn-trash")
    page.wait_for_timeout(700)
    print("trash sheet:", page.inner_text("#sheet-trash").replace("\n", " | "))
    page.screenshot(path=SHOT + "trash_modal.png")
    row_txt = page.inner_text("#trash-list")
    assert "휴지통 확인용" in row_txt and "삭제" in row_txt

    # ---------- 4) 복원 ----------
    page.click("#trash-list [data-restore]")
    page.wait_for_timeout(1000)
    st = local(page)
    print("after restore:", st["songs"], "trash", st["trash"])
    assert "휴지통 확인용" in [s["title"] for s in st["songs"]]
    assert not st["trash"]
    page.click("#sheet-trash [data-close]")
    page.wait_for_timeout(500)
    assert "휴지통 확인용" in board_titles(page)

    # ---------- 5) 곡 메뉴로 다시 삭제 → 영구 삭제 ----------
    page.locator(".song-card", has_text="휴지통 확인용").first.click()
    page.wait_for_timeout(700)
    page.click("#btn-song-menu")
    page.wait_for_timeout(500)
    page.click("#btn-delete")
    page.wait_for_timeout(1200)
    st = local(page)
    print("after menu delete:", st["songs"], st["trash"])
    assert len(st["trash"]) == 1 and "휴지통 확인용" not in [s["title"] for s in st["songs"]]
    page.click("#btn-settings")
    page.wait_for_timeout(400)
    page.click("#btn-trash")
    page.wait_for_timeout(600)
    page.click("#trash-list [data-purge]")
    page.wait_for_timeout(800)
    st = local(page)
    k = wait_kv(page, lambda d: tid in (d["meta"].get("deleted") or {}))
    print("after purge: trash", st["trash"], "| deleted has id:", tid in st["deleted"],
          "| KV deleted:", tid in (k["meta"].get("deleted") or {}))
    assert not st["trash"] and tid in st["deleted"]
    assert tid in (k["meta"].get("deleted") or {}), "영구 삭제가 KV로 안 감"
    page.screenshot(path=SHOT + "trash_empty_live.png")
    page.click("#sheet-trash [data-close]")
    page.wait_for_timeout(400)
    print("board now:", board_titles(page))

    # ---------- 6) 단계별 패널 + 미리보기 (s-train, 원래 stage 3) ----------
    page.locator(".song-card", has_text="무지개 숫자 기차").first.click()
    page.wait_for_timeout(800)
    for st_i in range(4):
        page.click('[data-stage="%d"]' % st_i)
        page.wait_for_timeout(500)
        vis = page.eval_on_selector_all("#acc-list .acc", "els => els.filter(e => !e.hidden).map(e => e.dataset.panel)")
        ask = page.locator(".ask-card").is_visible()
        track = page.locator("#track-box").is_visible()
        print("stage", st_i, "panels", vis, "ask", ask, "track", track, "| next:", page.inner_text("#stage-next-wrap"))
        assert vis == [str(st_i)], vis
        assert ask == (st_i <= 1)
    page.screenshot(path=SHOT + "stage_upload_live.png")
    assert "합본 미리보기가 여기에 올라옵니다" in page.inner_text("#preview-body")

    mp4 = "https://interactive-examples.mdn.mozilla.net/media/cc0-videos/flower.mp4"
    page.fill("#preview-url", mp4)
    page.click("#btn-preview-save")
    page.wait_for_timeout(1500)
    print("preview:", page.inner_text("#preview-state"), "| video:", page.locator("#preview-body video").count())
    assert page.locator("#preview-body video").count() == 1
    page.screenshot(path=SHOT + "preview_mp4_live.png")
    k = wait_kv(page, lambda d: [s for s in d["songs"] if s["id"] == "s-train"][0].get("previewUrl") == mp4)
    tr = [s for s in k["songs"] if s["id"] == "s-train"][0]
    print("KV previewUrl:", tr.get("previewUrl"))
    assert tr.get("previewUrl") == mp4, "previewUrl 동기화 안 됨"

    page.click("#preview-body [data-preview-clear]")
    page.wait_for_timeout(1200)
    assert "합본 미리보기가 여기에 올라옵니다" in page.inner_text("#preview-body")

    # ---------- 7) 원래 단계(3)로 복귀 · 새로고침 확인 ----------
    page.click('[data-stage="3"]')
    page.wait_for_timeout(1000)
    page.reload(wait_until="networkidle")
    page.wait_for_timeout(2500)
    print("after reload board:", board_titles(page))
    st = local(page)
    print("after reload local:", st)
    assert [s["title"] for s in st["songs"]] == ["무지개 숫자 기차", "달님 자장가"], st["songs"]
    assert st["songs"][0]["stage"] == 3 and st["songs"][0]["previewUrl"] == ""
    k = kv(page)
    print("final KV songs:", [(s["id"], s["stage"], bool(s.get("previewUrl"))) for s in k["songs"]],
          "| trash:", len(k["meta"].get("trash") or []))
    print("콘솔 오류:", errors)
    b.close()
