"""Generate Pinterest pins and pins.csv for the monthly content pack."""
import csv, sys, os
from PIL import Image, ImageDraw, ImageFont

OUT = sys.argv[1]
PIN_DIR = os.path.join(OUT, "pins")
os.makedirs(PIN_DIR, exist_ok=True)

NAVY = (0x1F, 0x3A, 0x5F)
DEEP = (0x17, 0x2A, 0x45)
GOLD = (0xE8, 0xB0, 0x4B)
WHITE = (255, 255, 255)
SOFT = (0xC9, 0xD3, 0xE0)
F = "/usr/share/fonts/opentype/inter/Inter-%s.otf"
def font(w, s): return ImageFont.truetype(F % w, s)

SITE = "https://creditdesktools.com/"
BOARDS = {
    "borrow": "Business Loans and Financing",
    "approve": "Getting Approved for a Business Loan",
    "cash": "Cash Flow and Working Capital",
    "profit": "Pricing and Profit",
}
PAGES = {
    "business-loan-calculator": ("Business Loan Calculator", "borrow"),
    "sba-7a-loan-calculator": ("SBA 7(a) Loan Calculator", "borrow"),
    "mca-apr-calculator": ("Merchant Cash Advance APR Calculator", "borrow"),
    "invoice-factoring-cost-calculator": ("Invoice Factoring Cost Calculator", "borrow"),
    "po-financing-cost-calculator": ("Purchase Order Financing Calculator", "borrow"),
    "dscr-calculator": ("DSCR Calculator", "approve"),
    "borrowing-base-calculator": ("Borrowing Base Calculator", "approve"),
    "current-ratio-calculator": ("Current and Quick Ratio Calculator", "approve"),
    "cash-conversion-cycle-calculator": ("Cash Conversion Cycle Calculator", "cash"),
    "dso-calculator": ("DSO Calculator", "cash"),
    "break-even-calculator": ("Break-Even Calculator", "profit"),
    "margin-markup-calculator": ("Margin vs Markup Calculator", "profit"),
}

