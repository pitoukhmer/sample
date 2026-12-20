#!/usr/bin/env python3
"""Independent check of CUBE_RC_ZERO_Finance_Model.xlsx.
1. Recalculates the workbook headlessly in LibreOffice (so cached values come from a real spreadsheet engine).
2. Recomputes the key results in plain Python from the playbook's printed numbers (not from the workbook's formulas).
3. Compares, scans every sheet for error values, and tests the VAT and mix switches.
Exit code 0 only if every check passes."""
import os, shutil, subprocess, sys, tempfile
from openpyxl import load_workbook

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "CUBE_RC_ZERO_Finance_Model.xlsx")
results = []


def check(name, got, want, tol=0.005):
    ok = (got == want) if isinstance(want, str) else (got is not None and abs(got - want) <= tol)
    results.append((ok, name, got, want))


def recalc(path, edits=None):
    tmp = tempfile.mkdtemp()
    work = os.path.join(tmp, "in.xlsx")
    if edits:
        wb = load_workbook(path)
        for (sheet, ref), v in edits.items():
            wb[sheet][ref] = v
        wb.save(work)
    else:
        shutil.copy(path, work)
    out = os.path.join(tmp, "out")
    os.makedirs(out)
    subprocess.run(["libreoffice", "--headless", "--calc", "--convert-to", "xlsx:Calc MS Excel 2007 XML",
                    "--outdir", out, work], check=True, capture_output=True, timeout=180)
    return load_workbook(os.path.join(out, "in.xlsx"), data_only=True)


# ---- independent numbers, typed from the playbook section 5 table
rows = {  # net, product, inbound, fees, pack, warranty, delivery
    "entry": (9.90, 3.00, 0.80, 0.30, 0.35, 0.20, 0.75),
    "mid": (19.90, 7.00, 1.80, 0.60, 0.35, 0.40, 0.75),
    "premium": (49.90, 24.00, 4.80, 1.50, 0.45, 1.00, 0.75),
    "crawler": (189.00, 105.00, 22.00, 5.67, 1.50, 7.56, 3.00),
    "constr": (349.00, 175.00, 40.00, 10.47, 2.50, 13.96, 5.00),
    "parts": (24.90, 8.00, 2.00, 0.75, 0.35, 0.50, 0.75),
    "service": (25.00, 6.00, 0.00, 0.75, 0.00, 0.50, 7.00),
}
order = ["entry", "mid", "premium", "crawler", "constr", "parts", "service"]
playbook_contrib = [4.50, 9.00, 17.40, 44.27, 102.07, 12.55, 10.75]
mix_base = [0.20, 0.25, 0.05, 0.25, 0.05, 0.15, 0.05]
mix_start = [0.30, 0.28, 0.05, 0.10, 0.01, 0.20, 0.06]
contrib = [rows[k][0] - sum(rows[k][1:]) for k in order]
aov_b = sum(rows[k][0] * m for k, m in zip(order, mix_base))
con_b = sum(c * m for c, m in zip(contrib, mix_base))
aov_s = sum(rows[k][0] * m for k, m in zip(order, mix_start))
con_s = sum(c * m for c, m in zip(contrib, mix_start))
FIXED = 650 + 300 + 150 + 450 + 100 + 150

wb = recalc(SRC)
U, B, S, G, C, L, I, D = (wb[n] for n in ["UNIT_ECON", "BREAKEVEN", "SCENARIOS", "BUDGET", "CASHFLOW",
                                          "LANDED_COST", "INVENTORY", "AD_DECISION"])

# 1 playbook table reproduced
for i, k in enumerate(order):
    check(f"contribution {k} = playbook", U[f"K{5 + i}"].value, playbook_contrib[i])
    check(f"contribution {k} = independent", U[f"K{5 + i}"].value, contrib[i])
