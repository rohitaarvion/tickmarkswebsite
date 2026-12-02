import re, html
P='/home/claude/tick/project/'
main=open(P+'Contact.dc.html').read()
header=re.search(r'<header .*?</header>',main,re.S).group(0)
footer=re.search(r'<footer .*?</footer>',main,re.S).group(0)
header=header.replace(' style="text-decoration: none; color: #0A1B3D; font-weight: 700" aria-current="page">Contact',' style="text-decoration: none; color: #33435C; font-weight: 500">Contact')
ENTITY='[Aarvion AI Private Limited]'
ADDR='J-10, Green Park Main, New Delhi 110016, India'
def esc(t):
    t=html.escape(t,quote=False)
    t=re.sub(r'\[([^\]]+)\]',r'<mark style="background: #FDF1DA; color: #7A4E00; padding: 0 3px; border-radius: 3px">[\1]</mark>',t)
    t=t.replace('support@aarvion.ai','<a href="mailto:support@aarvion.ai">support@aarvion.ai</a>')
    return t
def build(fname,title,intro,sections):
    body=''
    for i,(h,items) in enumerate(sections,1):
        body+=f'      <section style="display: flex; flex-direction: column; gap: 10px">\n        <h2 style="margin: 0; font-size: 22px; font-weight: 800">{i}. {esc(h)}</h2>\n'
        for it in items:
            if isinstance(it,list):
                body+='        <ul style="margin: 0; padding-left: 22px; display: flex; flex-direction: column; gap: 6px">'+''.join(f'<li>{esc(x)}</li>' for x in it)+'</ul>\n'
            elif isinstance(it,tuple) and it[0]=='table':
                rows=''.join('<tr>'+''.join(f'<td style="padding: 10px 12px; border-top: 1px solid #E3E8F0{"; text-align: right" if j>0 else ""}">{esc(c)}</td>' for j,c in enumerate(r))+'</tr>' for r in it[2])
                head=''.join(f'<th style="padding: 10px 12px; text-align: {"right" if j>0 else "left"}; font-size: 14px; color: #5B6B85">{esc(c)}</th>' for j,c in enumerate(it[1]))
                body+=f'        <div style="overflow-x: auto; border: 1px solid #D8E0EC; border-radius: 12px"><table style="width: 100%; border-collapse: collapse; font-size: 16px"><thead><tr>{head}</tr></thead><tbody>{rows}</tbody></table></div>\n'
            else:
                body+=f'        <p style="margin: 0">{esc(it)}</p>\n'
        body+='      </section>\n'
    doc=f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>{title} · Tickmarks</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800;900&display=swap" rel="stylesheet">
