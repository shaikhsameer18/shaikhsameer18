"""Builds the Markdown and Excel files for both kits:  python3 grc-lab/source/build.py  (needs openpyxl)"""
import pathlib
from collections import Counter
from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.formatting.rule import CellIsRule, FormulaRule
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.utils import get_column_letter as L
from data import *

LAB = HERE.parent
ISO, DP = LAB / "iso-27001", LAB / "dpdp"
ISO.mkdir(exist_ok=True); DP.mkdir(exist_ok=True)
FICTION = "> **Practice work.** Kestrelpay is a fictional company. Every finding, name and number here is invented.\n"
ICON = {"Implemented": "🟢", "Partial": "🟡", "Missing": "🔴", "Not applicable": "⚪"}
RICON = {"Critical": "🔴", "High": "🟠", "Medium": "🟡", "Low": "🟢"}
sc = lambda p: p[0] * p[1]
def table(head, rows):
    return "\n".join(["| " + " | ".join(head) + " |", "|" + " :-- |" * len(head)] + ["| " + " | ".join(map(str, r)) + " |" for r in rows]) + "\n"
def rate(p): return f"{RICON[rating(sc(p))]} {sc(p)} {rating(sc(p))}"

cnt = Counter(c["status"] for c in CONTROLS)
gaps = [c for c in CONTROLS if "action" in c]
order = {"High": 0, "Medium": 1, "Low": 2}
gaps.sort(key=lambda c: order[c["priority"]])
theme = [(t, *[sum(c["theme"] == t and c["status"] == s for c in CONTROLS) for s in STATUS.values()]) for t in THEMES.values()]
pr = Counter(c["priority"] for c in gaps)
cur, tgt = Counter(rating(sc(r[4])) for r in RISKS), Counter(rating(sc(r[5])) for r in RISKS)
LEV = ["Critical", "High", "Medium", "Low"]

(ISO / "README.md").write_text(f"""# ISO/IEC 27001:2022 gap and risk kit

{FICTION}
**Kestrelpay** is a 120-person payments company in Mumbai. It runs on AWS, builds its own software and uses an outside support team. It wants ISO 27001 certification in 2027.

## The answer in one minute

- **Not ready for a stage 1 audit yet.** There is no internal audit, and there was no Statement of Applicability until this review.
- **{cnt['Implemented']} of {93 - cnt['Not applicable']} applicable controls are in place.** {cnt['Partial']} are partial and {cnt['Missing']} are missing.
- **{pr['High']} gaps are high priority.** Fix admin access, slow patching, real data in test systems and leaver access first.
- **{cur['Critical'] + cur['High']} of {len(RISKS)} risks are High or Critical today.** The plan brings that down to {tgt['Critical'] + tgt['High']}.

## Control status by theme

{table(["Theme", "Implemented", "Partial", "Missing", "Not applicable"], theme)}
## What's inside

| File | Use it to |
| :-- | :-- |
| [Gap assessment](gap-assessment.md) | See what is missing, who owns it and what to do |
| [Risk register](risk-register.md) | See each risk today and after treatment |
| [Risk treatment plan](risk-treatment-plan.md) | Track the actions by due date |
| [Statement of Applicability](statement-of-applicability.md) | Check all 93 Annex A controls |
| [Excel workbook](iso-27001-kit.xlsx) | Edit it: scores, ratings and totals update by themselves |

## How I scored it

- **Status:** *Implemented* means evidence was seen. *Partial* means it exists but has a gap. *Missing* means no evidence.
- **Risk score:** likelihood (1 to 5) × impact (1 to 5). Critical is 16 or more, High is 10 to 15, Medium is 5 to 9, Low is under 5.
- **Control names** are my own short labels. Use the standard itself for the official wording.
""", encoding="utf-8")