# (slug, headline, pin title, description, keywords)
CARDS = {
 "business-loan-calculator": "Monthly payment, total interest and a year-by-year schedule.",
 "dscr-calculator": "Your debt service coverage ratio and the largest loan it supports.",
 "sba-7a-loan-calculator": "Payment on an SBA 7(a) loan, with the guarantee fee financed in.",
 "invoice-factoring-cost-calculator": "What factoring an invoice really costs, in dollars and as an APR.",
 "po-financing-cost-calculator": "Whether a PO-financed order still makes money after financing costs.",
 "mca-apr-calculator": "Convert an MCA factor rate into a true annual percentage rate.",
 "cash-conversion-cycle-calculator": "How many days your cash is tied up in inventory and receivables.",
 "break-even-calculator": "Units and revenue needed to cover fixed costs, or hit a profit goal.",
 "borrowing-base-calculator": "How much an asset-based line of credit lets you draw today.",
 "dso-calculator": "How many days customers take to pay, and the cash a faster pace frees.",
 "margin-markup-calculator": "Gross margin and markup from cost and price, or price from a target margin.",
 "current-ratio-calculator": "Liquidity ratios lenders check: current, quick and working capital.",
}
PINS = [
 ("business-loan-calculator", "Know your monthly payment before you sign",
  "Business loan payment calculator",
  "Enter the loan amount, rate and term to see the monthly payment, total interest and a year-by-year schedule. Free, with the formula shown on the page.",
  "business loan calculator, business loan payment, loan amortization schedule, small business loan, term loan payment"),
 ("business-loan-calculator", "See what a longer term really costs you",
  "Longer loan term: lower payment, more interest",
  "Stretching a business loan lowers the payment but raises total interest. Run it at two terms to see the difference before you choose. Free calculator with a plain-English guide.",
  "loan term comparison, total interest, business loan calculator, small business financing, amortization"),
 ("dscr-calculator", "Check the number lenders look at first",
  "DSCR calculator for business loans",
  "Debt service coverage ratio tells a lender whether your cash flow covers your loan payments. Check yours, including the loan you plan to request, before you apply.",
  "DSCR calculator, debt service coverage ratio, business loan approval, small business lending, cash flow coverage"),
 ("dscr-calculator", "Find the largest loan your cash flow supports",
  "How much can my business borrow?",
  "Enter your cash flow, current debt payments and the lender's minimum DSCR to see the largest new loan your business can support. Free, no sign-up.",
  "how much can I borrow, maximum loan amount, DSCR, business loan qualification, debt service coverage"),
 ("sba-7a-loan-calculator", "Estimate your SBA 7(a) payment, fee included",
  "SBA 7(a) loan payment calculator",
  "Estimate the monthly payment on an SBA 7(a) loan, with the guarantee fee rolled in if you finance it. Check the current SBA fee schedule for your loan size.",
  "SBA loan calculator, SBA 7a payment, SBA guarantee fee, small business administration loan, SBA loan payment"),
 ("sba-7a-loan-calculator", "Test your SBA payment if rates go up",
  "Stress-test a variable-rate SBA loan",
  "Most SBA 7(a) loans float with prime. Run your payment at your quoted rate, then a point or two higher, to see how much room your cash flow has.",
  "SBA variable rate, SBA 7a loan, loan payment stress test, prime rate loan, small business loan planning"),
 ("invoice-factoring-cost-calculator", "What factoring an invoice really costs",
  "Invoice factoring cost calculator",
  "See what you get today, what the factor keeps and what comes back as a rebate. A free calculator for comparing factoring quotes in plain dollars.",
  "invoice factoring cost, factoring fees, accounts receivable financing, factoring calculator, small business cash flow"),
 ("invoice-factoring-cost-calculator", "Turn a factoring quote into a true annual cost",
  "Factoring fee to APR",
  "A small factoring fee for 30 days can be a large annual cost. Convert a factoring quote into an APR so you can compare it with a loan or line of credit.",
  "factoring APR, invoice factoring, true cost of factoring, receivables financing, business financing comparison"),
 ("po-financing-cost-calculator", "Make sure a financed order still makes money",
  "Purchase order financing calculator",
  "Before you accept PO financing, check that the order still earns a profit after the funder is paid. Free calculator with the math shown step by step.",
  "purchase order financing, PO financing cost, order profitability, supplier financing, wholesale business"),
 ("mca-apr-calculator", "Turn a factor rate into a true APR",
  "Merchant cash advance APR calculator",
  "A merchant cash advance quotes a factor rate, not an interest rate. Convert it into an annual rate you can compare with other financing. Free, with the formula shown.",
  "merchant cash advance, MCA APR, factor rate to APR, MCA calculator, small business financing"),
 ("mca-apr-calculator", "Compare a cash advance offer on equal terms",
  "Compare an MCA with a business loan",
  "Factor rates and interest rates are not the same thing. Put a merchant cash advance on an APR basis before you sign, then compare it with a term loan payment.",
  "MCA vs loan, merchant cash advance cost, factor rate, business funding comparison, cash advance APR"),
 ("cash-conversion-cycle-calculator", "How many days is your cash tied up?",
  "Cash conversion cycle calculator",
  "Measure how long each dollar spent on inventory takes to come back as cash from customers, and which part of the cycle to shorten first.",
  "cash conversion cycle, working capital, inventory days, DSO DPO DIO, small business cash flow"),
 ("break-even-calculator", "Know exactly how much you need to sell",
  "Break-even calculator for small business",
  "Find the units and sales you need each month to cover fixed costs, and what it takes to reach a profit goal. Free, with the formula on the page.",
  "break-even calculator, break-even point, contribution margin, small business planning, sales target"),
 ("break-even-calculator", "Set next year's sales target with real numbers",
  "Plan next year's sales target",
  "Planning the year ahead? Add new rent, hires or loan payments to fixed costs and see how many more sales cover them. Free break-even calculator.",
  "annual business plan, sales goal, break-even analysis, small business budgeting, year-end planning"),
 ("borrowing-base-calculator", "See how much your credit line lets you draw",
  "Borrowing base calculator",
  "Work out how much you can draw on an asset-based line of credit from your eligible receivables and inventory, the way a lender does.",
  "borrowing base, asset-based lending, line of credit availability, eligible receivables, ABL"),
 ("dso-calculator", "How long do customers take to pay you?",
  "DSO calculator: days sales outstanding",
  "Measure days sales outstanding and compare it with your payment terms. A free calculator with a plain-English guide to collecting faster.",
  "DSO calculator, days sales outstanding, accounts receivable, collections, small business cash flow"),
 ("dso-calculator", "Find the cash stuck in slow receivables",
  "How much cash would faster collections free?",
  "If customers paid on your terms, how much cash would come back into the business? Enter your sales and receivables to see the dollar amount.",
  "accounts receivable, collections, free up cash, DSO, working capital"),
 ("margin-markup-calculator", "Margin and markup are not the same number",
  "Margin vs markup calculator",
  "A 50% markup is not a 50% margin. See gross margin and markup side by side from your cost and price. Free calculator for pricing products and services.",
  "margin vs markup, gross margin, markup calculator, product pricing, small business pricing"),
 ("margin-markup-calculator", "Price for the margin you actually want",
  "Find your price from a target margin",
  "Enter your cost and the gross margin you want, and get the price that delivers it. A simple check before you set or raise prices.",
  "pricing calculator, target margin, how to price products, gross margin, small business pricing strategy"),
 ("current-ratio-calculator", "Read your balance sheet the way a lender does",
  "Current ratio and quick ratio calculator",
  "Check whether short-term assets cover short-term bills: current ratio, quick ratio and working capital, explained in plain English.",
  "current ratio, quick ratio, working capital, liquidity ratios, balance sheet analysis"),
]
assert len(PINS) == 20