<style>
body{{margin:0;background:#FFFFFF}}
a{{color:#0B3D91}}a:hover{{color:#062A66}}
</style>
</helmet>
<div style="font-family: Inter, sans-serif; color: #0A1B3D; background: #FFFFFF">
{header}
<section style="background: #F5F7FA">
  <div style="max-width: 820px; margin: 0 auto; padding: 56px 24px 40px; display: flex; flex-direction: column; gap: 14px">
    <h1 style="margin: 0; font-weight: 900; font-size: 44px; line-height: 1.1; letter-spacing: -0.02em">{title}</h1>
    <span style="font-size: 16px; color: #5B6B85">Last updated: 2 December 2026</span>
    <span style="align-self: flex-start; background: #FDF1DA; color: #7A4E00; font-weight: 700; font-size: 14px; padding: 8px 12px; border-radius: 8px">Draft for legal review. Text in [brackets] needs to be confirmed.</span>
  </div>
</section>
<article style="max-width: 820px; margin: 0 auto; padding: 40px 24px 80px; display: flex; flex-direction: column; gap: 32px; font-size: 17px; line-height: 1.65; color: #33435C">
      <p style="margin: 0; font-size: 18px; color: #0A1B3D">{esc(intro)}</p>
{body}</article>
{footer}
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":1440,"height":{{H}}}}}}'>
class Component extends DCLogic {{
  renderVals() {{ return {{}}; }}
}}
</script>
</body>
</html>
'''
    H=900+len(re.sub('<[^>]+>','',body))//9
    doc=doc.replace('{H}',str(H))
    open(P+fname,'w').write(doc); return H

GRIEV=[f'Grievance Officer: [name]', f'Email: [grievance email, for example grievance@aarvion.ai]', f'Address: {ENTITY}, {ADDR}', 'We will acknowledge your complaint and resolve it within [the time required by law].']

terms=[
("About these terms",[f"Tickmarks is provided by {ENTITY} (\"Aarvion\", \"we\", \"us\"), registered at {ADDR}, GSTIN 06ABFCA1601C1ZI. These terms apply to the website tickmarks.ai and to the Tickmarks app at account.aarvion.ai (together, the \"Service\").",
 "By creating an account or using the Service, you agree to these terms on behalf of your firm or business (\"you\"). If you do not agree, do not use the Service."]),
("Who can use the Service",[["Chartered accountants, accounting firms and businesses in India.","The person accepting these terms must be at least 18 years old and authorised to act for the firm.","Each staff member must use their own login."]]),
("What the Service does",["Tickmarks reads the documents you upload (bills, invoices, credit and debit notes, challans, bank statements and GSTR-2B files), drafts accounting entries in the ledgers of your clients' Tally companies, runs GST and TDS checks, and posts an entry to Tally only after a user on your account approves it."]),
("Your responsibilities",[["You review and approve each entry before it is posted. The drafts and checks are there to assist your work. They are not legal, tax or accounting advice, and the professional judgement remains yours.","You are responsible for the returns you file and for entries posted after approval.","You confirm that you are permitted by your clients to upload their documents and data to the Service.","You keep your login details secure and tell us at once if you believe an account has been misused.","You keep your own licence and backups of Tally."]]),
("Your data",["You own the documents and data you upload, and the entries created from them (\"Customer Data\"). You permit us to process Customer Data only to provide and support the Service. We do not sell Customer Data.",
 "For personal data of your clients and their customers or suppliers that appears in Customer Data, you decide why it is processed and we process it on your instructions. Our Privacy Policy explains how we handle personal data."]),
("Plans, pages and payment",[["Free plan: 20 pages, once per firm. No card is needed.","Paid plans (Silver, Gold, Platinum) are billed monthly or yearly at the prices shown on the Pricing page. Prices are before GST. 18% GST is added at payment, and a GST invoice is issued for every payment.","A page is one page of any document the Service reads. Reading the same page again does not count.","Extra pages are sold in packs of 250 pages at ₹300 plus GST each. [Unused pack pages expire at / carry over after renewal: to be decided.]","Monthly plans renew on the same date each month. Yearly plans renew on the same date each year.","Payment is made online through our payment gateway. We do not see or store your card details.","We will give at least [30] days' notice of a price change. A new price applies from your next renewal."]]),
("Cancellation and refunds",["You can cancel at any time. Our Refund and Cancellation Policy sets out how cancellation and refunds work."]),
("Acceptable use",["You must not:",["upload anything you are not permitted to share, or anything unlawful;","try to access another firm's data, or test, probe or break the security of the Service;","copy, resell or reverse engineer the Service, or use it to build a competing product;","overload the Service or use automated means to access it, except through features we provide."]]),
("Tally",["Tickmarks works with TallyPrime through a connector installed on a computer you control. Tally and TallyPrime are trademarks of Tally Solutions Private Limited. Tickmarks is not affiliated with or endorsed by Tally Solutions."]),
("Availability and changes",["We work to keep the Service available, but we do not promise it will be uninterrupted. We may carry out maintenance and may change or improve features. If we remove a feature that is central to your plan, we will tell you in advance."]),
("Disclaimers",["The Service reads documents automatically and may make mistakes. Checks reduce errors but do not guarantee compliance with any law. Apart from what these terms state, the Service is provided as it is, without other promises."]),
("Limitation of liability",["We are not liable for indirect or consequential losses, such as lost profits or penalties arising from returns you file. Our total liability for any claim relating to the Service is limited to the fees you paid us in the [12] months before the claim. Nothing in these terms limits liability that cannot be limited by law."]),
("Suspension and closing an account",["We may suspend or close an account for non-payment or a serious breach of these terms, with notice where we can give it. You may close your account at any time. After an account is closed, you can export your data for [30] days, after which we delete it as described in the Privacy Policy."]),
("Governing law",["These terms are governed by the laws of India. The courts at New Delhi have jurisdiction."]),
("Changes to these terms",["We may update these terms. We will tell you about material changes by email or in the app before they apply. Continuing to use the Service after that means you accept the updated terms."]),
("Contact and grievances",["Questions about these terms: support@aarvion.ai, +91 73034 74258.",GRIEV]),
]
priv=[
("Who we are",[f"{ENTITY} (\"Aarvion\", \"we\") provides Tickmarks. For your account details, we decide how personal data is used. For personal data inside the documents and Tally data you upload, your firm decides how it is used and we process it on your instructions."]),
("What we collect",[["Account details: name, email address, phone number, firm name, GSTIN, and the names and email addresses of staff you add.","Documents and data you upload: bills, invoices, notes, challans, bank statements and GSTR-2B files. These contain personal data of your clients and of the people they deal with.","Tally data: ledger masters and vouchers of the Tally companies you connect, read through the connector.","Payment details: the payment gateway processes your payment. We receive the payment status and transaction reference, not your card or bank details.","Usage and device data: log-in times, actions in the app, IP address and browser type, used for security and support.","Messages you send us, including through the contact form."]]),
("Why we use it",[["To provide the Service: read documents, draft and post entries, and run checks.","To bill you and issue GST invoices.","To give support and send service messages.","To keep the Service secure, prevent misuse and keep an audit log of approvals and changes.","To meet legal obligations."],"We [do not] use your documents or client data to train AI models."]),
("Who we share it with",["We do not sell personal data. We share it only with:",["Cloud hosting providers that store and run the Service.","The AI model service we use to read documents, operated through our cloud provider [Amazon Web Services].","The payment gateway that processes payments.","Email and messaging providers we use to send service messages.","Professional advisers, and government authorities where the law requires it."],"Each provider may use the data only to provide its service to us."]),
("Where data is stored",["Documents and data are stored on servers in Mumbai, India. When a document is read, it is processed by the AI model service [in India / which may process it outside India]."]),
("How long we keep it",[["While your account is open, we keep your data so the Service works.","After an account is closed, you can export your data for [30] days. We then delete documents and Customer Data within [90] days.","We keep billing records for as long as tax law requires."]]),
("How we protect it",[["Each firm's data is kept separate from every other firm's.","Each staff member has their own login, and every approval and change is recorded.","Data is [encrypted in transit and at rest].","Only staff who need access to run and support the Service can reach customer data."]]),
("Your rights",["You can ask us to access, correct, update or erase your personal data, to withdraw consent, and to nominate another person to act for you. Write to support@aarvion.ai. If your data is in documents uploaded by a firm you work with, contact that firm first. We will help them respond."]),
("Cookies",["We use cookies that are needed to keep you signed in and to keep the Service secure. [We do / do not use analytics cookies.]"]),
("Data breaches",["If a breach affects your personal data, we will inform you and the authorities as the law requires."]),
("Changes to this policy",["We may update this policy. We will tell you about material changes by email or in the app."]),
("Grievance Officer",[GRIEV]),
]
refund=[
("Free plan",["The free plan gives 20 pages once per firm. No payment is taken."]),
("Monthly plans",[["You can cancel at any time from your account or by writing to support@aarvion.ai.","Your plan does not renew for the next month. You keep access until the end of the month you have paid for.","The current month is not refunded."]]),
("Yearly plans",[["You can cancel at any time.","We refund the unused part of the year on a pro-rated basis, counted in [full unused months].","The GST charged on the refunded amount is also refunded, through a credit note."],
 ("table",["Example: Gold yearly","Amount"],[["Yearly price, before GST","₹24,999.00"],["Cancelled after 3 months and 10 days: unused full months","8 of 12"],["Refund before GST: ₹24,999 × 8 ÷ 12","₹16,666.00"],["GST refunded: 18% of ₹16,666","₹2,999.88"],["Total refund","₹19,665.88"]])]),
("Page packs",["Packs of 250 pages are not refundable once bought. [Unused pack pages expire at / carry over after renewal: to be decided.]"]),
("Payment errors",["If you are charged twice, or charged when a payment failed, we refund the extra amount in full."]),
("How refunds are paid",["Approved refunds are processed within [7] working days to the original payment method. Your bank may take a further few working days to show the amount."]),
("Delivery of the service",["Tickmarks is an online service. Your plan or page pack is active in your account as soon as the payment succeeds. Nothing is shipped."]),
("Contact",["Write to support@aarvion.ai or call +91 73034 74258.",f"{ENTITY}, {ADDR}. GSTIN 06ABFCA1601C1ZI."]),
]
h1=build('Terms.dc.html','Terms of use',"These terms explain the agreement between your firm and Aarvion when you use Tickmarks. Please read them before you sign up.",terms)
h2=build('Privacy.dc.html','Privacy policy',"This policy explains what personal data Tickmarks collects, why, who it is shared with and the choices you have.",priv)
h3=build('Refund.dc.html','Refund and cancellation policy',"How to cancel a Tickmarks plan, and when and how refunds are paid.",refund)
print(h1,h2,h3)
