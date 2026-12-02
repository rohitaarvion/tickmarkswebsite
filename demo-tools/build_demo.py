"""Build a fully consistent demo month for website screenshots.
Run from the repo: uv run --with reportlab --with openpyxl python /home/claude/demo/build_demo.py
All parties fictional. GST 2.0 rates only (18%). Every figure computed with Decimal."""
import json, random, sys
from datetime import date
from decimal import Decimal as D, ROUND_HALF_UP
from pathlib import Path

REPO = Path("/home/claude/aos")
sys.path.insert(0, str(REPO / "scripts")); sys.path.insert(0, str(REPO / "src"))
import make_samples as ms
from make_samples import Party, Line, Doc, gstin, render_pdf, as_scan, as_photo, inr

random.seed(7)
_rr = random.randint
ms.random.randint = lambda a, b: _rr(10**9, 10**10 - 1)  # HDFC a/c: 5020 + 10 digits = 14 digits
OUT = Path("/tmp/demo"); (OUT / "docs").mkdir(parents=True, exist_ok=True); (OUT / "tally").mkdir(exist_ok=True)
P2 = D("0.01")

CLIENT = Party("Sharma Steel Traders Pvt Ltd", "B-14, Okhla Industrial Area Phase II, New Delhi 110020", gstin("07", "AAPCS4821K"), "07")
RAJ = Party("Rajdhani Fabricators", "45, Wazirpur Industrial Area, Delhi 110052", gstin("07", "AAFFR2290L"), "07")
KA = Party("Karnataka Fab Works Pvt Ltd", "12, Peenya 2nd Stage, Bengaluru 560058", gstin("29", "AABCK4321M"), "29")
SHIVA = Party("Shiva Steel Industries Pvt Ltd", "Sector 24, Faridabad, Haryana 121005", gstin("06", "AADCS5521P"), "06")
PRAKASH = Party("Prakash Hardware & Tools", "Chawri Bazar, Delhi 110006", gstin("07", "AAGFP3318Q"), "07")
SKYLINE = Party("Skyline Telecom Services Pvt Ltd", "Nehru Place, New Delhi 110019", gstin("07", "AAECS9012R"), "07")
KAPOOR = Party("Kapoor Stationers", "Shop 3, Kalkaji Market, New Delhi 110019", gstin("07", "AQPPK4410H"), "07")
BHARAT = Party("Bharat Steel Rolling Mills Pvt Ltd", "Focal Point, Ludhiana, Punjab 141010", gstin("03", "AABCB2291N"), "03")
MEHRA = Party("Mehra Engineering Works Pvt Ltd", "Plot 9, Narela Industrial Estate, Delhi 110040", gstin("07", "AABCM7713N"), "07")
ms.CLIENT = CLIENT  # render uses doc parties only

