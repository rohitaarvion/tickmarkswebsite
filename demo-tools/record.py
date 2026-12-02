"""Record the real app working through the demo month. Usage: python record.py OUTDIR PACE
PACE scales holds (1.0 = long cut, ~0.55 = short cut). Frames come from CDP screencast."""
import asyncio, base64, json, os, sys, subprocess, time
from pathlib import Path
from playwright.async_api import async_playwright

OUT = Path(sys.argv[1]); OUT.mkdir(parents=True, exist_ok=True)
PACE = float(sys.argv[2]) if len(sys.argv) > 2 else 1.0
BASE = "http://127.0.0.1:8000"
DOCS = Path("/tmp/demo/docs")
FILES = ["SSI-1188.pdf", "Prakash scan.pdf", "Skyline Oct bill.pdf", "WhatsApp Image 2026-10-09.jpg", "SSI-CN-052.pdf",
         "SST-0101.pdf", "SST-0102.pdf", "SST-CN-011.pdf", "Quote-077.pdf"]

INIT = r"""
(()=>{
const fix=()=>{const w=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);let n;
 while(n=w.nextNode()){let t=n.nodeValue;if(t.includes('AccountingOS')||t.includes('[AOS-')){t=t.split('AccountingOS').join('Tickmarks').replace(/\s*\[AOS-[0-9a-f]+\]/g,'');n.nodeValue=t;}}};
const boot=()=>{
 if(document.getElementById('demo-ov'))return;
 const st=document.createElement('style');st.textContent=`
 #demo-cur{position:fixed;left:0;top:0;width:26px;height:26px;z-index:2147483647;pointer-events:none;transition:transform .7s cubic-bezier(.4,0,.2,1);transform:translate(720px,450px)}
 #demo-cur.click::after{content:'';position:absolute;left:-14px;top:-14px;width:28px;height:28px;border-radius:50%;background:rgba(255,194,51,.55);animation:dc .45s ease-out}
 @keyframes dc{from{transform:scale(.3);opacity:1}to{transform:scale(1.6);opacity:0}}
 #demo-cap{position:fixed;left:50%;bottom:34px;transform:translateX(-50%);z-index:2147483646;pointer-events:none;background:#0A1B3D;color:#fff;font:700 24px/1.35 Inter,system-ui,sans-serif;padding:14px 26px;border-radius:14px;box-shadow:0 12px 30px rgba(0,0,0,.25);max-width:1100px;text-align:center;opacity:0;transition:opacity .35s}
 #demo-cap b{color:#FFC233}
 #demo-tag{position:fixed;right:18px;bottom:18px;z-index:2147483646;pointer-events:none;background:rgba(255,255,255,.92);color:#5B6B85;font:600 13px Inter,system-ui,sans-serif;padding:6px 10px;border-radius:8px;border:1px solid #D8E0EC}
 #demo-ov{position:fixed;inset:0;z-index:2147483645;background:#0B3D91;color:#fff;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:18px;font-family:Inter,system-ui,sans-serif;opacity:0;pointer-events:none;transition:opacity .45s}
 #demo-ov h1{margin:0;font-size:56px;font-weight:900;letter-spacing:-.02em;text-align:center;max-width:1100px;line-height:1.1}
 #demo-ov p{margin:0;font-size:24px;color:#D6E2F7;text-align:center;max-width:1000px}
 #demo-ov .logo{display:flex;align-items:center;gap:14px;font-size:40px;font-weight:800}`;
 document.head.appendChild(st);
 const ov=document.createElement('div');ov.id='demo-ov';document.body.appendChild(ov);
 const cap=document.createElement('div');cap.id='demo-cap';document.body.appendChild(cap);
 const tag=document.createElement('div');tag.id='demo-tag';tag.textContent='Real Tickmarks app · sample client and sample documents';document.body.appendChild(tag);
 const cur=document.createElement('div');cur.id='demo-cur';cur.innerHTML='<svg width="26" height="26" viewBox="0 0 26 26"><path d="M3 2l18 9.5-7.6 2.1L9.8 21z" fill="#0A1B3D" stroke="#fff" stroke-width="2" stroke-linejoin="round"/></svg>';document.body.appendChild(cur);
 const s=JSON.parse(sessionStorage.getItem('demo')||'{}');
 if(s.cap){cap.innerHTML=s.cap;cap.style.opacity=1}
 if(s.ov){ov.style.transition='none';ov.innerHTML=s.ov;ov.style.opacity=1;cur.style.opacity=0;requestAnimationFrame(()=>ov.style.transition='')}
 if(s.x!==undefined){cur.style.transition='none';cur.style.transform=`translate(${s.x}px,${s.y}px)`;requestAnimationFrame(()=>cur.style.transition='')}
 new MutationObserver(fix).observe(document.body,{subtree:true,childList:true,characterData:true});fix();
};
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',boot);else boot();
window.__demo={
 cap:(h)=>{const c=document.getElementById('demo-cap');const s=JSON.parse(sessionStorage.getItem('demo')||'{}');s.cap=h;sessionStorage.setItem('demo',JSON.stringify(s));
   if(!h){c.style.opacity=0;return}c.style.opacity=0;setTimeout(()=>{c.innerHTML=h;c.style.opacity=1},200)},
 move:(x,y)=>{const c=document.getElementById('demo-cur');c.style.transform=`translate(${x}px,${y}px)`;const s=JSON.parse(sessionStorage.getItem('demo')||'{}');s.x=x;s.y=y;sessionStorage.setItem('demo',JSON.stringify(s))},
 click:()=>{const c=document.getElementById('demo-cur');c.classList.remove('click');void c.offsetWidth;c.classList.add('click')},
 ov:(html)=>{const o=document.getElementById('demo-ov');const c=document.getElementById('demo-cur');const s=JSON.parse(sessionStorage.getItem('demo')||'{}');s.ov=html||'';sessionStorage.setItem('demo',JSON.stringify(s));if(html){o.innerHTML=html;o.style.opacity=1;c.style.opacity=0}else{o.style.opacity=0;c.style.opacity=1}},
};
})();
"""
LOGO = '<img width="54" height="54" alt="" src="data:image/svg+xml;charset=utf-8,%3Csvg%20xmlns%3D%22http%3A//www.w3.org/2000/svg%22%20width%3D%2254%22%20height%3D%2254%22%20viewBox%3D%220%200%2034%2034%22%3E%3Crect%20width%3D%2234%22%20height%3D%2234%22%20rx%3D%228%22%20fill%3D%22%23FFFFFF%22/%3E%3Cpath%20d%3D%22M9%2017.5l5.5%205.5L25%2011.5%22%20fill%3D%22none%22%20stroke%3D%22%230B3D91%22%20stroke-width%3D%223.5%22%20stroke-linecap%3D%22round%22%20stroke-linejoin%3D%22round%22/%3E%3C/svg%3E">'

