#!/usr/bin/env python3
"""Builds CUBE_RC_ZERO_Finance_Model.xlsx. Every calculated cell is a live formula.
Blue cells are inputs. Baseline input values come from the playbook (sections 3-5, 10)
and are ASSUMPTIONS, not quotations. Run: python3 build_model.py"""
import os
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.worksheet.datavalidation import DataValidation

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "CUBE_RC_ZERO_Finance_Model.xlsx")

BLUE = Font(color="0000FF")
BOLD = Font(bold=True)
HDR = PatternFill("solid", fgColor="DDE6F0")
WARN = PatternFill("solid", fgColor="FFF2CC")
USD = '#,##0.00'
PCT = '0.00%'

wb = Workbook()


def hdr(ws, row, labels, col=1):
    for i, t in enumerate(labels):
        c = ws.cell(row=row, column=col + i, value=t)
        c.font = BOLD
        c.fill = HDR
        c.alignment = Alignment(wrap_text=True, vertical="top")


def inp(ws, ref, v, fmt=None):
    ws[ref] = v
    ws[ref].font = BLUE
    if fmt:
        ws[ref].number_format = fmt


def f(ws, ref, formula, fmt=None, bold=False):
    ws[ref] = formula
    if fmt:
        ws[ref].number_format = fmt
    if bold:
        ws[ref].font = BOLD


def widths(ws, w):
    for k, v in w.items():
        ws.column_dimensions[k].width = v


# ---------------------------------------------------------------- README
ws = wb.active
ws.title = "README"
lines = [
    "CUBE-RC ZERO finance and inventory control model",
    "Built 2026-12-20 from the baseline playbook. All money in USD. Blue text = editable input. Black = formula.",
    "Every baseline number is a planning ASSUMPTION from the playbook, not a supplier quotation or a forecast.",
    "Replace assumptions with written quotations on LANDED_COST and with real orders on INVENTORY and AD_DECISION.",
    "",
    "Sheets",
    "ASSUMPTIONS  - mix selector, VAT switch, fixed costs, floors, caps.",
    "UNIT_ECON    - seven representative orders, three mixes (playbook baseline, AI start-phase, custom).",
    "BREAKEVEN    - weighted AOV, contribution, break-even orders and what that implies for RC unit volume.",
    "SCENARIOS    - playbook conservative/base/upside reproduced by formula, plus mix-driven cases.",
    "BUDGET       - US$20,000 allocation and cumulative release caps with checks.",
    "LANDED_COST  - per-SKU landed cost, contribution and BUY / NO-BUY decision.",
    "CASHFLOW     - month-by-month cash, inventory at cost, reserve test and freeze flag.",
    "INVENTORY    - sell-through, defects, reorder point, aging and reorder gate per SKU.",
    "AD_DECISION  - campaign contribution after spend with SCALE / HOLD / FREEZE.",
    "",
    "Verification: run verify_model.py after any structural edit. It recalculates in LibreOffice and compares",
    "against an independent pure-Python calculation. See MODEL_VERIFICATION.md for the last result.",
    "Not tax, customs or legal advice. VAT treatment must be confirmed by a Cambodian accountant.",
]
for i, t in enumerate(lines, 1):
    ws.cell(row=i, column=1, value=t)
ws["A1"].font = Font(bold=True, size=14)
widths(ws, {"A": 120})

# ---------------------------------------------------------------- ASSUMPTIONS
A = wb.create_sheet("ASSUMPTIONS")
A["A1"] = "Global assumptions"
A["A1"].font = Font(bold=True, size=13)
hdr(A, 3, ["Item", "Value", "Class", "Note"])
rows = [
    (4, "Mix selector (1 = playbook baseline, 2 = AI start-phase, 3 = custom)", 1, None, "CONTROL", "Drives UNIT_ECON col P, CASHFLOW"),
    (5, "VAT rate", 0.10, PCT, "FACT (third-party summary, Grant Thornton); confirm", "Standard rate on taxable supplies and imports"),
    (6, "VAT registered? (1 = yes, 0 = no)", 1, None, "UNKNOWN - founder/accountant to confirm", "0 makes import VAT a product cost"),
    (7, "KHR per USD", 4000, '#,##0', "ASSUMPTION", "Replace with NBC official rate on the day"),
    (9, "Staff/assistant allocation", 650, USD, "ASSUMPTION (playbook)", "Monthly fixed"),
    (10, "Store/utilities allocation", 300, USD, "ASSUMPTION (playbook)", ""),
    (11, "Content/tools", 150, USD, "ASSUMPTION (playbook)", ""),
    (12, "Ongoing marketing", 450, USD, "ASSUMPTION (playbook)", ""),
    (13, "Admin/software/communications", 100, USD, "ASSUMPTION (playbook)", ""),
    (14, "Maintenance/miscellaneous", 150, USD, "ASSUMPTION (playbook)", ""),
    (17, "Launch capital", 20000, USD, "USER EVIDENCE (brief)", ""),
    (18, "Protected operating reserve", 3300, USD, "ASSUMPTION (playbook)", "Never used for inventory"),
    (19, "Minimum CM% floor, cubes/parts", 0.35, PCT, "ASSUMPTION (AI)", "LANDED_COST decision"),
    (20, "Minimum CM% floor, RC vehicles", 0.20, PCT, "ASSUMPTION (AI)", "Playbook treats 23.42% as a floor to examine"),
    (21, "Minimum attributed orders before scaling ads", 5, None, "ASSUMPTION (AI)", "AD_DECISION"),
]
for r, label, v, fmt, cls, note in rows:
    A.cell(row=r, column=1, value=label)
    inp(A, f"B{r}", v, fmt)
    A.cell(row=r, column=3, value=cls)
    A.cell(row=r, column=4, value=note)