E = D(18)
DOCS = {
 "SSI-1188.pdf": Doc("SSI-1188.pdf", "TAX INVOICE", "SSI/2627/1188", date(2026, 10, 3), SHIVA, CLIENT,
    [Line("HR Coil 2mm", "7208", D("2.500"), "MT", D("54500.00"), E),
     Line("HR Plate 6mm", "7208", D("1.120"), "MT", D("56250.00"), E)]),
 "Prakash scan.pdf": Doc("Prakash scan.pdf", "TAX INVOICE", "PHT/1057", date(2026, 10, 6), PRAKASH, CLIENT,
    [Line("Hex Bolt M12 x 50 (box of 100)", "7318", D(20), "Box", D("640.00"), E),
     Line("Plain Washer M12 (box of 100)", "7318", D(20), "Box", D("110.00"), E)], style="scan"),
 "Skyline Oct bill.pdf": Doc("Skyline Oct bill.pdf", "TAX INVOICE", "SKY/DL/2610/448812", date(2026, 10, 1), SKYLINE, CLIENT,
    [Line("Leased line 50 Mbps - Oct 2026", "998422", D(1), "Month", D("4999.00"), E),
     Line("Static IP charges - Oct 2026", "998422", D(1), "Month", D("300.00"), E)]),
 "WhatsApp Image 2026-10-09.jpg": Doc("WhatsApp Image 2026-10-09.jpg", "TAX INVOICE", "KS-2231", date(2026, 10, 9), KAPOOR, CLIENT,
    [Line("A4 Copier Paper 75gsm (ream)", "4802", D(10), "Ream", D("285.00"), E),
     Line("Ball Pens (pack of 10)", "9608", D(5), "Pack", D("120.00"), E)], style="photo"),
 "SSI-CN-052.pdf": Doc("SSI-CN-052.pdf", "CREDIT NOTE", "SSI/CN/2627/052", date(2026, 10, 20), SHIVA, CLIENT,
    [Line("HR Plate 6mm - returned, short length", "7208", D("0.120"), "MT", D("56250.00"), E)], original="SSI/2627/1188"),
 "SST-0101.pdf": Doc("SST-0101.pdf", "TAX INVOICE", "SST/26-27/0101", date(2026, 10, 5), CLIENT, RAJ,
    [Line("MS Sheet 2mm (1250x2500)", "7208", D(40), "Nos", D("2150.00"), E)]),
 "SST-0102.pdf": Doc("SST-0102.pdf", "TAX INVOICE", "SST/26-27/0102", date(2026, 10, 8), CLIENT, KA,
    [Line("MS Angle 50x50x5", "7216", D(120), "Kg", D("68.50"), E),
     Line("MS Flat 40x6", "7211", D(85), "Kg", D("71.25"), E),
     Line("GI Pipe 1 inch Class B", "7306", D(24), "Nos", D("1180.00"), E),
     Line("Freight & forwarding", "996511", D(1), "Trip", D("1500.00"), E)]),
 "SST-CN-011.pdf": Doc("SST-CN-011.pdf", "CREDIT NOTE", "SST/CN/26-27/011", date(2026, 10, 12), CLIENT, KA,
    [Line("GI Pipe 1 inch Class B - returned (damaged)", "7306", D(4), "Nos", D("1180.00"), E)], original="SST/26-27/0102"),
 "Quote-077.pdf": Doc("Quote-077.pdf", "QUOTATION", "SST/Q/26-27/077", date(2026, 10, 28), CLIENT, MEHRA,
    [Line("SS 304 Sheet 1.5mm", "7219", D(25), "Nos", D("6850.00"), E)]),
}
BHARAT_BILL = Doc("x", "TAX INVOICE", "BSRM/26-27/2291", date(2026, 10, 27), BHARAT, CLIENT,
    [Line("MS Billet 100x100", "7207", D("3.300"), "MT", D("54600.00"), E)])

exp = {"client": {"name": CLIENT.name, "gstin": CLIENT.gstin}, "docs": {}}
for f, d in DOCS.items():
    pdf = render_pdf(d)
    data = as_scan(pdf) if d.style == "scan" else as_photo(pdf) if d.style == "photo" else pdf
    (OUT / "docs" / f).write_bytes(data)
    a = d.amounts()
    exp["docs"][f] = {"number": d.number, "date": d.on.isoformat(), "seller": d.seller.name, "buyer": d.buyer.name,
                      **{k: str(v) for k, v in a.items()}, "lines": [[l.desc, str(l.taxable), str(l.gst)] for l in d.lines]}
    assert a["freight"] == 0
    # independent recompute
    tx = sum((l.qty * l.rate).quantize(P2, ROUND_HALF_UP) for l in d.lines)
    assert tx == a["taxable"], f
    assert a["taxable"] + a["cgst"] + a["sgst"] + a["igst"] + a["round_off"] == a["total"], f
    assert abs(a["round_off"]) < D("0.5") or a["round_off"] == D("0.50"), f

def amt(f): return {k: D(v) for k, v in exp["docs"][f].items() if k in ("taxable", "cgst", "sgst", "igst", "total")}

# ---------------- GSTR-2B (Oct 2026) for the client
def b2b(party, num, dt, txv, igst=D(0), cgst=D(0), sgst=D(0), val=None):
    return party, {"inum": num, "dt": dt.strftime("%d-%m-%Y"), "val": float(val), "rev": "N", "itcavl": "Y",
                   "items": [{"txval": float(txv), "igst": float(igst), "cgst": float(cgst), "sgst": float(sgst), "cess": 0}]}
