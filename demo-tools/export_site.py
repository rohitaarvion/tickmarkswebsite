"""Export the Tickmarks canvas pages to a plain static site (no runtime needed)."""
import re, shutil
from pathlib import Path
SRC = Path("/home/claude/tick/project"); OUT = Path("/home/claude/tickmarks-website")
SITE = OUT / "site"; A = SITE / "assets"
A.mkdir(parents=True, exist_ok=True)
PAGES = {"Main.dc.html": "index.html", "Pricing.dc.html": "pricing.html", "Firms.dc.html": "firms.html",
         "Contact.dc.html": "contact.html", "Terms.dc.html": "terms.html", "Privacy.dc.html": "privacy.html",
         "Refund.dc.html": "refund.html"}
A2 = Path("/home/claude/tick/assets2")
BLOBS = {
 "3acb83914b05155b793ff2fb864127dc": (A2 / "upload_list.jpg", "upload-list.jpg"),
 "1b94df91a1de9de8438dd91c6f1b1f1c": (A2 / "bill_photo.jpg", "bill-photo.jpg"),
 "aac02f42bbca25a89fe59989926642b0": (A2 / "entry_card.jpg", "entry-card.jpg"),
 "4fd9387be658c388b9d24318c3fd4b39": (A2 / "read_card.jpg", "read-card.jpg"),
 "79d44f98ce27424d542f2f6eae32ad6d": (A2 / "tally_sent.jpg", "tally-sent.jpg"),
 "3e2dc0eed36197e8d15cfce28b542031": (Path("/home/claude/tick/assets3/gstr2b.jpg"), "gstr2b.jpg"),
 "e6042fe4107b4e23da9d2b8f45c69f56": (A2 / "bank_lines.jpg", "bank-lines.jpg"),
 "ac1a70f0accf15375116f64953272be0": (A2 / "src_pdf.jpg", "sample-pdf-invoice.jpg"),
 "b45f709eacf2058da9fe207b6ff864d8": (A2 / "src_scan.jpg", "sample-scan.jpg"),
 "3db195164aae372fc3ff284066a326e3": (A2 / "src_photo.jpg", "sample-phone-photo.jpg"),
 "f0d496925fe64e5fb863273875f98ed0": (Path("/mnt/user-data/outputs/Tickmarks_demo_80s.mp4"), "tickmarks-demo.mp4"),
 "f723a69e0f799827d154f5819ad341e3": (Path("/home/claude/demo/short/poster.jpg"), "tickmarks-demo-poster.jpg"),
}
DESC = {
 "index.html": ("Tickmarks: bills into Tally for CA firms", "Upload bills, invoices and bank statements. Tickmarks drafts the entries in your client's Tally ledgers, checks GST, and posts after you approve."),
 "pricing.html": ("Pricing · Tickmarks", "One plan for the whole firm. Start free with 20 pages. Silver, Gold and Platinum plans, monthly or yearly."),
 "firms.html": ("For CA firms · Tickmarks", "Tickmarks for firms with staff and many clients: one review queue, approvals and setup help."),
 "contact.html": ("Contact · Tickmarks", "Talk to the Tickmarks team: sales@aarvion.ai, support@aarvion.ai, +91 73034 74258."),
 "terms.html": ("Terms of use · Tickmarks", "Terms of use for Tickmarks, a product of Aarvion AI."),
 "privacy.html": ("Privacy policy · Tickmarks", "How Tickmarks collects, uses and protects personal data."),
 "refund.html": ("Refund and cancellation policy · Tickmarks", "How to cancel a Tickmarks plan and how refunds are paid."),
}
FAVICON = '<link rel="icon" type="image/svg+xml" href="assets/favicon.svg">'
(A / "favicon.svg").write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 34 34"><rect width="34" height="34" rx="8" fill="#0B3D91"/><path d="M9 17.5l5.5 5.5L25 11.5" fill="none" stroke="#FFC233" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/></svg>')
for k, (src, name) in BLOBS.items(): shutil.copy(src, A / name)

