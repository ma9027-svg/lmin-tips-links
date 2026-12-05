import asyncio, json, sys
from playwright.async_api import async_playwright

URL = "https://ma9027-svg.github.io/lmin-tips-links/heating/"

async def main():
    errors, failed = [], []
    async with async_playwright() as p:
        browser = await p.chromium.launch(args=["--font-render-hinting=none"])
        ctx = await browser.new_context(
            viewport={"width": 390, "height": 844},
            device_scale_factor=2,
            is_mobile=True,
            has_touch=True,
            locale="ko-KR",
            user_agent="Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.0 Mobile/15E148 Safari/604.1",
        )
        page = await ctx.new_page()
        page.on("console", lambda m: errors.append(f"{m.type}: {m.text}") if m.type in ("error", "warning") else None)
        page.on("pageerror", lambda e: errors.append(f"pageerror: {e}"))
        page.on("requestfailed", lambda r: failed.append(f"{r.url} :: {r.failure}"))

        resp = await page.goto(URL, wait_until="networkidle", timeout=60000)
        print("HTTP", resp.status if resp else None)
        await page.wait_for_timeout(600)

        # ---- default state ----
        def txt(sel):
            return page.inner_text(sel)

        state = {}
        state["month"] = await txt("#monthSave")
        state["winter"] = await txt("#winterSave")
        state["pct"] = await txt("#pct")
        state["sticky"] = await txt("#stickyWon")
        state["brk"] = await page.inner_text("#brk")
        state["rx"] = (await page.inner_text("#rx"))[:200].replace("\n", " | ")
        state["banner_items"] = await page.locator(".item").count()
        state["imgs"] = await page.evaluate(
            "Array.from(document.images).map(i => ({src: i.currentSrc.split('/').pop(), ok: i.complete && i.naturalWidth > 0}))"
        )
        state["adslot"] = await page.locator(".ad-slot").count()
        state["template_hidden"] = await page.evaluate("document.querySelector('#adsense-sample').content.children.length")
        print(json.dumps(state, ensure_ascii=False, indent=1))

        # ---- interactions: 20만원 / 26도 / 계속 켬 / 거의 없음 ----
        await page.get_by_role("button", name="20만원").click()
        await page.eval_on_selector("#temp", "el => { el.value = 26; el.dispatchEvent(new Event('input', {bubbles:true})) }")
        await page.get_by_text("계속 켬", exact=True).click()
        await page.get_by_text("거의 없음", exact=True).click()
        await page.wait_for_timeout(400)
        after = {
            "month": await txt("#monthSave"),
            "winter": await txt("#winterSave"),
            "pct": await txt("#pct"),
            "capNote": (await txt("#capNote")),
            "tempNote": await txt("#tempNote"),
            "brkRows": (await page.inner_text("#brk")).replace("\n", " "),
        }
        print("AFTER:", json.dumps(after, ensure_ascii=False))

        # ---- extreme low state: 50,000 / 18도 / 완전 끔 / 잘 되어 있음 ----
        await page.get_by_role("button", name="5만원").click()
        await page.eval_on_selector("#temp", "el => { el.value = 18; el.dispatchEvent(new Event('input', {bubbles:true})) }")
        await page.get_by_text("완전 끔", exact=True).click()
        await page.get_by_text("잘 되어 있음", exact=True).click()
        await page.wait_for_timeout(300)
        low = {
            "month": await txt("#monthSave"),
            "pct": await txt("#pct"),
            "capNote": await txt("#capNote"),
            "rx1": (await page.inner_text("#rx")).split("\n")[0:3],
        }
        print("LOW:", json.dumps(low, ensure_ascii=False))

        # ---- copy button ----
        await ctx.grant_permissions(["clipboard-read", "clipboard-write"])
        await page.evaluate("window.scrollTo(0,0)")
        await page.get_by_role("button", name="결과 요약 복사").click()
        await page.wait_for_timeout(500)
        clip = await page.evaluate("navigator.clipboard.readText()")
        print("CLIP:", clip.replace("\n", " ⏎ ")[:400])
        print("TOAST:", await txt("#toast"))

        # ---- reset for a representative screenshot ----
        await page.reload(wait_until="networkidle")
        await page.wait_for_timeout(500)

        await page.screenshot(path="heating-mobile-proof.png", full_page=True)
        await page.screenshot(path="/tmp/heating-hero.png")

        print("ERRORS:", errors)
        print("FAILED:", failed)
        await browser.close()

asyncio.run(main())