(ISO / "gap-assessment.md").write_text(f"""# Gap assessment

{FICTION}
## Management system, clauses 4 to 10

{table(["Clause", "Topic", "Status", "What was found", "Action"], [(a, b, f"{ICON[s]} {s}", n, x or "None") for a, b, s, n, x in CLAUSES])}
## Annex A gaps, highest priority first

{table(["Control", "Topic", "Status", "Finding", "Action", "Owner", "Priority"], [(c["id"], c["name"], f"{ICON[c['status']]} {c['status']}", c["note"], c["action"], c["owner"], c["priority"]) for c in gaps])}""", encoding="utf-8")

(ISO / "risk-register.md").write_text(f"""# Risk register

{FICTION}
{table(["Rating", "Today", "After treatment"], [(f"{RICON[l]} {l}", cur[l], tgt[l]) for l in LEV])}
{table(["ID", "Risk", "Controls", "With no controls", "Today", "After treatment", "Owner"], [(r[0], r[1], r[2], rate(r[3]), rate(r[4]), rate(r[5]), r[8]) for r in RISKS])}""", encoding="utf-8")

(ISO / "risk-treatment-plan.md").write_text(f"""# Risk treatment plan

{FICTION}
{table(["Due", "Risk", "Choice", "Action", "Owner", "Score today", "Target"], [(r[9], f"**{r[0]}** {r[1]}", r[6], r[7], r[8], sc(r[4]), sc(r[5])) for r in sorted(RISKS, key=lambda r: r[9])])}
**Sign-off:** risk owners approve the plan and accept the remaining risk before stage 1.
""", encoding="utf-8")

soa = f"# Statement of Applicability\n\n{FICTION}\n{cnt['Implemented']} implemented, {cnt['Partial']} partial, {cnt['Missing']} missing, {cnt['Not applicable']} not applicable.\n\n"
for k, t in THEMES.items():
    rows = [c for c in CONTROLS if c["theme"] == t]
    soa += f"## {t} controls ({len(rows)})\n\n" + table(["Control", "Topic", "Applies", "Status", "Reason, evidence or gap"], [(c["id"], c["name"], "No" if c["status"] == "Not applicable" else "Yes", f"{ICON[c['status']]} {c['status']}", c["note"]) for c in rows]) + "\n"
soa += "Controls apply because they treat a risk in the [register](risk-register.md), meet a legal or contract duty, or are basic good practice for the scope.\n"
(ISO / "statement-of-applicability.md").write_text(soa, encoding="utf-8")