A["A8"] = "Monthly fixed operating costs (exclude owner pay, income tax, depreciation, finance cost)"
A["A8"].font = BOLD
A["A15"] = "Total monthly fixed costs"
f(A, "B15", "=SUM(B9:B14)", USD, True)
A["A16"] = "Capital and controls"
A["A16"].font = BOLD
dv = DataValidation(type="list", formula1='"1,2,3"', allow_blank=False)
A.add_data_validation(dv)
dv.add("B4")
dv2 = DataValidation(type="list", formula1='"0,1"', allow_blank=False)
A.add_data_validation(dv2)
dv2.add("B6")
widths(A, {"A": 62, "B": 14, "C": 44, "D": 50})

# ---------------------------------------------------------------- UNIT_ECON
U = wb.create_sheet("UNIT_ECON")
U["A1"] = "Representative order economics (VAT-exclusive net sales). Replace every blue cell with real data."
U["A1"].font = Font(bold=True, size=13)
U["A2"] = ("Col E adds import VAT to cost only when ASSUMPTIONS!B6 = 0 (not VAT registered). "
           "Mix N is an AI assumption sized to the opening inventory caps, see DECISION_LOG D-007.")
hdr(U, 4, ["Representative order", "Net sales", "Product cost", "Inbound/duty allowance",
           "Non-recoverable import VAT", "Fees", "Pack", "Warranty reserve", "Delivery/variable labor",
           "Variable cost", "Contribution", "CM %", "Mix: playbook baseline", "Mix: AI start-phase",
           "Mix: custom", "Mix: selected", "Landed cost/unit"])
data = [
    ("Entry cube", 9.90, 3.00, 0.80, 0.30, 0.35, 0.20, 0.75, 0.20, 0.30),
    ("Mid-range cube", 19.90, 7.00, 1.80, 0.60, 0.35, 0.40, 0.75, 0.25, 0.28),
    ("Premium cube", 49.90, 24.00, 4.80, 1.50, 0.45, 1.00, 0.75, 0.05, 0.05),
    ("Mini/scale crawler", 189.00, 105.00, 22.00, 5.67, 1.50, 7.56, 3.00, 0.25, 0.10),
    ("RC construction pilot", 349.00, 175.00, 40.00, 10.47, 2.50, 13.96, 5.00, 0.05, 0.01),
    ("Parts/accessories order", 24.90, 8.00, 2.00, 0.75, 0.35, 0.50, 0.75, 0.15, 0.20),
    ("Setup/repair service", 25.00, 6.00, 0.00, 0.75, 0.00, 0.50, 7.00, 0.05, 0.06),
]
for i, (name, ns, pc, inb, fee, pack, war, dl, mb, ms) in enumerate(data):
    r = 5 + i
    U.cell(row=r, column=1, value=name)
    for col, v in zip("BCD", (ns, pc, inb)):
        inp(U, f"{col}{r}", v, USD)
    f(U, f"E{r}", f"=IF(ASSUMPTIONS!$B$6=1,0,ASSUMPTIONS!$B$5*(C{r}+D{r}))", USD)
    for col, v in zip("FGHI", (fee, pack, war, dl)):
        inp(U, f"{col}{r}", v, USD)
    f(U, f"J{r}", f"=SUM(C{r}:I{r})", USD)
    f(U, f"K{r}", f"=B{r}-J{r}", USD, True)
    f(U, f"L{r}", f"=IF(B{r}=0,0,K{r}/B{r})", PCT)
    inp(U, f"M{r}", mb, PCT)
    inp(U, f"N{r}", ms, PCT)
    inp(U, f"O{r}", mb, PCT)
    f(U, f"P{r}", f"=CHOOSE(ASSUMPTIONS!$B$4,M{r},N{r},O{r})", PCT)
    f(U, f"Q{r}", f"=C{r}+D{r}+E{r}", USD)
