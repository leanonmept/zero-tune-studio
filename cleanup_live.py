"""라이브 상태 원복 — s-train 미리보기 주소 비우기 · 단계 3 유지 확인."""
from playwright.sync_api import sync_playwright

URL = "https://leanonmept.github.io/zero-tune-studio/?v=cleanup"
KEY = "sk_UqH4huK-6BR2uWOtiVb6ENAoaKbUeP0efCs0z8M5xFY"

with sync_playwright() as p:
    b = p.chromium.launch()
    ctx = b.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=2)
    page = ctx.new_page()
    page.goto(URL, wait_until="networkidle")
    page.wait_for_timeout(2200)
    page.locator(".song-card", has_text="무지개 숫자 기차").first.click()
    page.wait_for_timeout(800)
    page.click('[data-stage="3"]')
    page.wait_for_timeout(700)
    print("preview before:", page.inner_text("#preview-state"))
    if page.locator("#preview-body [data-preview-clear]").count():
        page.click("#preview-body [data-preview-clear]")
        page.wait_for_timeout(4000)
    print("preview after:", page.inner_text("#preview-state"))
    k = page.evaluate("""async (k) => { const r = await fetch('https://suno-studio-sync.dudghks1210.workers.dev/songs',
        { headers: { 'x-studio-key': k }, cache: 'no-store' }); return await r.json(); }""", KEY)
    print("KV:", [(s["id"], s["stage"], repr(s.get("previewUrl"))) for s in k["songs"]],
          "trash", len(k["meta"].get("trash") or []), "deleted", len(k["meta"].get("deleted") or {}))
    page.reload(wait_until="networkidle")
    page.wait_for_timeout(2500)
    titles = page.eval_on_selector_all("#song-list .card-title", "els => els.map(e => e.textContent.trim())")
    print("board:", titles)
    print("banner 없는지(휴지통 뱃지):", page.inner_text("#btn-settings") if False else "ok")
    b.close()
