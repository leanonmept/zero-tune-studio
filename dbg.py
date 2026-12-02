import json
from playwright.sync_api import sync_playwright
BASE="http://127.0.0.1:8899/index.html"; API="https://suno-studio-sync.dudghks1210.workers.dev"
live=json.load(open("live_songs.json")); state={"songs":live["songs"],"meta":live["meta"],"updatedAt":live.get("updatedAt",0)}
def handler(route):
    r=route.request
    if r.method=="GET":
        route.fulfill(status=200,content_type="application/json",body=json.dumps({"songs":state["songs"],"meta":state["meta"],"updatedAt":state["updatedAt"]}))
    else:
        route.fulfill(status=200,content_type="application/json",body=json.dumps({"ok":True}))
with sync_playwright() as p:
    b=p.chromium.launch(); ctx=b.new_context(viewport={"width":390,"height":844},device_scale_factor=2)
    page=ctx.new_page(); page.route(API+"/**",handler); page.route("**/sw.js",lambda r:r.abort())
    page.goto(BASE,wait_until="networkidle"); page.wait_for_timeout(1200)
    page.locator(".song-card",has_text="무지개 숫자 기차").first.click(); page.wait_for_timeout(600)
    print("acc classes:", page.eval_on_selector_all(".acc","els=>els.map(e=>e.className)"))
    page.click('[data-acc="3"]'); page.wait_for_timeout(600)
    print("after click:", page.eval_on_selector_all(".acc","els=>els.map(e=>e.className)"))
    print("stage:", page.evaluate("()=>document.querySelector('#stage-picker .on') && document.querySelector('#stage-picker .on').textContent"))
    print("preview-state:", page.inner_text("#preview-state"))
    page.screenshot(path="/workspace/downloads/suno-studio-verify/dbg_acc.png")
    b.close()