dc = Counter(d[4] for d in DPDP)
(DP / "README.md").write_text(f"""# DPDP readiness kit

{FICTION}
How ready is Kestrelpay for India's Digital Personal Data Protection Act 2023 and the DPDP Rules 2025?

## The answer in one minute

- **Not ready.** Of {len(DPDP) - dc['Not applicable']} obligations that apply, {dc['Partial']} are partly met and {dc['Missing']} are missing.
- **Biggest exposure:** security safeguards, with a penalty of up to ₹250 crore, and breach reporting, up to ₹200 crore.
- **Time left:** most duties start 18 months after 13 November 2025, in **mid-May 2027**. This plan finishes by 30 April 2027.

## What's inside

| File | Use it to |
| :-- | :-- |
| [Data inventory](data-inventory.md) | See what personal data is held, why and where |
| [Readiness checklist](readiness-checklist.md) | Check each obligation against the Act and Rules |
| [Privacy notice](privacy-notice-template.md) | Copy a short notice for a sign-up page |
| [Breach runbook](breach-runbook.md) | Act in the first 72 hours |
| [Rights request process](rights-request-process.md) | Handle access, correction and erasure |
| [Excel workbook](dpdp-kit.xlsx) | Edit the checklist and use the breach deadline calculator |

## Key dates

| Date | What starts |
| :-- | :-- |
| 13 November 2025 | Rules notified and the Data Protection Board provisions begin |
| 13 November 2026 | Consent Manager registration |
| Mid-May 2027 | Notice, consent, security, breach, retention and rights duties |

## Sources

- [Digital Personal Data Protection Act, 2023 on India Code](https://www.indiacode.nic.in/bitstream/123456789/22037/2/a2023-22.pdf)
- [Phased implementation of the Rules, Delhi Government IT Department](https://it.delhi.gov.in/sites/default/files/IT/generic_multiple_files/annexure-i.pdf)
- [Khaitan & Co summary of the DPDP Rules](https://www.khaitanco.com/sites/default/files/2025-11/ERGO%20-%20Digital%20Personal%20%20Data%20Protection%20Rules%20-%2015%20November%202025.pdf)

Reviewed on 29 December 2026. This is practice work, not legal advice. Check the current text before relying on it.
""", encoding="utf-8")
(DP / "data-inventory.md").write_text(f"# Data inventory\n\n{FICTION}\n" + table(["Activity", "Personal data", "Basis", "Purpose", "Stored in", "Shared with", "Kept for", "Risk"], INVENTORY), encoding="utf-8")
(DP / "readiness-checklist.md").write_text(f"# Readiness checklist\n\n{FICTION}\n" + table(["Obligation", "Act", "Rules", "What it asks for", "Status", "Gap", "Action", "Owner", "Due", "Top penalty"], [(f"**{d[0]}**", d[1], d[2] or "-", d[3], f"{ICON[d[4]]} {d[4]}", d[5], d[6], d[7], d[8], f"₹{d[9]} crore") for d in DPDP]) + "\nPenalties are the maximum in the Schedule to the Act. The Board decides the amount case by case.\n", encoding="utf-8")
(DP / "privacy-notice-template.md").write_text(f"""# Privacy notice: merchant sign-up

{FICTION}
*Show this on its own page before asking for consent. Do not hide it inside terms and conditions.*

---

## Before you sign up

**What we collect and why**

| We collect | So that we can |
| :-- | :-- |
| Name, phone and email | Create your account and contact you about it |
| Business proof and PAN | Verify your business |
| Bank account details | Pay you |

**What you get:** a merchant account that accepts payments.

**Who receives it:** our verification provider and your bank.

**How long we keep it:** while your account is open, and for at least one year after that. Some payment records stay longer where the law requires it.

**Your choices**

- Withdraw consent: *Settings > Privacy > Withdraw consent*. It takes one tap. We cannot run your account without this data, so withdrawing closes it.
- See, correct or erase your data, or name someone to act for you: *Settings > Privacy > My data*
- Ask a question or complain: [name], Data Protection Lead, [email], [phone]
- Not satisfied with our answer? You can complain to the Data Protection Board of India: [link]

**Read this in:** English, हिन्दी, मराठी [add the other languages]

☐ I agree to Kestrelpay using this data for the purposes above.

☐ I would also like product news by email. *(Optional. Leaving this blank does not affect your account.)*

---

**Check before publishing**

- [ ] Both boxes start empty
- [ ] The notice makes sense without opening any other page
- [ ] Every item of data has a purpose
- [ ] The notice version is saved with the consent record
""", encoding="utf-8")
(DP / "breach-runbook.md").write_text(f"""# Personal data breach runbook

{FICTION}
**The clock starts when anyone at Kestrelpay becomes aware of the breach.** Write down that time first.

```mermaid
flowchart LR
  A[Breach noticed] --> B[Contain it and save the logs]
  B --> C{{Personal data affected?}}
  C -- No --> D[Record it and close]
  C -- Yes --> E[Tell the Board without delay]
  E --> F[Tell affected people without delay]
  F --> G[Full report to the Board within 72 hours]
  G --> H[Fix the cause and review]
```

| When | Do this | Who |
| :-- | :-- | :-- |
| **Hour 0** | Log the time. Contain the breach. Save logs before changing anything | SOC Lead |
| **Within 1 hour** | Call the Data Protection Lead, CISO and Legal Counsel | SOC Lead |
| **Within 6 hours** | Report to CERT-In if it is a reportable cyber incident | CISO |
| **Without delay** | Tell the Board what happened, when, where, how much and the likely impact | Data Protection Lead |
| **Without delay** | Tell each affected person | Data Protection Lead |
| **Within 72 hours** | Send the Board the detailed report | Data Protection Lead |
| **Within 2 weeks** | Hold a review and log every action | CISO |

If 72 hours is not enough, ask the Board in writing for more time before the deadline.

## Message to affected people

> **Subject: Your Kestrelpay data was involved in a security incident**
>
> On [date and time], someone gained access to [system] without permission. This included your [exact data].
>
> **What this could mean for you:** [likely effect, in plain words]
>
> **What we have done:** [steps taken]
>
> **What you should do now:** [steps, such as changing your password]
>
> **Questions?** Contact [name] at [email] or [phone].
>
> We are sorry this happened.

## What the 72-hour report covers

- [ ] What happened and why
- [ ] What has been done, or will be done, to reduce harm
- [ ] What is known about who caused it
- [ ] Steps to stop it happening again
- [ ] A report on the messages sent to affected people
""", encoding="utf-8")
(DP / "rights-request-process.md").write_text(f"""# Rights request process

{FICTION}
| Right | Act | What the person gets |
| :-- | :-- | :-- |
| Access | s. 11 | A summary of their data, how it is used and who received it |
| Correction and updating | s. 12 | Wrong or incomplete data fixed |
| Erasure | s. 12 | Data deleted, unless it must be kept for the purpose or by law |
| Grievance | s. 13 | An answer to their complaint, within 90 days at most |
| Nomination | s. 14 | Someone to act for them after death or incapacity |

## Steps

| Step | Kestrelpay target | Check |
| :-- | :-- | :-- |
| 1. Log the request | Same day | ID, date, right and channel recorded |
| 2. Confirm who is asking | 2 days | Use the existing login. Do not ask for extra documents unless there is doubt |
| 3. Find the data | 7 days | Search every system in the [data inventory](data-inventory.md) |
| 4. Check what must be kept | 9 days | Legal Counsel notes the reason |
| 5. Act, and tell processors to act | 15 days | Processor replies saved |
| 6. Reply in plain language | 15 days | Say what was done, what was refused and why |
| 7. Close and save evidence | 16 days | Ready for the Board if asked |

The targets are Kestrelpay's own and stay well inside the 90-day limit for grievances.
""", encoding="utf-8")