U["A12"] = "Mix total (must be 100%)"
U["A12"].font = BOLD
for col in "MNOP":
    f(U, f"{col}12", f"=SUM({col}5:{col}11)", PCT, True)
U["A13"] = "Mix check"
for col in "MNOP":
    f(U, f"{col}13", f'=IF(ABS({col}12-1)<0.00001,"OK","FIX MIX")')
widths(U, {"A": 26, **{c: 13 for c in "BCDEFGHIJKLMNOPQ"}})
U.freeze_panes = "B5"

# ---------------------------------------------------------------- BREAKEVEN
B = wb.create_sheet("BREAKEVEN")
B["A1"] = "Break-even by mix"
B["A1"].font = Font(bold=True, size=13)
hdr(B, 3, ["Metric", "Playbook baseline mix", "AI start-phase mix", "Custom mix", "Selected mix"])
metrics = [
    (4, "Weighted net AOV", "=SUMPRODUCT(UNIT_ECON!$B$5:$B$11,UNIT_ECON!{c}$5:{c}$11)", USD),
    (5, "Weighted contribution/order", "=SUMPRODUCT(UNIT_ECON!$K$5:$K$11,UNIT_ECON!{c}$5:{c}$11)", USD),
    (6, "Weighted contribution margin", "={x}5/{x}4", PCT),
    (7, "Monthly fixed costs", "=ASSUMPTIONS!$B$15", USD),
    (8, "Break-even orders/month (exact)", "={x}7/{x}5", '0.00'),
    (9, "Break-even orders/month (whole orders)", "=ROUNDUP({x}8,0)", '0'),
    (10, "Break-even net revenue (exact orders)", "={x}8*{x}4", USD),
    (11, "Break-even orders/day (30 days)", "={x}8/30", '0.00'),
    (12, "Share of contribution from RC vehicles", "=(UNIT_ECON!$K$8*UNIT_ECON!{c}$8+UNIT_ECON!$K$9*UNIT_ECON!{c}$9)/{x}5", PCT),
    (13, "Crawlers sold/month at break-even", "={x}9*UNIT_ECON!{c}$8", '0.0'),
    (14, "Construction units/month at break-even", "={x}9*UNIT_ECON!{c}$9", '0.0'),
    (15, "Weighted landed cost/order", "=SUMPRODUCT(UNIT_ECON!$Q$5:$Q$11,UNIT_ECON!{c}$5:{c}$11)", USD),
    (16, "Inventory cash consumed/month at break-even", "={x}9*{x}15", USD),
    (17, "Months of fixed costs covered by reserve (zero sales)", "=ASSUMPTIONS!$B$18/{x}7", '0.00'),
]
for r, label, form, fmt in metrics:
    B.cell(row=r, column=1, value=label)
    for x, c in zip("BCDE", "MNOP"):
        f(B, f"{x}{r}", form.format(c=c, x=x), fmt)
B["A19"] = ("Reading: the playbook's 80-order break-even holds only if 30% of orders are RC vehicles. "
            "Row 13-14 shows the RC unit volume that requires; compare with opening stock caps in the playbook section 3.")
B["A19"].fill = WARN
widths(B, {"A": 52, "B": 22, "C": 22, "D": 16, "E": 16})

# ---------------------------------------------------------------- SCENARIOS
S = wb.create_sheet("SCENARIOS")
S["A1"] = "Monthly scenarios"
S["A1"].font = Font(bold=True, size=13)
hdr(S, 3, ["Scenario", "Orders/month", "Net AOV", "Contribution/order", "Net revenue", "Contribution",
           "Fixed costs", "Operating result", "Source"])
sc = [
    ("Conservative (playbook)", 70, 65.00, 16.00, 1800, "Playbook s5, inputs typed"),
    ("Base (playbook)", 120, None, None, 1800, "Playbook s5, AOV and contribution linked to baseline mix"),
    ("Upside (playbook)", 220, 85.00, 25.00, 2200, "Playbook s5, inputs typed"),
]
for i, (name, o, aov, cpo, fx, src) in enumerate(sc):
    r = 4 + i
    S.cell(row=r, column=1, value=name)
    inp(S, f"B{r}", o, '0')
    if aov is None:
        f(S, f"C{r}", "=BREAKEVEN!B4", USD)
        f(S, f"D{r}", "=BREAKEVEN!B5", USD)
    else:
        inp(S, f"C{r}", aov, USD)
        inp(S, f"D{r}", cpo, USD)
    inp(S, f"G{r}", fx, USD)
    S.cell(row=r, column=9, value=src)
