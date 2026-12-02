"""Real AccountingOS app + mock Tally, fed by the demo month. For screenshots only."""
import os, sys
from pathlib import Path
from decimal import Decimal as D
REPO = Path("/home/claude/aos")
sys.path.insert(0, str(REPO / "src")); sys.path.insert(0, "/home/claude/demo"); sys.path.insert(0, str(REPO / "scripts"))
os.environ.setdefault("AOS_CLASSIFIER", "history")
import uvicorn
import build_demo as bd
from accountingos.models import ExtractedInvoice, LineItem, DocType
from accountingos.tally.mock_server import MockTally, serve
from accountingos.web.api import create_app
from accountingos.web.db import make_engine, make_sessionmaker, Document

DATA = Path("/tmp/aosdemo2"); DATA.mkdir(exist_ok=True)
db = DATA / "aos.db"
if db.exists(): db.unlink()
sessions = make_sessionmaker(make_engine(f"sqlite:///{db}"))

def to_inv(doc):
    a = doc.amounts(); sale = doc.seller is bd.CLIENT
    if doc.title == "QUOTATION": t = DocType.NOT_BOOKABLE
    elif doc.title == "CREDIT NOTE": t = DocType.CREDIT_NOTE
    elif sale: t = DocType.SALES_INVOICE
    elif doc.seller in (bd.SKYLINE, bd.KAPOOR): t = DocType.EXPENSE_BILL
    else: t = DocType.PURCHASE_INVOICE
    return ExtractedInvoice(
        doc_type=t, supplier_name=doc.seller.name, supplier_gstin=doc.seller.gstin, supplier_address=doc.seller.address or None,
        buyer_name=doc.buyer.name, buyer_gstin=doc.buyer.gstin, buyer_address=doc.buyer.address or None,
        invoice_number=doc.number, invoice_date=doc.on,
        place_of_supply_state_code=doc.buyer.state if sale else bd.CLIENT.state,
        line_items=[LineItem(description=l.desc, hsn_sac=l.hsn, quantity=l.qty, unit=l.unit, rate=l.rate,
                             taxable_value=l.taxable, gst_rate=l.gst) for l in doc.lines],
        taxable_value=a["taxable"], cgst=a["cgst"], sgst=a["sgst"], igst=a["igst"], other_charges=D(0),
        round_off=a["round_off"], total=a["total"], original_invoice_number=doc.original,
        supplier_state_code=doc.seller.state)

class Scripted:
    def extract(self, doc):
        with sessions() as s:
            d = s.query(Document).filter(Document.sha256 == doc.sha256).first()
        return to_inv(bd.DOCS[d.filename]), type("R", (), {"usage": {}, "model": "scripted"})()

mock = MockTally()
mock.add_company("Sharma Steel Traders", {})
for f in sorted(Path("/tmp/demo/tally").glob("*.xml")):
    mock.handle(f.read_bytes())
serve(mock, port=9000)
app = create_app(session_factory=sessions, extractor_factory=Scripted, upload_dir=DATA / "uploads",
                 static_dir=REPO / "web/dist", run_inline=True)
uvicorn.run(app, host="127.0.0.1", port=8000, log_level="warning")