W, H, M = 1000, 1500, 80

def wrap(draw, text, fnt, maxw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= maxw: cur = t
        else: lines.append(cur); cur = w
    lines.append(cur)
    return lines

def calc_icon(d, x, y, s, bg):
    # simple calculator glyph
    d.rounded_rectangle([x, y, x + s, y + s * 1.3], radius=s * 0.1, outline=GOLD, width=6)
    d.rounded_rectangle([x + s*.14, y + s*.14, x + s*.86, y + s*.38], radius=8, fill=GOLD)
    k = s * 0.18; g = (s*.72 - 3*k) / 2
    for r in range(3):
        for c in range(3):
            kx = x + s*.14 + c*(k+g); ky = y + s*.52 + r*(k+g*.6)
            d.rounded_rectangle([kx, ky, kx+k, ky+k], radius=6, outline=SOFT, width=4)

def make(i, slug, headline):
    name, _ = PAGES[slug]
    bg = DEEP if i % 2 else NAVY
    img = Image.new("RGB", (W, H), bg)
    d = ImageDraw.Draw(img)
    # top band
    d.rectangle([0, 0, W, 14], fill=GOLD)
    d.text((M, 80), "CREDIT DESK TOOLS", font=font("Bold", 34), fill=GOLD)
    d.text((M, 128), "Free small-business finance calculators", font=font("Medium", 28), fill=SOFT)
    # headline
    size = 92
    while True:
        hf = font("ExtraBold", size)
        lines = wrap(d, headline, hf, W - 2*M)
        if len(lines) <= 4 or size <= 70: break
        size -= 4
    y = 300
    for ln in lines:
        d.text((M, y), ln, font=hf, fill=WHITE)
        y += int(size * 1.18)
    y += 30
    d.rectangle([M, y, M + 140, y + 10], fill=GOLD)
    # icon
    y += 50
    sf = font("Medium", 38)
    for ln in wrap(d, CARDS[slug], sf, 560):
        d.text((M, y), ln, font=sf, fill=SOFT); y += 52
    calc_icon(d, W - M - 200, 890, 200, bg)
    # page-name card
    cy = 1230
    other = NAVY if bg == DEEP else DEEP
    d.rounded_rectangle([M - 20, cy - 30, W - M + 20, cy + 150], radius=24, fill=other, outline=GOLD, width=3)
    nf = font("Bold", 46)
    while d.textlength(name, font=nf) > W - 2*M - 20: nf = font("Bold", nf.size - 2)
    d.text((M + 10, cy), name, font=nf, fill=WHITE)
    d.text((M + 10, cy + 70), "Free at creditdesktools.com", font=font("SemiBold", 34), fill=GOLD)
    fn = f"pin-{i:02d}-{slug.replace('-calculator','')}.png"
    img.save(os.path.join(PIN_DIR, fn), optimize=True)
    return fn

rows = []
for i, (slug, headline, title, desc, kw) in enumerate(PINS, 1):
    fn = make(i, slug, headline)
    assert len(title) <= 100 and len(desc) <= 500
    rows.append({"Title": title, "Media URL": "", "Pinterest board": BOARDS[PAGES[slug][1]],
                 "Description": desc, "Link": SITE + slug + "/", "Keywords": kw, "_file": fn})

with open(os.path.join(OUT, "pins.csv"), "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=["Title", "Media URL", "Pinterest board", "Description", "Link", "Keywords"])
    w.writeheader()
    for r in rows:
        w.writerow({k: v for k, v in r.items() if not k.startswith("_")})
with open(os.path.join(OUT, "pins-files.txt"), "w") as f:
    f.write("Row order in pins.csv matches these image files:\n")
    for n, r in enumerate(rows, 1): f.write(f"{n:02d}. {r['_file']}  ->  {r['Link']}\n")
print("ok", len(rows))