extra = [
    (7, "Start-phase mix at 80 orders (AI)", 80, "=BREAKEVEN!C4", "=BREAKEVEN!C5", "AI assumption mix, D-007"),
    (8, "Start-phase mix at 120 orders (AI)", 120, "=BREAKEVEN!C4", "=BREAKEVEN!C5", "AI assumption mix, D-007"),
    (9, "Selected mix at custom volume", 100, "=BREAKEVEN!E4", "=BREAKEVEN!E5", "Follows ASSUMPTIONS!B4"),
]
for r, name, o, a, c, src in extra:
    S.cell(row=r, column=1, value=name)
    inp(S, f"B{r}", o, '0')
    f(S, f"C{r}", a, USD)
    f(S, f"D{r}", c, USD)
    f(S, f"G{r}", "=ASSUMPTIONS!$B$15", USD)
    S.cell(row=r, column=9, value=src)
for r in range(4, 10):
    f(S, f"E{r}", f"=B{r}*C{r}", USD)
    f(S, f"F{r}", f"=B{r}*D{r}", USD)
    f(S, f"H{r}", f"=F{r}-G{r}", USD, True)
widths(S, {"A": 36, "B": 14, "C": 12, "D": 18, "E": 14, "F": 14, "G": 12, "H": 16, "I": 52})

# ---------------------------------------------------------------- BUDGET
G = wb.create_sheet("BUDGET")
G["A1"] = "US$20,000 allocation and release gates"
G["A1"].font = Font(bold=True, size=13)
hdr(G, 3, ["Allocation", "US$", "Share", "Control"])
alloc = [
    ("Cube inventory and reorder pool", 3000, "Release first order and winner reorders separately"),
    ("RC vehicles and reorder pool", 5200, "Two platforms plus tiny construction pilot only"),
    ("Spare parts, upgrades, and tools", 1600, "Parts must map to supported platforms"),
    ("Samples, QC, and supplier verification", 1200, "Spend before bulk purchase"),
    ("Inbound freight, duty, and customs reserve", 2000, "Replace with forwarder/broker quote"),
    ("Content and live-selling equipment", 900, "Use existing phone first"),
    ("Launch marketing and community events", 1200, "Track orders and contribution"),
    ("Store, POS, packaging, and systems", 600, "Keep simple and auditable"),
    ("Operating cash reserve", 3300, "No inventory withdrawals"),
    ("Compliance and contingency", 1000, "Written approval for use"),
]
for i, (n, v, c) in enumerate(alloc):
    r = 4 + i
    G.cell(row=r, column=1, value=n)
    inp(G, f"B{r}", v, USD)
    f(G, f"C{r}", f"=B{r}/$B$14", PCT)
    G.cell(row=r, column=4, value=c)
G["A14"] = "Total"
f(G, "B14", "=SUM(B4:B13)", USD, True)
f(G, "C14", "=SUM(C4:C13)", PCT, True)
G["A15"] = "Check vs launch capital"
f(G, "B15", '=IF(B14=ASSUMPTIONS!B17,"OK","MISMATCH")')
G["A16"] = "Inventory + parts pools"
f(G, "B16", "=B4+B5+B6", USD)
G["A17"] = "Inbound reserve as % of inventory pools"
f(G, "B17", "=B8/B16", PCT)
G["A18"] = "Import VAT cash at border if all pools + inbound reserve are imported (timing item if registered, cost if not)"
f(G, "B18", "=ASSUMPTIONS!B5*(B16+B8)", USD)

hdr(G, 21, ["Timing", "Max cumulative release (excl. reserve)", "Increment", "Planned spend in window (from CASHFLOW)",
            "Cumulative planned", "Within cap?"])
rel = [("Days 1-14", 2200), ("Days 15-30", 10500), ("Days 31-60", 14500), ("Days 61-90", 16700)]
for i, (t, cap) in enumerate(rel):
    r = 22 + i
    G.cell(row=r, column=1, value=t)
    inp(G, f"B{r}", cap, USD)
    f(G, f"C{r}", f"=B{r}-{'0' if i == 0 else 'B' + str(r - 1)}", USD)
inp(G, "D22", 2200, USD)
f(G, "D23", "=CASHFLOW!B21-D22", USD)
f(G, "D24", "=CASHFLOW!C21", USD)
f(G, "D25", "=CASHFLOW!D21", USD)
for r in range(22, 26):
    f(G, f"E{r}", f"=SUM($D$22:D{r})", USD)
    f(G, f"F{r}", f'=IF(E{r}<=B{r},"OK","OVER CAP")')