(LAB / "README.md").write_text(f"""# GRC Lab

Practice GRC work you can open, check and reuse. Both kits cover **Kestrelpay**, a fictional payments company, so no client information appears anywhere.

| Kit | What it answers |
| :-- | :-- |
| **[ISO 27001 gap and risk kit](iso-27001/)** | Is the company ready for certification, and what should it fix first? |
| **[DPDP readiness kit](dpdp/)** | Can it meet India's data protection law by May 2027? |

The documents and spreadsheets come from one source file, so the numbers always match. To rebuild them, run `python3 grc-lab/source/build.py`.
""", encoding="utf-8")

# ---------- Excel ----------
HEAD, INK = PatternFill("solid", fgColor="1B1A17"), "1B1A17"
thin = Border(bottom=Side(style="thin", color="E0D8C6"))
FILL = {"Implemented": "CFEBDD", "Partial": "FBE7B2", "Missing": "F6C9C1", "Not applicable": "E8E6E0", "Critical": "F6C9C1", "High": "FAD9B8", "Medium": "FBE7B2", "Low": "CFEBDD"}
def sheet(wb, title, head, rows, widths, note=None):
    ws = wb.create_sheet(title); r0 = 1
    if note:
        ws["A1"] = note; ws["A1"].font = Font(name="Calibri", italic=True, color="6A6355"); r0 = 3
    for j, h in enumerate(head, 1):
        c = ws.cell(r0, j, h); c.font = Font(name="Calibri", bold=True, color="FFFFFF"); c.fill = HEAD; c.alignment = Alignment(vertical="center", wrap_text=True)
    for i, r in enumerate(rows, r0 + 1):
        for j, v in enumerate(r, 1):
            c = ws.cell(i, j, v); c.alignment = Alignment(vertical="top", wrap_text=True); c.border = thin; c.font = Font(name="Calibri", color=INK)
    for j, w in enumerate(widths, 1): ws.column_dimensions[L(j)].width = w
    ws.freeze_panes = ws.cell(r0 + 1, 3 if len(head) > 4 else 1); ws.auto_filter.ref = f"A{r0}:{L(len(head))}{r0 + len(rows)}"
    ws.sheet_view.showGridLines = False
    ws.page_setup.orientation = "landscape"; ws.page_setup.fitToWidth = 1; ws.page_setup.fitToHeight = 0; ws.sheet_properties.pageSetUpPr.fitToPage = True
    return ws, r0 + 1, r0 + len(rows)
