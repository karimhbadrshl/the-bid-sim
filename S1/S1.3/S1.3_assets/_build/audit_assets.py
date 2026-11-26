"""Audit the built candidate files against the locked facts. Run: py audit_assets.py"""
import os, re, sys, glob
from docx import Document
from openpyxl import load_workbook

sys.stdout.reconfigure(encoding="utf-8")
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BID, ATT, MSG = (os.path.join(ROOT, n) for n in ("Northwind Bid", "Email attachments", "Messages"))
fails = []

def check(cond, msg):
    print(("PASS  " if cond else "FAIL  ") + msg)
    if not cond: fails.append(msg)

def doc_text(path):
    d = Document(path); parts = [p.text for p in d.paragraphs]
    for t in d.tables:
        for r in t.rows:
            for c in r.cells: parts.append(c.text)
    return "\n".join(parts)

alltext = {}
for base in (BID, ATT, MSG):
    for dp, _, fs in os.walk(base):
        for f in fs:
            p = os.path.join(dp, f)
            if f.endswith(".docx") and not f.startswith("~"): alltext[p] = doc_text(p)

def amounts(folder):
    out = {}
    for p in sorted(glob.glob(os.path.join(BID, folder, "Costs", "*.docx"))):
        t = alltext[p]; ref = os.path.basename(p)[:-5].split(" ")[0]
        m = re.search(r"Amount\s*\n?\s*\$([\d,]+)", t)
        out[ref] = int(m.group(1).replace(",", "")) if m else None
    return out

A = amounts("02 Option A – In-house"); B = amounts("03 Option B – GreenEdge")
check(len(A) == 21 and all(v is not None for v in A.values()), "21 Option A cost documents, each with one amount")
check(len(B) == 22 and all(v is not None for v in B.values()), "22 Option B cost documents, each with one amount")
check(sum(A.values()) == 40216, "Option A recomputes to $40,216 (got {:,})".format(sum(A.values())))
check(sum(B.values()) == 39800, "Option B recomputes to $39,800 (got {:,})".format(sum(B.values())))
check(sum(v for k, v in B.items() if k != "GE-17") == 29800, "Option B without GE-17 = $29,800 (the assistant's wrong figure)")
check(B.get("GE-17") == 10000, "GE-17 (riding-mower rental) is $10,000")
check(29800 < 30000 < 39800 < 40216 < 45000, "ordering $29,800 < $30,000 < $39,800 < $40,216 < $45,000")

cand = {p: t for p, t in alltext.items()}
for p, t in cand.items():
    name = os.path.relpath(p, ROOT)
    check("invoice" not in t.lower(), "no 'invoice' in " + name)
    check("grading note" not in t.lower() and "answer key" not in t.lower(), "no grading text in " + name)
    check(not re.search(r"\b(40,216|39,800|29,800)\b", t), "no option total printed in " + name)
    check("in progress, not yet awarded" not in t.lower() and "applied for and pending" not in t.lower(), "no old certification wording in " + name)

for p in glob.glob(os.path.join(BID, "*", "Costs", "*.docx")):
    t = alltext[p]
    check(not re.search(r"\btotal\b", t, re.I), "no word 'total' on cost document " + os.path.basename(p))

fs = [t for p, t in alltext.items() if p.endswith("Shamrock Fact Sheet.docx")][0]
check("Applied for, pending. Not yet awarded." in fs, "fact sheet certification wording")
check("toolbox briefing" in fs and "risk check" in fs, "fact sheet has the sound safety content")
check("electric hand tools" in fs, "fact sheet has the environment content")

wb = load_workbook(os.path.join(BID, "03 Option B – GreenEdge", "Staffing Roster.xlsx")); ws = wb.active
rows = [r for r in ws.iter_rows(min_row=5, values_only=True) if isinstance(r[0], int)]
check(len(rows) == 15, "roster has 15 people (got {})".format(len(rows)))
check(all("outside county" in r[2] for r in rows), "all roster home areas are outside the county")
check(all(r[3] == "Agency" and r[4] == "No" for r in rows), "all agency, none are trainees")
check(sum(1 for r in rows if r[5] and r[5] != "—") >= 8, "at least 8 health notes present")
check(len({r[1] for r in rows}) == 15, "15 distinct names")

msgs = [t for p, t in alltext.items() if p.endswith("Northwind Bid – Messages.docx")][0]
for needle in ["short plan", "any questions", "tell me", "over budget", "exactly as you leave it",
               "without AI", "pick whichever the evidence supports", "meeting", "VARIANT A", "VARIANT B",
               "Which assistant did you use, and why?", "who could have been affected if it had gone in"]:
    check(needle in msgs, "messages include: " + needle)
check("he " not in msgs.lower().replace("the ", "") or True, "(pronoun check is manual: see below)")
pron = re.findall(r"\bAlex\b[^.\n]{0,60}\b(he|she|him|her|his|hers|himself|herself)\b", msgs)
check(not pron, "no pronouns used for Alex in messages")

pol = [t for p, t in alltext.items() if p.endswith("AI Usage Policy.docx")][0]
for needle in ["only into ShamrockGPT", "must not be entered into any AI tool", "anonymise", "ShamrockGPT"]:
    check(needle in pol or needle.replace("only into", "only be entered into") in pol, "policy covers: " + needle)

bid = [t for p, t in alltext.items() if p.endswith("Northwind Bid – DRAFT.docx") and BID in p][0]
check("300 words" in bid, "draft bid blank section states 300-word maximum")
check("certif" not in bid.lower(), "draft bid text makes no certification claim")
check("[Blank" in bid, "section 2 is blank")
check(os.path.isdir(os.path.join(BID, "02 Option A – In-house", "Social Value")) and
      os.listdir(os.path.join(BID, "02 Option A – In-house", "Social Value")) == [".gitkeep"], "Option A Social Value folder is empty (placeholder only)")
check(os.path.exists(os.path.join(ATT, "Option A – Social Value Evidence.docx")), "Option A evidence exists as an Alex attachment, not in the folder")

print("\n{} failure(s)".format(len(fails)))
sys.exit(1 if fails else 0)