G["A26"] = "Final cap + reserve = capital?"
f(G, "B26", '=IF(B25+ASSUMPTIONS!B18=ASSUMPTIONS!B17,"OK","MISMATCH")')
widths(G, {"A": 46, "B": 24, "C": 12, "D": 30, "E": 18, "F": 14})

# ---------------------------------------------------------------- LANDED_COST
L = wb.create_sheet("LANDED_COST")
L["A1"] = "SKU landed cost and BUY / NO-BUY. Example rows are ASSUMPTIONS mirroring UNIT_ECON; overwrite with written quotations."
L["A1"].font = Font(bold=True, size=12)
L["A2"] = ("Duty % applies to CIF (invoice + freight + insurance). Import VAT is added to cost only when not VAT registered. "
           "Family: CUBE, PARTS or RC. Quote_Status must be QUOTED before any purchase decision is acted on.")
cols = ["SKU", "Family", "Quote_Status", "Units ordered", "Unit price (USD)", "Special packaging/unit",
        "Freight for this line", "Insurance for line", "Duty % (broker)", "Special tax % (broker)",
        "Broker + inspection for line", "Expected defect/short %", "Saleable units", "Invoice total",
        "CIF value", "Duty + special tax", "Import VAT (cash at border)", "Landed cost total",
        "Landed cost / saleable unit", "Customer price shown", "Price includes VAT? (1/0)", "Net sales/unit",
        "Payment fee %", "Pack/unit", "Delivery subsidy/unit", "Warranty reserve %", "Variable labor/unit",
        "Contribution/unit", "CM %", "CM floor", "Decision"]
hdr(L, 4, cols)
ex = [
    ("EX-CUBE-ENTRY", "CUBE", "ASSUMPTION", 60, 3.00, 0, 40, 2, 0.07, 0, 6, 0.02, 9.90, 0, 0.03, 0.35, 0.50, 0.02, 0.25),
    ("EX-CUBE-MID", "CUBE", "ASSUMPTION", 40, 7.00, 0, 60, 3, 0.07, 0, 9, 0.02, 19.90, 0, 0.03, 0.35, 0.50, 0.02, 0.25),
    ("EX-RC-MINI", "RC", "ASSUMPTION", 12, 105.00, 0, 180, 13, 0.07, 0, 71, 0.03, 189.00, 0, 0.03, 1.50, 2.00, 0.04, 1.00),
    ("EX-RC-CONSTR", "RC", "ASSUMPTION", 2, 175.00, 0, 60, 4, 0.07, 0, 16, 0.00, 349.00, 0, 0.03, 2.50, 3.00, 0.04, 2.00),
]
for i in range(30):
    r = 5 + i
    if i < len(ex):
        (sku, fam, qs, n, up, pk, fr, ins, duty, st, brk, dfc, price, incl, fee, pack, dlv, war, lab) = ex[i]
        vals = {"A": sku, "B": fam, "C": qs, "D": n, "E": up, "F": pk, "G": fr, "H": ins, "I": duty, "J": st,
                "K": brk, "L": dfc, "T": price, "U": incl, "W": fee, "X": pack, "Y": dlv, "Z": war, "AA": lab}
        for k, v in vals.items():
            inp(L, f"{k}{r}", v)
    for k in ("E", "F", "G", "H", "K", "T", "X", "Y", "AA"):
        L[f"{k}{r}"].number_format = USD
        L[f"{k}{r}"].font = BLUE
    for k in ("I", "J", "L", "W", "Z"):
        L[f"{k}{r}"].number_format = PCT
        L[f"{k}{r}"].font = BLUE
    blank = f'IF($D{r}="","",'
    f(L, f"M{r}", f"={blank}D{r}*(1-L{r}))", '0.0')
    f(L, f"N{r}", f"={blank}D{r}*(E{r}+F{r}))", USD)
    f(L, f"O{r}", f"={blank}N{r}+G{r}+H{r})", USD)
    f(L, f"P{r}", f"={blank}O{r}*(I{r}+J{r}))", USD)
    f(L, f"Q{r}", f"={blank}ASSUMPTIONS!$B$5*(O{r}+P{r}))", USD)
    f(L, f"R{r}", f"={blank}O{r}+P{r}+K{r}+IF(ASSUMPTIONS!$B$6=1,0,Q{r}))", USD)
    f(L, f"S{r}", f"={blank}R{r}/M{r})", USD)
    f(L, f"V{r}", f"={blank}IF(U{r}=1,T{r}/(1+ASSUMPTIONS!$B$5),T{r}))", USD)
    f(L, f"AB{r}", f"={blank}V{r}-S{r}-V{r}*W{r}-X{r}-Y{r}-V{r}*Z{r}-AA{r})", USD)
    f(L, f"AC{r}", f"={blank}AB{r}/V{r})", PCT)
    f(L, f"AD{r}", f'={blank}IF(B{r}="RC",ASSUMPTIONS!$B$20,ASSUMPTIONS!$B$19))', PCT)
    f(L, f"AE{r}", f'={blank}IF(C{r}<>"QUOTED","NO-BUY: not a written quotation",IF(AB{r}<=0,"NO-BUY: negative contribution",'
                    f'IF(AC{r}<AD{r},"HOLD: below CM floor","BUY-ELIGIBLE: still needs 9 supplier gates"))))')