def colour(ws, rng, keys):
    for k in keys: ws.conditional_formatting.add(rng, CellIsRule(operator="equal", formula=[f'"{k}"'], fill=PatternFill("solid", bgColor=FILL[k])))
def pick(ws, rng, opts):
    dv = DataValidation(type="list", formula1='"' + ",".join(map(str, opts)) + '"', allow_blank=False); ws.add_data_validation(dv); dv.add(rng)
def cover(wb, title, sub):
    ws = wb.active; ws.title = "Summary"; ws.sheet_view.showGridLines = False
    ws["A1"], ws["A2"] = title, sub
    ws["A1"].font = Font(name="Calibri", bold=True, size=18, color=INK); ws["A2"].font = Font(name="Calibri", italic=True, color="6A6355")
    ws.column_dimensions["A"].width = 34
    for x in "BCDEFG": ws.column_dimensions[x].width = 16
    return ws
def block(ws, r, head, rows):
    for j, h in enumerate(head, 1):
        c = ws.cell(r, j, h); c.font = Font(name="Calibri", bold=True, color="FFFFFF"); c.fill = HEAD
    for i, row in enumerate(rows, r + 1):
        for j, v in enumerate(row, 1): c = ws.cell(i, j, v); c.border = thin; c.font = Font(name="Calibri", color=INK)
    return r + len(rows) + 2

SUB = "Practice work. Kestrelpay is fictional. Totals update when you edit the other sheets."
wb = Workbook(); s = cover(wb, "ISO/IEC 27001:2022 gap and risk kit", SUB)
st = list(STATUS.values())
ws, a, b = sheet(wb, "Controls", ["Control", "Theme", "Topic", "Status", "Evidence or gap", "Action", "Owner", "Priority"], [(c["id"], c["theme"], c["name"], c["status"], c["note"], c.get("action"), c.get("owner"), c.get("priority")) for c in CONTROLS], [9, 16, 30, 16, 48, 48, 22, 11])
for r in range(a, b + 1): ws.cell(r, 1).number_format = "@"
colour(ws, f"D{a}:D{b}", st); pick(ws, f"D{a}:D{b}", st); pick(ws, f"H{a}:H{b}", ["High", "Medium", "Low"])
r = block(s, 4, ["Controls by theme"] + st + ["Total"], [[t] + [f"=COUNTIFS(Controls!$B${a}:$B${b},$A{5+i},Controls!$D${a}:$D${b},{L(j)}$4)" for j in range(2, 6)] + [f"=SUM(B{5+i}:E{5+i})"] for i, t in enumerate(THEMES.values())] + [["All"] + [f"=SUM({L(j)}5:{L(j)}8)" for j in range(2, 7)]])
s.cell(r - 1, 1, "In place, of applicable controls"); s.cell(r - 1, 2, "=B9/(F9-E9)").number_format = "0%"; r += 1
ws, a, b = sheet(wb, "Clauses", ["Clause", "Topic", "Status", "What was found", "Action"], CLAUSES, [14, 36, 16, 52, 52]); colour(ws, f"C{a}:C{b}", st); pick(ws, f"C{a}:C{b}", st[:3])
rows = []
for i, x in enumerate(RISKS, 2):
    f = lambda c: f'=IF({c}{i}>=16,"Critical",IF({c}{i}>=10,"High",IF({c}{i}>=5,"Medium","Low")))'
    rows.append([x[0], x[1], x[2], *x[3], f"=D{i}*E{i}", f("F"), *x[4], f"=H{i}*I{i}", f("J"), *x[5], f"=L{i}*M{i}", f("N"), x[6], x[7], x[8], x[9]])