PRICING_JS = r"""
<script>
(function(){
  var st={yearly:false,packs:3};
  var on='background: #0B3D91; color: #FFFFFF', off='background: transparent; color: #0B3D91';
  function vals(){var y=st.yearly,p=st.packs;return{
    monthlyStyle:y?off:on, yearlyStyle:y?on:off,
    billsPer:y?'a year':'a month', silverPrice:y?'9,999':'999', goldPrice:y?'24,999':'2,499', platPrice:y?'59,999':'5,999',
    silverPer:y?'a year, before GST · ₹833 a month':'a month, before GST', goldPer:y?'a year, before GST · ₹2,083 a month':'a month, before GST',
    platPer:y?'a year, before GST · ₹5,000 a month':'a month, before GST',
    silverBills:y?'4,800':'400', goldBills:y?'18,000':'1,500', platBills:y?'60,000':'5,000',
    silverExtra:'Need more? Add packs of 250 pages', goldExtra:'Need more? Add packs of 250 pages', platExtra:'Need more? Add packs of 250 pages',
    packs:String(p), packPages:(p*250).toLocaleString('en-IN'), packPrice:(p*300).toLocaleString('en-IN'),
    perShort:y?'a year':'a month', compareNote:y?'Paid yearly, before GST':'Paid monthly, before GST',
    silverX:'₹300 for 250 pages', goldX:'₹300 for 250 pages', platX:'₹300 for 250 pages',
    renewNote:y?'Yearly plans renew on the same date each year.':'Monthly plans renew on the same date every month.'}}
  var acts={pickMonthly:function(){st.yearly=false},pickYearly:function(){st.yearly=true},
    addPack:function(){st.packs=Math.min(st.packs+1,20)},removePack:function(){st.packs=Math.max(st.packs-1,1)}};
  function render(){var v=vals();
    document.querySelectorAll('[data-v]').forEach(function(e){e.textContent=v[e.getAttribute('data-v')]});
    document.querySelectorAll('[data-style]').forEach(function(e){e.setAttribute('style',e.getAttribute('data-base')+'; '+v[e.getAttribute('data-style')])});
    document.querySelectorAll('[data-act=pickMonthly]').forEach(function(e){e.setAttribute('aria-pressed',String(!st.yearly))});
    document.querySelectorAll('[data-act=pickYearly]').forEach(function(e){e.setAttribute('aria-pressed',String(st.yearly))});}
  document.querySelectorAll('[data-act]').forEach(function(e){e.addEventListener('click',function(){acts[e.getAttribute('data-act')]();render()})});
  render();
})();
</script>
"""

for src, dst in PAGES.items():
    s = (SRC / src).read_text()
    helmet = re.search(r"<helmet>(.*?)</helmet>", s, re.S).group(1).strip()
    body = re.search(r"</helmet>(.*?)</x-dc>", s, re.S).group(1).strip()
    title, desc = DESC[dst]
    for a, b in PAGES.items(): body = body.replace(a, b)
    body = body.replace('href="index.html#', 'href="index.html#')
    for k, (_, name) in BLOBS.items(): body = body.replace(f"/_blob/{k}", f"assets/{name}")
    assert "/_blob/" not in body and ".dc.html" not in body, dst
    if dst == "pricing.html":
        # attribute holes: style with {{x}} and onClick
        def style_hole(m):
            base = m.group(1).rstrip().rstrip(";")
            return f'style="{base}; {{{{{m.group(2)}}}}}"'
        body = re.sub(r'onClick="\{\{(\w+)\}\}"', r'type="button" data-act="\1"', body)
        body = re.sub(r'style="([^"]*?);\s*\{\{(\w+)\}\}"', lambda m: f'data-base="{m.group(1)}" data-style="{m.group(2)}" style="{m.group(1)}"', body)
        body = re.sub(r"\{\{(\w+)\}\}", r'<span data-v="\1"></span>', body)
        body += PRICING_JS
    assert "{{" not in body, dst
    page = f"""<!doctype html>
<html lang="en-IN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="website">
<meta property="og:image" content="assets/tickmarks-demo-poster.jpg">
{FAVICON}
{helmet}
<style>html{{scroll-behavior:smooth}}img,video{{max-width:100%}}</style>
</head>
<body>
{body}
</body>
</html>
"""
    (SITE / dst).write_text(page)
    print(dst, len(page))
