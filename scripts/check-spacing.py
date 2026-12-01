#!/usr/bin/env python3
"""Spacing contract for the landing page. Run before merging any index.html change:
    python3 scripts/check-spacing.py [url]   (default: serves this folder locally)
Fails when, at 390 px or 1280 px: the page scrolls sideways, the footer sits closer
than 48 px to the content above it, or two stacked blocks (other than a heading and
its own text) are closer than 12 px."""
import functools, http.server, os, sys, threading
from playwright.sync_api import sync_playwright

JS = """()=>{const bad=[];const ok=t=>['svg','path','circle','rect','span','strong','a','code','br','script'].includes(t);
for(const e of document.querySelectorAll('main *')){const s=getComputedStyle(e);if(s.display==='inline'||ok(e.tagName.toLowerCase())||!e.offsetHeight)continue;
 const n=e.nextElementSibling;if(!n||n.tagName==='SCRIPT'||!n.offsetHeight)continue;
 if(/^H[1-6]$/.test(e.tagName))continue;
 const a=e.getBoundingClientRect(),b=n.getBoundingClientRect();const g=b.top-a.bottom;
 if(g>=-1&&g<12&&Math.abs(b.left-a.left)<400)bad.push(`${Math.round(g)}px ${e.tagName}.${e.className} -> ${n.tagName}.${n.className}`);}
const f=document.querySelector('footer');if(f){const g=f.getBoundingClientRect().top-f.previousElementSibling.getBoundingClientRect().bottom;if(g<48)bad.push(`footer gap ${Math.round(g)}px`);}
if(document.documentElement.scrollWidth>innerWidth)bad.push('horizontal scroll');return bad;}"""

def main():
    url = sys.argv[1] if len(sys.argv) > 1 else None
    srv = None
    if not url:
        root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        class Quiet(http.server.SimpleHTTPRequestHandler):
            def log_message(self, *a): pass
        h = functools.partial(Quiet, directory=root)
        srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), h)
        threading.Thread(target=srv.serve_forever, daemon=True).start()
        url = f"http://127.0.0.1:{srv.server_address[1]}/"
    fails = []
    with sync_playwright() as pw:
        b = pw.chromium.launch()
        for w in (390, 1280):
            p = b.new_page(viewport={"width": w, "height": 900}); p.goto(url); p.wait_for_timeout(500)
            fails += [f"{w}px: {m}" for m in p.evaluate(JS)]
        b.close()
    if srv: srv.shutdown()
    print("\n".join(fails) or "spacing OK at 390 and 1280")
    sys.exit(1 if fails else 0)

main()