ws, a, b = sheet(wb, "Risks", ["ID", "Risk", "Controls", "No controls: likelihood", "No controls: impact", "Score", "Rating", "Today: likelihood", "Today: impact", "Score", "Rating", "Target: likelihood", "Target: impact", "Score", "Rating", "Choice", "Action", "Owner", "Due"], rows, [7, 42, 16] + [11, 11, 8, 10] * 3 + [11, 44, 20, 12])
import datetime as dt
for r_ in range(a, b + 1): c = ws.cell(r_, 19); c.value = dt.date.fromisoformat(c.value); c.number_format = "dd mmm yyyy"
for col in "GKO": colour(ws, f"{col}{a}:{col}{b}", LEV)
for rng in ("D{}:E{}", "H{}:I{}", "L{}:M{}"): pick(ws, rng.format(a, b), [1, 2, 3, 4, 5])
r = block(s, r, ["Risks by rating", "Today", "After treatment"], [[l, f"=COUNTIF(Risks!$K${a}:$K${b},$A{r+1+i})", f"=COUNTIF(Risks!$O${a}:$O${b},$A{r+1+i})"] for i, l in enumerate(LEV)])
wb.save(ISO / "iso-27001-kit.xlsx")

wb = Workbook(); s = cover(wb, "DPDP readiness kit", SUB)
ws, a, b = sheet(wb, "Checklist", ["Obligation", "Act", "Rules", "What it asks for", "Status", "Gap", "Action", "Owner", "Due", "Top penalty (₹ crore)"], DPDP, [24, 15, 10, 46, 16, 40, 42, 22, 13, 14]); colour(ws, f"E{a}:E{b}", st); pick(ws, f"E{a}:E{b}", st)
for r_ in range(a, b + 1):
    c = ws.cell(r_, 9)
    if c.value != "Ongoing": c.value = dt.date.fromisoformat(c.value); c.number_format = "dd mmm yyyy"
r = block(s, 4, ["Obligations by status", "Count"], [[x, f"=COUNTIF(Checklist!$E${a}:$E${b},$A{5+i})"] for i, x in enumerate(st)])
s.cell(r, 1, "Open actions due by"); s.cell(r, 2, f"=MAX(Checklist!I{a}:I{b})").number_format = "dd mmm yyyy"
sheet(wb, "Data inventory", ["Activity", "Personal data", "Basis", "Purpose", "Stored in", "Shared with", "Kept for", "Risk"], INVENTORY, [22, 40, 28, 40, 16, 24, 32, 9])
w = wb.create_sheet("Breach clock"); w.sheet_view.showGridLines = False; w.column_dimensions["A"].width = 46; w.column_dimensions["B"].width = 26; w.column_dimensions["C"].width = 56
w["A1"] = "Breach deadline calculator"; w["A1"].font = Font(name="Calibri", bold=True, size=16)
w["A3"], w["B3"], w["C3"] = "When did you become aware?", dt.datetime(2027, 6, 1, 10, 0), "Change this cell. The value shown is an example."
w["A5"], w["B5"], w["C5"] = "Tell the Board and affected people", "Without delay", "Section 8(6) and Rule 7"
w["A6"], w["B6"], w["C6"] = "Report to CERT-In, if reportable", "=B3+6/24", "Six hours, under the CERT-In Directions of 2022"
w["A7"], w["B7"], w["C7"] = "Detailed report to the Board", "=B3+72/24", "72 hours, unless the Board allows longer"
for x in ("B3", "B6", "B7"): w[x].number_format = "ddd dd mmm yyyy, hh:mm"; w[x].font = Font(name="Calibri", bold=True); w[x].alignment = Alignment(horizontal="left")
w["B3"].fill = PatternFill("solid", fgColor="FBE7B2"); w["B3"].font = Font(name="Calibri", bold=True, color="0000FF")
wb.save(DP / "dpdp-kit.xlsx")
print(dict(cnt), dict(pr), dict(cur), dict(tgt), dict(dc), "all due by", max(d[8] for d in DPDP if d[8] != "Ongoing"))