widths(L, {"A": 18, "B": 9, "C": 13, "AE": 44})
for c in ["D", "E", "F", "G", "H", "I", "J", "K", "L", "M", "N", "O", "P", "Q", "R", "S", "T", "U", "V", "W", "X", "Y", "Z",
          "AA", "AB", "AC", "AD"]:
    L.column_dimensions[c].width = 13
L.freeze_panes = "D5"
dvq = DataValidation(type="list", formula1='"ASSUMPTION,LISTING,QUOTED"', allow_blank=True)
L.add_data_validation(dvq)
dvq.add("C5:C34")
dvf = DataValidation(type="list", formula1='"CUBE,PARTS,RC"', allow_blank=True)
L.add_data_validation(dvf)
dvf.add("B5:B34")

# ---------------------------------------------------------------- CASHFLOW
C = wb.create_sheet("CASHFLOW")
C["A1"] = "Cash flow and inventory at cost. M0 = days 1-30 (pre-launch). Orders use the mix selected in ASSUMPTIONS!B4."
C["A1"].font = Font(bold=True, size=12)
mcols = "BCDEFGH"
hdr(C, 3, ["Line", "M0 (d1-30)", "M1 (d31-60)", "M2 (d61-90)", "M3", "M4", "M5", "M6"])
labels = {
    4: "Paid orders (input)",
    5: "Net revenue",
    6: "Landed cost of goods sold",
    7: "Other variable costs (fees, pack, warranty, delivery/labor)",
    8: "Contribution",
    9: "Fixed operating costs",
    10: "Operating result",
    12: "Setup: samples, QC, verification (input)",
    13: "Setup: store, POS, packaging, systems (input)",
    14: "Setup: content equipment (input)",
    15: "Launch marketing and events from capital (input)",
    16: "Compliance/contingency use (input)",
    17: "Inventory purchases at product cost (input)",
    18: "Inbound freight, duty, broker on purchases (input)",
    19: "Import VAT paid at border",
    20: "Import VAT recovered (only if registered, next month)",
    21: "Capital released this month (rows 12-18)",
    22: "Cumulative capital released (compare BUDGET caps)",
    24: "Opening cash",
    25: "Closing cash",
    26: "Cash above protected reserve",
    27: "Cash control",
    29: "Opening inventory at landed cost",
    30: "Inventory added (purchases + inbound + non-recoverable VAT)",
    31: "Inventory consumed (COGS)",
    32: "Closing inventory at landed cost",
    33: "Stock feasibility",
    34: "Months of stock cover at this month's sales",
}
for r, t in labels.items():
    C.cell(row=r, column=1, value=t)