s, p, k = amt("SSI-1188.pdf"), amt("Prakash scan.pdf"), amt("Skyline Oct bill.pdf")
cn = amt("SSI-CN-052.pdf")
# Prakash under-reported on the portal: taxable 14,000 instead of 15,000
pr_tx = D("14000.00"); pr_half = (pr_tx * D(9) / 100).quantize(P2)
bh = BHARAT_BILL.amounts()
entries = [
    b2b(SHIVA, "SSI/2627/1188", date(2026, 10, 3), s["taxable"], igst=s["igst"], val=s["total"]),
    b2b(PRAKASH, "PHT/1057", date(2026, 10, 6), pr_tx, cgst=pr_half, sgst=pr_half, val=pr_tx + 2 * pr_half),
    b2b(SKYLINE, "SKY/DL/2610/448812", date(2026, 10, 1), k["taxable"], cgst=k["cgst"], sgst=k["sgst"], val=k["total"]),
    b2b(BHARAT, "BSRM/26-27/2291", date(2026, 10, 27), bh["taxable"], igst=bh["igst"], val=bh["total"]),
]
b2blist = []
for party, inv in entries:
    b2blist.append({"ctin": party.gstin, "trdnm": party.name, "inv": [inv]})
cdnr = [{"ctin": SHIVA.gstin, "trdnm": SHIVA.name, "nt": [{"ntnum": "SSI/CN/2627/052", "dt": "20-10-2026", "typ": "C",
        "val": float(cn["total"]), "rev": "N", "itcavl": "Y",
        "items": [{"txval": float(cn["taxable"]), "igst": float(cn["igst"]), "cgst": 0, "sgst": 0, "cess": 0}]}]}]
g2b = {"data": {"rtnprd": "102026", "gstin": CLIENT.gstin, "docdata": {"b2b": b2blist, "cdnr": cdnr}}}
(OUT / "gstr2b_102026.json").write_text(json.dumps(g2b, indent=1))
itc_in_2b = s["igst"] + 2 * pr_half + k["cgst"] + k["sgst"] + bh["igst"] - cn["igst"]
kap = amt("WhatsApp Image 2026-10-09.jpg")
exp["gstr2b"] = {"documents_in_2b": 5, "matched": 3, "mismatch": 1, "missing_in_books": 1, "not_in_2b": 1,
                 "itc_in_2b": str(itc_in_2b), "itc_at_risk": str(kap["cgst"] + kap["sgst"]),
                 "prakash_diff_tax": str(2 * pr_half - (p["cgst"] + p["sgst"])),
                 "bharat": {"taxable": str(bh["taxable"]), "igst": str(bh["igst"]), "total": str(bh["total"])}}

