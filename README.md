# tickmarks.ai website

Marketing website for **Tickmarks**, a product of Aarvion AI: AI bookkeeping for Indian CA firms that turns bills, invoices and bank statements into entries in each client's Tally.

## What is here

| Folder | Contents |
|---|---|
| `site/` | The website as plain static HTML. No build step. Deploy this folder as it is. |
| `site/assets/` | Product screenshots, sample bill images, the 80-second demo video and its poster. |
| `media/` | Both demo videos: 80 seconds (website) and 2 minutes 30 seconds (sales calls). |
| `demo-tools/` | Scripts that built the sample month, the screenshots and the videos (see below). |

## Pages

| File | Page |
|---|---|
| `index.html` | Home, with the moving product flows and the demo video |
| `pricing.html` | Plans, monthly/yearly switch, page packs, comparison, FAQ |
| `firms.html` | For firms with staff, with a demo request form |
| `contact.html` | Contact form and contact details |
| `terms.html`, `privacy.html`, `refund.html` | Policies, **drafts for legal review** |

## Preview locally

```
cd site
python3 -m http.server 8080
# open http://localhost:8080
```

## Deploy

Any static host works (Vercel, Netlify, Cloudflare Pages, S3 + CloudFront). Set the publish directory to `site/`. Point `tickmarks.ai` at it.

## Before going live

1. **Start free** buttons on the Pricing page have no link yet: add the sign-up URL.
2. **Contact and demo forms** have no backend: connect them to a form service or an API endpoint.
3. **Policies** are drafts: text in [brackets] needs a decision (registered company name, where AI processing happens, grievance officer, refund timelines and others). Remove the "Draft for legal review" banner once approved.
4. **GSTIN** 06ABFCA1601C1ZI is a Haryana registration while the address shown is in Delhi; confirm which address to show beside it.
5. **The app** should be renamed from AccountingOS to Tickmarks, and `demo-tools/compliance_fix.diff` applied to `web/src/pages/Compliance.tsx`, so the live app matches the screenshots and videos.

## Sample data and screenshots

Every product screen on the site is a real screen from the app, run on a fictional client (Sharma Steel Traders Pvt Ltd, October 2026) with GST 2.0 rates. All figures were checked by script: each bill adds up, each entry balances, the GSTR-2B result and the bank statement balances reconcile.

`demo-tools/` (run from a checkout of the AccountingOS repo):

| Script | Purpose |
|---|---|
| `build_demo.py` | Builds the sample bills, GSTR-2B JSON, HDFC bank statement and expected values |
| `server.py` | Runs the real app with mock Tally, reading bills from the known sample values |
| `record.py` | Records the demo video from the running app (`python3 record.py OUTDIR PACE`) |
| `bed.py` | Generates the background music bed |
| `export_site.py` | Exports the design canvas pages to the static site in `site/` |
| `policies.py` | Generates the policy pages |