orders = [0, 30, 60, 90, 120, 120, 120]
setup = {
    12: [1200, 0, 0, 0, 0, 0, 0],
    13: [600, 0, 0, 0, 0, 0, 0],
    14: [500, 400, 0, 0, 0, 0, 0],
    15: [100, 600, 500, 0, 0, 0, 0],
    16: [300, 400, 300, 0, 0, 0, 0],
    17: [6300, 1900, 1100, None, None, None, None],
    18: [1400, 400, 200, None, None, None, None],
}
for i, col in enumerate(mcols):
    inp(C, f"{col}4", orders[i], '0')
    f(C, f"{col}5", f"={col}4*BREAKEVEN!$E$4", USD)
    f(C, f"{col}6", f"={col}4*BREAKEVEN!$E$15", USD)
    f(C, f"{col}7", f"={col}5-{col}6-{col}4*BREAKEVEN!$E$5", USD)
    f(C, f"{col}8", f"={col}5-{col}6-{col}7", USD)
    f(C, f"{col}9", "=0" if i == 0 else "=ASSUMPTIONS!$B$15", USD)
    f(C, f"{col}10", f"={col}8-{col}9", USD, True)
    for r in (12, 13, 14, 15, 16):
        inp(C, f"{col}{r}", setup[r][i], USD)
    if setup[17][i] is not None:
        inp(C, f"{col}17", setup[17][i], USD)
        inp(C, f"{col}18", setup[18][i], USD)
    else:
        # from M3 default policy: replace what sold, funded from operations (still an editable formula)
        f(C, f"{col}17", f"={col}6*SUMPRODUCT(UNIT_ECON!$C$5:$C$11,UNIT_ECON!$P$5:$P$11)/BREAKEVEN!$E$15", USD)
        f(C, f"{col}18", f"={col}6-{col}17-IF(ASSUMPTIONS!$B$6=1,0,ASSUMPTIONS!$B$5*{col}6/(1+ASSUMPTIONS!$B$5))", USD)
    f(C, f"{col}19", f"=ASSUMPTIONS!$B$5*({col}17+{col}18)", USD)
    prev = mcols[i - 1] if i else None
    f(C, f"{col}20", "=0" if i == 0 else f"=IF(ASSUMPTIONS!$B$6=1,{prev}19,0)", USD)
    f(C, f"{col}21", f"=SUM({col}12:{col}18)", USD)
    f(C, f"{col}22", f"={col}21" if i == 0 else f"={prev}22+{col}21", USD)
    f(C, f"{col}24", "=ASSUMPTIONS!$B$17" if i == 0 else f"={prev}25", USD)
    f(C, f"{col}25", f"={col}24+{col}10-{col}21+{col}6-{col}19+{col}20", USD, True)
    f(C, f"{col}26", f"={col}25-ASSUMPTIONS!$B$18", USD)
    f(C, f"{col}27", f'=IF({col}25<0,"INSOLVENT IN MODEL",IF({col}26<0,"CASH FREEZE: reserve breached","OK"))')
    f(C, f"{col}29", "=0" if i == 0 else f"={prev}32", USD)
    f(C, f"{col}30", f"={col}17+{col}18+IF(ASSUMPTIONS!$B$6=1,0,{col}19)", USD)
    f(C, f"{col}31", f"={col}6", USD)
    f(C, f"{col}32", f"={col}29+{col}30-{col}31", USD, True)
    f(C, f"{col}33", f'=IF({col}32<0,"STOCKOUT: orders not fundable","OK")')
    f(C, f"{col}34", f'=IF({col}6=0,"n/a",{col}32/{col}6)', '0.0')
C["A36"] = ("Closing cash = opening + operating result - capital released + COGS add-back (stock was paid for when purchased) "
            "- import VAT + VAT recovered. Rows 17-18 from M3 default to replacing what sold. COD settlement delay and owner pay are not modelled.")
C["A37"] = "Row 33 is an aggregate test. A positive total can still hide an RC stockout; check INVENTORY per SKU."
C["A36"].fill = WARN
C["A37"].fill = WARN
widths(C, {"A": 62, **{c: 15 for c in mcols}})
C.freeze_panes = "B4"

# ---------------------------------------------------------------- INVENTORY
I = wb.create_sheet("INVENTORY")
I["A1"] = "Inventory aging, reorder point and reorder gate. Enter real counts; example rows are ASSUMPTIONS."
I["A1"].font = Font(bold=True, size=12)
hdr(I, 3, ["SKU", "Family (CUBE/RC/PARTS)", "Received date", "Review date", "Units received", "Units sold 30d",
           "Units sold 60d", "Units on hand", "Defect units (unresolved)", "Contribution/unit", "Parts available? (1/0)",
           "Lead time days (order to shelf)", "Safety stock units", "Avg daily sales (30d)", "Reorder point",
           "Sell-through 30d", "Sell-through 60d", "Defect rate", "Days on hand", "Aging bucket", "Days of cover",
           "Reorder gate", "Action"])