def api(method, path, json=None):
    import urllib.request, json as J
    data = J.dumps(json).encode() if json is not None else None
    req = urllib.request.Request(BASE + path, data=data, method=method, headers={"content-type": "application/json"})
    with urllib.request.urlopen(req, timeout=60) as r: return J.loads(r.read() or b"null")

async def main():
    frames = []
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        ctx = await b.new_context(viewport={"width": 1440, "height": 900}, device_scale_factor=4/3)
        await ctx.add_init_script(INIT)
        pg = await ctx.new_page()
        cdp = await ctx.new_cdp_session(pg)
        async def on_frame(ev):
            frames.append((ev["metadata"]["timestamp"], ev["data"]))
            try: await cdp.send("Page.screencastFrameAck", {"sessionId": ev["sessionId"]})
            except Exception: pass
        cdp.on("Page.screencastFrame", lambda ev: asyncio.ensure_future(on_frame(ev)))
        async def hold(s): await pg.wait_for_timeout(int(s * 1000 * PACE))
        async def cap(h): await pg.evaluate("h=>window.__demo.cap(h)", h)
        async def ov(h): await pg.evaluate("h=>window.__demo.ov(h)", h)
        async def point(loc, click=True):
            await loc.scroll_into_view_if_needed(); bb = await loc.bounding_box()
            x, y = bb["x"] + bb["width"] / 2, bb["y"] + bb["height"] / 2
            await pg.evaluate("([x,y])=>window.__demo.move(x,y)", [x, y]); await pg.wait_for_timeout(750)
            if click:
                await pg.evaluate("window.__demo.click()"); await pg.wait_for_timeout(150); await loc.click()
        async def scroll(dy, steps=12):
            for _ in range(steps):
                await pg.mouse.wheel(0, dy / steps); await pg.wait_for_timeout(40)

        await pg.goto(BASE + "/c/1/upload"); await pg.wait_for_timeout(1500)
        await ov(f'<div class="logo">{LOGO}Tickmarks</div><h1>From a month of bills to entries in Tally</h1><p>A real run of the app on a sample client: Sharma Steel Traders, October 2026</p>')
        await pg.wait_for_timeout(700)
        for s in await pg.query_selector_all("select"):
            if "2026-10" in await s.evaluate("s=>[...s.options].map(o=>o.value)"): await s.select_option("2026-10")
        await pg.wait_for_timeout(600)
        await cdp.send("Page.startScreencast", {"format": "jpeg", "quality": 88, "maxWidth": 1920, "maxHeight": 1200, "everyNthFrame": 1})
        await hold(3.2); await ov(""); await pg.wait_for_timeout(500)
        # --- 1 upload
        await cap("<b>1.</b> Drop in the month's bills: PDFs, scans and phone photos")
        await hold(1.5)
        await point(pg.get_by_role("button", name="Choose files"), click=False)
        await pg.evaluate("window.__demo.click()")
        await pg.set_input_files('input[type=file]', [str(DOCS / f) for f in FILES])
        await hold(2.0)
        await scroll(560); await hold(1.5)
        await cap("Each document is read and sorted: purchase, sale, expense, credit note. A quotation is set aside.")
        await hold(4.0)
        # --- off camera: other purchases resolved and approved first (keeps voucher numbering)
        await cap("")
        await ov('<h1>Most bills are ready to approve</h1><p>New suppliers and ledgers are confirmed once. Here is one bill in detail.</p>')
        props = api("GET", "/api/ledger-proposals")
        for pp in props:
            if "Kapoor" not in __import__("json").dumps(pp): api("POST", f"/api/ledger-proposals/{pp['id']}/approve", json={})
        for d, l in {1: "Purchases", 3: "Telephone & Internet", 5: "Purchases", 6: "Sales", 7: "Sales", 8: "Sales Returns"}.items():
            api("POST", f"/api/documents/{d}/choose", json={"main_ledger": l})
        for d in (1, 2, 3): api("POST", f"/api/documents/{d}/approve", json={})
        await hold(3.0)
        for _ in range(30):
            if all((api("GET", f"/api/documents/{d}").get("posting") or {}).get("status") == "posted_verified" for d in (1, 2, 3)): break
            await pg.wait_for_timeout(1000)
        await pg.goto(BASE + "/c/1/review/4"); await pg.wait_for_timeout(1500)
        await ov(""); await pg.wait_for_timeout(400)
        # --- 2 review Kapoor
        await cap("<b>2.</b> A phone photo of a bill, with the entry drafted next to it")
        await hold(3.5)
        await cap("New supplier: <b>Kapoor Stationers</b> is not in this client's Tally yet")
        add = pg.get_by_role("button", name="Add as new supplier")
        if not await add.count(): add = pg.get_by_role("button", name="Add new ledger")
        await point(add.first); await hold(1.2)
        await cap("Its details are filled in from the bill. It is added to Tally once.")
        await hold(3.5)
        await point(pg.locator(".drawer button", has_text="Add as new supplier").first); await hold(1.8)
        sel = pg.get_by_label("Book this under").first
        await cap("Choose where it is booked: <b>Printing &amp; Stationery</b>")
        await point(sel, click=False); await pg.evaluate("window.__demo.click()")
        await sel.select_option("Printing & Stationery"); await hold(2.5)
        entry = pg.get_by_text("The Tally entry").first
        await entry.scroll_into_view_if_needed(); await scroll(200); await hold(0.5)
        await cap("Debits and credits in the client's own ledgers. GST split into CGST and SGST. Balanced.")
        await hold(4.0)
        await cap("<b>Approve.</b> Nothing goes to Tally before this.")
        ap = pg.get_by_role("button", name="Approve").last
        await point(ap); await hold(1.2)
        if "/review/4" not in pg.url:
            await pg.goto(BASE + "/c/1/review/4"); await pg.wait_for_timeout(900)
        vno = ""
        for _ in range(60):
            post = api("GET", "/api/documents/4").get("posting") or {}
            if post.get("status") == "posted_verified": vno = str(post.get("voucher_number")); break
            await pg.wait_for_timeout(500)
        await pg.reload(); await pg.wait_for_timeout(1200)
        await pg.evaluate("window.scrollTo({top:0})")
        assert vno, "not posted"
        await cap(f"Posted to Tally, then read back to confirm it landed: <b>voucher no. {vno}</b>")
        await hold(4.0)
        # --- off camera: approve the rest
        for d in (5, 6, 7, 8): api("POST", f"/api/documents/{d}/approve", json={})
        # --- 3 send to Tally
        await cap(""); await point(pg.get_by_role("link", name="Send to Tally").first)
        await cap("<b>3.</b> Every approved entry goes into Tally once, with its voucher number")
        await hold(1.0)
        for _ in range(40):
            txt = await pg.inner_text("body")
            if txt.count("In Tally · no.") >= 8: break
            await pg.wait_for_timeout(700)
        await hold(4.0)
        # --- 4 GSTR-2B
        await cap(""); await point(pg.get_by_role("link", name="Compliance").first); await hold(1.2)
        await cap("<b>4.</b> Upload GSTR-2B from the GST portal")
        await point(pg.get_by_role("button", name="Upload GSTR-2B JSON"), click=False); await pg.evaluate("window.__demo.click()")
        await pg.set_input_files('input[type=file][accept=".json"]', "/tmp/demo/gstr2b_102026.json")
        await hold(2.5)
        await cap("Matched against the books: what to claim, what to hold, what to chase before 3B")
        await hold(3.5)
        row = pg.get_by_text("2B shows ₹180.00").first
        if await row.count():
            await point(row, click=False)
            await cap("Prakash reported ₹180 less tax than the bill: claim the lower amount and ask them to correct it")
            await hold(5.0)
        # --- 5 bank
        await cap(""); await ov('<h1>Bank statements</h1><p>Excel, CSV or PDF from net banking</p>'); await pg.wait_for_timeout(500)
        await pg.get_by_role("link", name="Add documents").first.click(); await pg.wait_for_timeout(700)
        for s_ in await pg.query_selector_all("select"):
            if "2026-10" in await s_.evaluate("s=>[...s.options].map(o=>o.value)"): await s_.select_option("2026-10")
        await hold(1.6); await ov(""); await pg.wait_for_timeout(450)
        await cap("<b>5.</b> Bank statements too: Excel, CSV or PDF from net banking")
        await point(pg.get_by_role("radio", name="Bank statement")); await hold(0.8)
        for s_ in await pg.query_selector_all("select"):
            if "2026-10" in await s_.evaluate("s=>[...s.options].map(o=>o.value)"): await s_.select_option("2026-10")
        await pg.wait_for_timeout(600)
        await point(pg.get_by_role("button", name="Choose files"), click=False); await pg.evaluate("window.__demo.click()")
        await pg.set_input_files('input[type=file]', "/tmp/demo/HDFC Oct 2026.xlsx")
        await hold(2.5)
        chk = pg.get_by_role("button", name="Check bank lines")
        if not await chk.count(): chk = pg.get_by_role("link", name="Check bank lines")
        await point(chk.first); await hold(1.5)
        await point(pg.get_by_role("tab", name="All").first); await hold(0.8)
        await cap("Each line gets a ledger and settles its bill. Lines it is unsure about wait for you.")
        await scroll(700); await hold(3.5); await scroll(-700); await hold(0.6)
        await point(pg.get_by_role("button", name="Approve 7 ready lines").first); await hold(2.5)
        await cap("Seven lines approved in one click. Two wait for you to choose a ledger.")
        await hold(3.5)
        await cap("")
        # --- end
        await ov(f'<div class="logo">{LOGO}Tickmarks</div><h1>Start free with 20 pages</h1><p>tickmarks.ai · A product of Aarvion AI</p>')
        await hold(4.0)
        await cdp.send("Page.stopScreencast")
        await b.close()
    # write frames
    fd = OUT / "frames"; fd.mkdir(exist_ok=True)
    for f in fd.glob("*.jpg"): f.unlink()
    lines = []
    for i, (ts, data) in enumerate(frames):
        (fd / f"{i:05d}.jpg").write_bytes(base64.b64decode(data))
    for i in range(len(frames)):
        dur = (frames[i + 1][0] - frames[i][0]) if i + 1 < len(frames) else 1.0
        lines += [f"file 'frames/{i:05d}.jpg'", f"duration {max(dur, 0.001):.4f}"]
    lines.append(f"file 'frames/{len(frames)-1:05d}.jpg'")
    (OUT / "list.txt").write_text("\n".join(lines))
    print("frames", len(frames), "seconds", round(frames[-1][0] - frames[0][0] + 1, 1))

asyncio.run(main())