# 2 playbook headline figures
check("baseline AOV 79.14", round(B["B4"].value, 2), 79.14)
check("baseline contribution/order 22.61", round(B["B5"].value, 2), 22.61)
check("baseline CM 28.57%", round(B["B6"].value * 100, 2), 28.57)
check("fixed costs 1800", B["B7"].value, 1800)
check("break-even 80 whole orders", B["B9"].value, 80)
check("break-even revenue 6299.72 (playbook)", B["B10"].value, 6299.72, tol=0.25)
check("break-even orders/day 2.67 (playbook) vs exact", round(B["B11"].value, 2), round(FIXED / con_b / 30, 2))
check("independent AOV", B["B4"].value, aov_b)
check("independent contribution", B["B5"].value, con_b)
# 3 start-phase mix
check("start-phase AOV", B["C4"].value, aov_s)
check("start-phase contribution", B["C5"].value, con_s)
check("start-phase break-even", B["C9"].value, float(-(-FIXED // con_s)))
# 4 scenarios
check("conservative result -680", S["H4"].value, -680.00)
check("base result +913.32", S["H5"].value, 913.32, tol=0.15)
check("upside result +3300", S["H6"].value, 3300.00)
# 5 budget
check("budget total 20000", G["B14"].value, 20000)
check("budget check", G["B15"].value, "OK")
check("cap + reserve = capital", G["B26"].value, "OK")
for r in range(22, 26):
    check(f"release cap row {r}", G[f"F{r}"].value, "OK")
# 6 cash flow identities (independent recomputation of M1..M6 using selected=baseline mix)
landed_b = sum((rows[k][1] + rows[k][2]) * m for k, m in zip(order, mix_base))
cash = 20000 - C["B21"].value - 0.10 * (6300 + 1400)
check("M0 closing cash", C["B25"].value, cash)
check("M1 revenue", C["C5"].value, 30 * aov_b)
check("M1 contribution", C["C8"].value, 30 * con_b)
inv = 6300 + 1400 - 0
check("M0 closing inventory", C["B32"].value, inv)
check("M1 COGS", C["C6"].value, 30 * landed_b)
# 7 landed cost example row, by hand: 60 units entry cube
n, up, fr, ins, duty, brk, dfc = 60, 3.00, 40, 2, 0.07, 6, 0.02
cif = n * up + fr + ins
landed_unit = (cif + cif * duty + brk) / (n * (1 - dfc))
check("landed cost example EX-CUBE-ENTRY", L["S5"].value, landed_unit)
net = 9.90
cpu = net - landed_unit - net * 0.03 - 0.35 - 0.50 - net * 0.02 - 0.25
check("landed contribution example", L["AB5"].value, cpu)
check("unquoted row is NO-BUY", L["AE5"].value, "NO-BUY: not a written quotation")
# 8 inventory gates
check("ROP entry cube", I["O4"].value, float(-(-(24 / 30 * 35 + 6) // 1)))
check("entry cube gate (40% 30d, 1.7% defects)", I["V4"].value, "PASS")
check("mid cube gate (22.5%)", I["V5"].value, "WAIT: 30d sell-through under 35%")
check("RC mini gate (50% 60d)", I["V6"].value, "PASS")
check("construction gate (no parts)", I["V7"].value, "HOLD: parts not available")
# 9 ad decisions
check("ad row 1", D["K9"].value, "SCALE: raise cap one step, re-test")
check("ad row 2", D["K10"].value, "HOLD: not enough orders yet")
check("ad row 3", D["K11"].value, "FREEZE: negative after spend")
# 10 no error values anywhere
errs = []
for ws in wb:
    for row in ws.iter_rows():
        for c in row:
            if isinstance(c.value, str) and c.value.startswith(("#", "Err:")):
                errs.append(f"{ws.title}!{c.coordinate}={c.value}")
check("no error cells", len(errs), 0)
# 11 switches
wb2 = recalc(SRC, {("ASSUMPTIONS", "B6"): 0})
want = rows["entry"][0] - sum(rows["entry"][1:]) - 0.10 * (3.00 + 0.80)
check("VAT off: entry cube contribution falls by import VAT", wb2["UNIT_ECON"]["K5"].value, want)
con_unreg = sum((c - 0.10 * (rows[k][1] + rows[k][2])) * m for c, k, m in zip(contrib, order, mix_base))
check("VAT off: baseline contribution/order", wb2["BREAKEVEN"]["B5"].value, con_unreg)
wb3 = recalc(SRC, {("ASSUMPTIONS", "B4"): 2})
check("mix selector 2 drives selected AOV", wb3["BREAKEVEN"]["E4"].value, aov_s)
check("mix selector 2 drives cash flow revenue", wb3["CASHFLOW"]["C5"].value, 30 * aov_s)

fails = [r for r in results if not r[0]]
for ok, name, got, want in results:
    print(("PASS" if ok else "FAIL"), "|", name, "| got", got, "| want", want)
print(f"\n{len(results) - len(fails)}/{len(results)} checks passed")
if errs:
    print("errors:", errs[:20])
print("\nKey outputs")
for lab, ref in [("baseline BE orders", "B9"), ("start-phase BE orders", "C9"), ("baseline RC share of contribution", "B12"),
                 ("baseline crawlers/month at BE", "B13"), ("baseline construction/month at BE", "B14"),
                 ("start-phase AOV", "C4"), ("start-phase contribution", "C5"), ("start-phase crawlers/month at BE", "C13"),
                 ("baseline inventory cash/month at BE", "B16"), ("reserve months", "B17")]:
    print(f"  {lab}: {B[ref].value}")
print("  VAT-unregistered baseline contribution/order:", wb2["BREAKEVEN"]["B5"].value, "BE orders:", wb2["BREAKEVEN"]["B9"].value)
print("  import VAT cash on pools:", G["B18"].value)
for nm, w in (("baseline mix", wb), ("start-phase mix", wb3)):
    c = w["CASHFLOW"]
    print(f"  CASHFLOW [{nm}] closing cash:", [round(c[f'{x}25'].value) for x in "BCDEFGH"])
    print(f"  CASHFLOW [{nm}] closing inventory:", [round(c[f'{x}32'].value) for x in "BCDEFGH"])
    print(f"  CASHFLOW [{nm}] control:", [c[f'{x}27'].value for x in "BCDEFGH"], [c[f'{x}33'].value for x in "BCDEFGH"])
sys.exit(1 if fails else 0)
