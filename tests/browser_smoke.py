"""Real Chromium smoke test of the generated static site; no external API."""
import argparse
import functools
import json
import threading
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from playwright.sync_api import sync_playwright, expect

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--site",type=Path,required=True)
    p.add_argument("--screenshots",type=Path,required=True)
    args=p.parse_args()
    args.screenshots.mkdir(parents=True,exist_ok=True)
    data=json.loads((args.site/"data.json").read_text(encoding="utf-8"))
    assert data["editorial"], "No actual archived briefs to test"
    handler=functools.partial(SimpleHTTPRequestHandler,directory=str(args.site))
    server=ThreadingHTTPServer(("127.0.0.1",0),handler)
    threading.Thread(target=server.serve_forever,daemon=True).start()
    url=f"http://127.0.0.1:{server.server_port}/"
    try:
        with sync_playwright() as pw:
            browser=pw.chromium.launch()
            for width,height in [(1366,768),(390,844)]:
                page=browser.new_page(viewport={"width":width,"height":height},device_scale_factor=1)
                errors=[]
                page.on("pageerror",lambda exc: errors.append(str(exc)))
                page.goto(url,wait_until="networkidle")
                expect(page.locator("#status")).to_contain_text("G2.1")
                expect(page.locator(".cat-chip")).to_have_count(9)
                page.get_by_role("button",name="海外新品雷达",exact=False).click()
                expect(page.locator("#heading")).to_contain_text("海外新品雷达")
                expect(page.locator("#brief-list .card").first).to_be_visible()
                expect(page.locator("#brief-list .detail-summary").first).not_to_be_visible()
                page.locator("#radar-genre").select_option("td")
                expect(page.locator("#brief-list")).to_contain_text("SupaMerge")
                page.locator("#radar-genre").select_option("all")
                page.locator("#radar-region").select_option("NO")
                expect(page.locator("#brief-list")).to_contain_text("BaBaa Bye!")
                page.locator("#radar-region").select_option("all")
                page.locator("#radar-platform").select_option("iOS")
                expect(page.locator("#brief-list")).to_contain_text("SupaMerge")
                page.get_by_role("link",name="SupaMerge",exact=False).first.click()
                expect(page.locator("#product-page")).to_be_visible()
                expect(page.locator(".product-name")).to_have_text("SupaMerge")
                page.get_by_role("button",name="返回雷达",exact=False).click()
                expect(page.locator("#heading")).to_contain_text("海外新品雷达")
                page.get_by_role("button",name="产品档案库",exact=False).click()
                expect(page.locator("#heading")).to_contain_text("产品档案库")
                page.locator("#search").fill("SupaMerge")
                expect(page.locator(".product-card")).to_have_count(1)
                page.locator(".product-card .product-link").click()
                expect(page.locator(".product-name")).to_have_text("SupaMerge")
                expect(page.locator(".product-timeline")).to_contain_text("合并方块")
                page.get_by_role("combobox",name="研究状态",exact=True).select_option("queued")
                page.reload(wait_until="networkidle")
                expect(page.locator(".product-name")).to_have_text("SupaMerge")
                expect(page.get_by_role("combobox",name="研究状态",exact=True)).to_have_value("queued")
                page.get_by_role("button",name="返回档案库",exact=False).click()
                page.locator("#product-status").select_option("queued")
                expect(page.locator(".product-card")).to_have_count(1)
                page.locator("#product-reset").click()
                assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
                page.screenshot(path=str(args.screenshots/f"products-{width}.png"),full_page=True)
                page.get_by_role("button",name="今日要闻",exact=False).click()
                page.locator("#date").select_option("all")
                cards=page.locator("#brief-list .card")
                expect(cards.first).to_be_visible()
                expect(cards.first.locator(".detail-summary")).not_to_be_visible()
                expect(cards.first.locator(".card-main .card-summary")).to_have_count(0)
                cols=page.locator("#brief-list").evaluate("e => getComputedStyle(e).gridTemplateColumns.split(' ').length")
                assert cols==(2 if width>=1000 else 1), (width,cols)
                assert page.evaluate("document.documentElement.scrollWidth <= innerWidth"), "Horizontal overflow"
                assert page.locator("#content").evaluate("e => e.scrollWidth <= e.clientWidth + 1"), "Content overflow"
                page.screenshot(path=str(args.screenshots/f"gameintel-{width}.png"),full_page=True)
                # Mock external store CDNs only, exercise indexed records and fallback.
                for host in ("shared.fastly.steamstatic.com","shared.akamai.steamstatic.com","play-lh.googleusercontent.com","lh3.googleusercontent.com","img.itch.zone"):
                    page.route(f"https://{host}/**",lambda route: route.fulfill(status=200,content_type="image/svg+xml",body='<svg xmlns="http://www.w3.org/2000/svg" width="104" height="76"><rect width="104" height="76" fill="#456"/></svg>'))
                page.get_by_role("button",name="新游发现",exact=False).click()
                expect(page.locator(".cover-link")).to_have_count(len(data["media"]))
                if data["media"]:
                    cover=page.locator(".cover-link img").first
                    expect(cover).to_be_visible()
                    cover.evaluate("e => e.dispatchEvent(new Event('error'))")
                    expect(page.locator(".cover-link")).to_have_count(len(data["media"])-1)
                page.get_by_role("button",name="今日要闻",exact=False).click()
                expect(page.locator(".cover-link")).to_have_count(0)
                first_id=cards.first.get_attribute("data-id")
                cards.first.get_by_role("button",name="详情",exact=True).click()
                expect(page.locator(".card.is-open .card-detail").first).to_be_visible()
                expect(cards.first.locator(".detail-summary")).to_be_visible()
                cards.first.get_by_role("button",name="收起",exact=True).click()
                expect(cards.first.locator(".detail-summary")).not_to_be_visible()
                cards.first.get_by_role("button",name="收藏",exact=True).click()
                page.reload(wait_until="networkidle")
                page.get_by_role("button",name="研究收藏",exact=False).click()
                expect(page.locator("#brief-list .card")).to_have_count(1)
                assert page.locator("#brief-list .card").first.get_attribute("data-id")==first_id
                expect(page.locator("#brief-list .card").first).to_have_class("card is-read")
                page.get_by_role("button",name="取消收藏",exact=True).click()
                expect(page.locator("#empty")).to_be_visible()
                page.get_by_role("button",name="今日要闻",exact=False).click()
                page.locator("#search").fill("__no_match_12345__")
                expect(page.locator("#empty")).to_be_visible()
                page.locator("#search").fill("")
                page.get_by_role("button",name="休闲手游",exact=True).click()
                for text in page.locator("#brief-list .card-top").all_text_contents():
                    assert "休闲手游" in text
                page.locator("#sources-view").click()
                expect(page.locator("#heading")).to_contain_text("数据来源")
                page.get_by_role("button",name="品类榜",exact=False).click()
                expect(page.locator("#heading")).to_contain_text("品类榜")
                expect(page.locator(".research-table").first).to_be_visible()
                expect(page.locator("#brief-list")).to_contain_text("Merge Maestro")
                expect(page.locator("#coverage")).to_contain_text("没有金额")
                assert page.evaluate("document.documentElement.scrollWidth <= innerWidth"), "Research horizontal overflow"
                page.locator("#market-view").click()
                expect(page.locator("#heading")).to_contain_text("历史市场行情")
                assert not errors, errors
                page.close()
            browser.close()
    finally:
        server.shutdown()
        server.server_close()
    print("Browser smoke: desktop and mobile passed")

if __name__=="__main__":
    main()