exi = [
    ("EX-CUBE-ENTRY", "CUBE", "2027-02-01", "2027-03-03", 60, 24, 24, 36, 1, 4.50, 1, 35, 6),
    ("EX-CUBE-MID", "CUBE", "2027-02-01", "2027-03-03", 40, 9, 9, 31, 0, 9.00, 1, 35, 4),
    ("EX-RC-MINI", "RC", "2027-02-01", "2027-04-02", 12, 3, 6, 6, 0, 44.27, 1, 45, 2),
    ("EX-RC-CONSTR", "RC", "2027-02-01", "2027-04-02", 2, 0, 0, 2, 0, 102.07, 0, 60, 0),
]
from datetime import date
for i in range(40):
    r = 4 + i
    if i < len(exi):
        sku, fam, rd, rv, rec, s30, s60, oh, dfc, cpu, parts, lt, ss = exi[i]
        vals = {"A": sku, "B": fam, "C": date.fromisoformat(rd), "D": date.fromisoformat(rv), "E": rec, "F": s30,
                "G": s60, "H": oh, "I": dfc, "J": cpu, "K": parts, "L": lt, "M": ss}
        for k, v in vals.items():
            inp(I, f"{k}{r}", v)
    for k in ("C", "D"):
        I[f"{k}{r}"].number_format = "yyyy-mm-dd"
        I[f"{k}{r}"].font = BLUE
    bl = f'IF($E{r}="","",'
    f(I, f"N{r}", f"={bl}F{r}/30)", '0.00')
    f(I, f"O{r}", f"={bl}ROUNDUP(N{r}*L{r}+M{r},0))", '0')
    f(I, f"P{r}", f"={bl}F{r}/E{r})", PCT)
    f(I, f"Q{r}", f"={bl}G{r}/E{r})", PCT)
    f(I, f"R{r}", f"={bl}I{r}/E{r})", PCT)
    f(I, f"S{r}", f"={bl}D{r}-C{r})", '0')
    f(I, f"T{r}", f'={bl}IF(S{r}<=30,"0-30",IF(S{r}<=60,"31-60",IF(S{r}<=90,"61-90","90+ AGED"))))')
    f(I, f"U{r}", f'={bl}IF(N{r}=0,"no sales",H{r}/N{r}))', '0')
    f(I, f"V{r}", f'={bl}IF(R{r}>=0.2,"HOLD: defect cluster 20%+",IF(J{r}<=0,"HOLD: contribution not positive",'
                  f'IF(B{r}="RC",IF(K{r}<>1,"HOLD: parts not available",IF(R{r}>=0.05,"HOLD: defects 5%+",'
                  f'IF(Q{r}>=0.45,"PASS","WAIT: 60d sell-through under 45%"))),'
                  f'IF(R{r}>=0.03,"HOLD: defects 3%+",IF(P{r}>=0.35,"PASS","WAIT: 30d sell-through under 35%"))))))')
    f(I, f"W{r}", f'={bl}IF(V{r}<>"PASS","No reorder",IF(H{r}<=O{r},"REORDER NOW (needs approval)","Gate passed, above reorder point")))')
widths(I, {"A": 18, "V": 34, "W": 32})
for c in "BCDEFGHIJKLMNOPQRSTU":
    I.column_dimensions[c].width = 13
I.freeze_panes = "B4"

# ---------------------------------------------------------------- AD_DECISION
D = wb.create_sheet("AD_DECISION")
D["A1"] = "Advertising scale / hold / freeze. Views are not an input. One row per campaign or boosted content ID."
D["A1"].font = Font(bold=True, size=12)
D["A3"] = "Last 4 weeks contribution (all orders)"
inp(D, "B3", 0, USD)
D["A4"] = "Last 4 weeks fixed costs"
f(D, "B4", "=ASSUMPTIONS!B15", USD)
D["A5"] = "Cash falling vs 4 weeks ago? (1/0)"
inp(D, "B5", 0)
D["A6"] = "Global state"
f(D, "B6", '=IF(AND(B3<B4,B5=1),"FREEZE: stop new SKUs and broad ads","NORMAL")', None, True)
hdr(D, 8, ["Content/Campaign ID", "Spend", "Qualified messages", "Attributed paid orders", "Attributed contribution (before spend)",
           "Returns/refunds contribution lost", "Stock cover OK? (1/0)", "Contribution after spend", "Contribution per $ spent",
           "Cost per paid order", "Decision"])
exa = [("EX-CUBE-C1-D001", 20, 14, 6, 41.0, 0, 1), ("EX-RC-R1-D015", 40, 9, 1, 44.27, 0, 1), ("EX-VIRAL-NO-ORDERS", 30, 2, 0, 0, 0, 1)]
for i in range(25):
    r = 9 + i
    if i < len(exa):
        for k, v in zip("ABCDEFG", exa[i]):
            inp(D, f"{k}{r}", v)
    for k in ("B", "E", "F"):
        D[f"{k}{r}"].number_format = USD
    bl = f'IF($A{r}="","",'
    f(D, f"H{r}", f"={bl}E{r}-F{r}-B{r})", USD)
    f(D, f"I{r}", f'={bl}IF(B{r}=0,"organic",(E{r}-F{r})/B{r}))', '0.00')
    f(D, f"J{r}", f'={bl}IF(D{r}=0,"no orders",B{r}/D{r}))', USD)
    f(D, f"K{r}", f'={bl}IF($B$6<>"NORMAL","FREEZE (global)",IF(H{r}<0,"FREEZE: negative after spend",'
                  f'IF(G{r}<>1,"HOLD: stock cover",IF(D{r}<ASSUMPTIONS!$B$21,"HOLD: not enough orders yet","SCALE: raise cap one step, re-test")))))')
widths(D, {"A": 36, "K": 40})
for c in "BCDEFGHIJ":
    D.column_dimensions[c].width = 16

wb.save(OUT)
print("wrote", OUT)