# ---------------- Bank statement (HDFC format)
ka_net = amt("SST-0102.pdf")["total"] - amt("SST-CN-011.pdf")["total"]
opening = D("450000.00")
rows = [
 ("01/10/26", "ATW-512345XXXXXX4521-S1ACDL02-OKHLA NEW DELHI", "0000000000004521", D("20000.00"), None),
 ("05/10/26", "ACH D- TP ACH BAJAJFINANCE-P400PCS12345678", "0000000000000000", D("12450.00"), None),
 ("07/10/26", "UPI-RAJDHANI FABRICATORS-rajdhanifab@okicici-ICIC0000456-628007000202-SST 0101", "0000628007000202", None, amt("SST-0101.pdf")["total"]),
 ("10/10/26", "NEFT DR-PUNB0123400-PRAKASH HARDWARE AND TOOLS-NETBANK-N283262614512345-PHT 1057", "N283262614512345", p["total"], None),
 ("11/10/26", "UPI-KAPOOR STATIONERS-kapoorstationers@okhdfcbank-HDFC0001234-628411000101-KS 2231", "0000628411000101", kap["total"], None),
 ("12/10/26", "UPI-SKYLINE TELECOM SERVICES-skyline.pay@okaxis-UTIB0000789-628512003103-OCT LEASED LINE", "0000628512003103", k["total"], None),
 ("15/10/26", "NEFT CR-KKBK0000958-KARNATAKA FAB WORKS PVT LTD-SHARMA STEEL TRADERS-KKBKN52026101500045", "KKBKN52026101500045", None, ka_net),
 ("22/10/26", "NEFT DR-SBIN0001234-SHIVA STEEL INDUSTRIES-NETBANK-N295262614567890-SSI 1188 LESS CN 052", "N295262614567890", s["total"] - cn["total"], None),
 ("31/10/26", "CREDIT INTEREST CAPITALISED", "0000000000000000", None, D("1284.00")),
]
import openpyxl
wb = openpyxl.Workbook(); ws = wb.active
ws.append(["HDFC BANK Ltd."]); ws.append([f"M/S. {CLIENT.name.upper()}", None, None, None, "Account No :", "50200012344521"])
ws.append(["B-14, OKHLA INDUSTRIAL AREA PHASE II", None, None, None, "IFSC :", "HDFC0001234"])
ws.append(["NEW DELHI 110020", None, None, None, "Branch :", "OKHLA PHASE II"])
ws.append(["Statement From : 01/10/2026 To : 31/10/2026"]); ws.append(["Opening Balance", None, None, None, None, None, inr(opening)])
ws.append([]); ws.append(["Date", "Narration", "Chq./Ref.No.", "Value Dt", "Withdrawal Amt.", "Deposit Amt.", "Closing Balance"])
ws.append(["********"] * 7)
bal = opening; dr = cr = D(0); ndr = ncr = 0; bank_exp = []
for d_, n, r, w, dep in rows:
    if w: bal -= w; dr += w; ndr += 1
    if dep: bal += dep; cr += dep; ncr += 1
    ws.append([d_, n, r, d_, inr(w) if w else None, inr(dep) if dep else None, inr(bal)])
    bank_exp.append({"date": d_, "out": str(w) if w else None, "in": str(dep) if dep else None, "balance": str(bal)})
ws.append([]); ws.append(["STATEMENT SUMMARY :-"]); ws.append(["Opening Balance", "Dr Count", "Cr Count", "Debits", "Credits", "Closing Bal"])
ws.append([inr(opening), ndr, ncr, inr(dr), inr(cr), inr(bal)])
assert opening - dr + cr == bal and bal > 0
wb.save(OUT / "HDFC Oct 2026.xlsx")
exp["bank"] = {"opening": str(opening), "closing": str(bal), "debits": str(dr), "credits": str(cr), "lines": bank_exp}

# ---------------- Tally masters for the mock: rename company and parties, fix GSTINs
old = {"AOS Test Traders": "Sharma Steel Traders", "AOS Test Customer KA": "Karnataka Fab Works Pvt Ltd",
       "07AAPCA4821K1ZF": CLIENT.gstin, "29AABCK4321M1ZE": KA.gstin}
from make_samples import RAJ as oRAJ, PRAKASH as oPR, MEHRA as oME, SKYLINE as oSK, KAPOOR as oKP, SHIVA as oSH
old[oPR.gstin] = PRAKASH.gstin
for src in sorted((REPO / "samples/test-pack/A_traders/tally").glob("*.xml")):
    t = src.read_text(encoding="utf-8", errors="ignore")
    for a_, b_ in old.items(): t = t.replace(a_, b_)
    if src.name.startswith("02_"): t = t.replace("20261001", "20260915")  # history bill sits in September
    (OUT / "tally" / src.name).write_text(t, encoding="utf-8")
(OUT / "expected.json").write_text(json.dumps(exp, indent=1))
print(json.dumps({f: (v["taxable"], v["cgst"], v["sgst"], v["igst"], v["round_off"], v["total"]) for f, v in exp["docs"].items()}, indent=0))
print(json.dumps(exp["gstr2b"], indent=0)); print(exp["bank"]["opening"], exp["bank"]["closing"])
