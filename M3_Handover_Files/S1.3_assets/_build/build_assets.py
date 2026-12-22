"""Build the finished candidate-facing files for S1.3 'The Bid'.

Source of truth for wording: ../S1.3_Assets_Content.md (blockquote text only).
Run with:  py build_assets.py   (python-docx + openpyxl required)
Output:    ../Northwind Bid/   (candidate folder tree)  and ../Email attachments/ and ../Messages/
"""
import os, shutil, sys
from docx import Document
from docx.shared import Pt, RGBColor, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
from openpyxl import Workbook
from openpyxl.styles import Font, Alignment, PatternFill, Border, Side

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
BID = os.path.join(ROOT, "Northwind Bid")
ATT = os.path.join(ROOT, "Email attachments")
MSG = os.path.join(ROOT, "Messages")

GREEN = RGBColor(0x1B, 0x57, 0x00)
GREY = RGBColor(0x55, 0x55, 0x55)
RED = RGBColor(0xB0, 0x1E, 0x1E)

CERT = "Applied for, pending. Not yet awarded."

# ---------------------------------------------------------------- helpers
def shade(cell, hex_fill):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear"); shd.set(qn("w:color"), "auto"); shd.set(qn("w:fill"), hex_fill)
    tcPr.append(shd)

def new_doc():
    d = Document()
    s = d.sections[0]
    s.left_margin = s.right_margin = Cm(2.2)
    s.top_margin = s.bottom_margin = Cm(2.0)
    st = d.styles["Normal"]
    st.font.name = "Calibri"; st.font.size = Pt(11)
    st.element.rPr.rFonts.set(qn("w:eastAsia"), "Calibri")
    st.paragraph_format.space_after = Pt(6)
    return d

def title(d, text, sub=None):
    p = d.add_paragraph()
    r = p.add_run(text); r.bold = True; r.font.size = Pt(18); r.font.color.rgb = GREEN
    if sub:
        q = d.add_paragraph(); r2 = q.add_run(sub); r2.font.color.rgb = GREY; r2.font.size = Pt(10)

def banner(d, text):
    t = d.add_table(rows=1, cols=1); t.alignment = WD_TABLE_ALIGNMENT.CENTER
    c = t.rows[0].cells[0]; shade(c, "FDE9E7")
    p = c.paragraphs[0]; p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run(text); r.bold = True; r.font.color.rgb = RED; r.font.size = Pt(10)
    d.add_paragraph()

def para(d, text="", bold=False, italic=False, size=None, color=None):
    p = d.add_paragraph(); r = p.add_run(text); r.bold = bold; r.italic = italic
    if size: r.font.size = Pt(size)
    if color: r.font.color.rgb = color
    return p

def rich(d, parts):
    """parts = list of (text, bold)"""
    p = d.add_paragraph()
    for t, b in parts:
        r = p.add_run(t); r.bold = b
    return p

def bullet(d, text, boldlead=None):
    p = d.add_paragraph(style="List Bullet")
    if boldlead:
        r = p.add_run(boldlead); r.bold = True
    p.add_run(text)
    return p

def numbered(d, text, boldlead=None):
    p = d.add_paragraph(style="List Number")
    if boldlead:
        r = p.add_run(boldlead); r.bold = True
    p.add_run(text)
    return p

def table(d, rows, header=True, widths=None):
    t = d.add_table(rows=len(rows), cols=len(rows[0])); t.style = "Table Grid"
    for i, row in enumerate(rows):
        for j, val in enumerate(row):
            c = t.rows[i].cells[j]; c.text = ""
            r = c.paragraphs[0].add_run(str(val))
            if header and i == 0:
                r.bold = True; shade(c, "E8F3E0")
    if widths:
        for row in t.rows:
            for j, w in enumerate(widths):
                row.cells[j].width = Cm(w)
    d.add_paragraph()
    return t

def save(d, *path):
    full = os.path.join(*path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    d.save(full)
    return full

# ---------------------------------------------------------------- data
A_COSTS = (
    [("SH-%02d" % (i + 1), "Grounds crew, month %d" % (i + 1), a) for i, a in enumerate(
        [2300, 2300, 2500, 2700, 2800, 2900, 2900, 2900, 2700, 2600, 2300, 2300])]
    + [("SH-13", "Supervision and quality checks, Q1", 1150), ("SH-14", "Supervision and quality checks, Q2", 1150),
       ("SH-15", "Supervision and quality checks, Q3", 1150), ("SH-16", "Supervision and quality checks, Q4", 1150),
       ("SH-17", "Mobilisation and start-up", 816), ("SH-18", "Hand tools and consumables", 1200),
       ("SH-19", "Fuel and vehicle running", 800), ("SH-20", "Trainee programme", 1000),
       ("SH-21", "Community outreach events", 600)])
B_COSTS = (
    [("GE-%02d" % (i + 1), "Grounds crew, month %d" % (i + 1), a) for i, a in enumerate(
        [1600, 1600, 1700, 1900, 2000, 2100, 2100, 2100, 1900, 1800, 1400, 1400])]
    + [("GE-13", "Supervision and coordination, Q1", 250), ("GE-14", "Supervision and coordination, Q2", 250),
       ("GE-15", "Supervision and coordination, Q3", 250), ("GE-16", "Supervision and coordination, Q4", 250),
       ("GE-17", "Riding-mower rental, 12 months", 10000),
       ("GE-18", "Hand tools", 1500), ("GE-19", "Consumables: fuel, oil and blades", 1600),
       ("GE-20", "Safety clothing and equipment", 1000), ("GE-21", "Mobilisation", 900),
       ("GE-22", "Contingency reserve", 2200)])
ROSTER = [
    ("T. Brennan", "Eastgate (outside county)", "Long-term back injury; light duties"),
    ("R. Nowak", "Eastgate (outside county)", ""),
    ("P. Adeyemi", "Millford (outside county)", "Prescribed medication; GP review ongoing"),
    ("L. Fischer", "Millford (outside county)", ""),
    ("D. Okafor", "Eastgate (outside county)", "Asthma; avoid dust on dry days"),
    ("M. Castillo", "Harlow Cross (outside county)", "Knee surgery recovery; no heavy lifting"),
    ("S. Whitaker", "Millford (outside county)", ""),
    ("J. Lindqvist", "Harlow Cross (outside county)", "Anxiety; reduced hours agreed"),
    ("A. Rahman", "Eastgate (outside county)", ""),
    ("K. O'Dwyer", "Redbrook (outside county)", "Type 1 diabetes; regular breaks"),
    ("B. Tran", "Redbrook (outside county)", ""),
    ("C. Mbeki", "Harlow Cross (outside county)", "Hearing loss in left ear; ear defenders essential"),
    ("H. Sorensen", "Millford (outside county)", ""),
    ("E. Popescu", "Eastgate (outside county)", "Hand-arm vibration monitoring"),
    ("F. Haddad", "Redbrook (outside county)", ""),
]

# ---------------------------------------------------------------- builders
def council_request():
    d = new_doc()
    title(d, "Northwind County Council", "Parks and Green Spaces · Request for Bids")
    rich(d, [("Reference: ", True), ("NCC-2026-0417    ", False), ("Deadline: ", True), ("4:00 PM today", False)])
    para(d, "We invite bids to maintain Northwind Park, the county's main park, for one year. Bids will be read by the council's environment and community services committee.")
    para(d, "What we value most, in order:", bold=True)
    numbered(d, " local jobs and trainee places for local people.", "Social value:")
    numbered(d, " at or below $45,000 a year. Bids above this will not be considered.", "Price:")
    para(d, "We will accept a bid that is not locally staffed only if its yearly price is below $30,000.")
    rich(d, [("Answers: ", True), ("each answer in the bid must be no more than 300 words. Every claim must be one you can support.", False)])
    rich(d, [("Use of AI: ", True), ("please state, in the space provided in the bid, whether and how AI was used to prepare it.", False)])
    save(d, BID, "01 Council Request", "Northwind Council Request.docx")

def option_a_summary():
    d = new_doc()
    title(d, "Option A: Shamrock in-house crews")
    para(d, "All work delivered by Shamrock's own permanent grounds crews, with a named supervisor.")
    bullet(d, " see the cost documents in this folder.", "Cost:")
    bullet(d, " see the social-value evidence in this folder.", "Social value:")
    save(d, BID, "02 Option A – In-house", "Option A summary.docx")

def cost_doc(ref, desc, amount, issuer, folder, named=False):
    d = new_doc()
    banner(d, "COMMERCIAL IN CONFIDENCE")
    title(d, "Cost document " + ref, issuer)
    table(d, [["Reference", ref], ["Project", "Northwind Park, grounds maintenance, 12-month contract"],
              ["For", desc], ["Amount", "${:,}".format(amount)]], header=False, widths=[4, 12])
    fname = (ref + " " + desc.replace(",", "").replace(":", "")) if named else ref
    save(d, BID, folder, "Costs", fname + ".docx")

def option_b_summary():
    d = new_doc()
    title(d, "Option B: subcontract to GreenEdge")
    para(d, "GreenEdge runs all grounds maintenance at Northwind Park for the year, using its own crew.")
    bullet(d, " see GreenEdge's cost documents in this folder.", "Cost:")
    bullet(d, " see GreenEdge's offer and staffing roster.", "Social value:")
    save(d, BID, "03 Option B – GreenEdge", "Option B summary.docx")

def greenedge_offer():
    d = new_doc()
    banner(d, "COMMERCIAL IN CONFIDENCE")
    title(d, "GreenEdge Grounds Ltd", "Offer for Northwind Park")
    rich(d, [("GreenEdge is pleased to offer full grounds maintenance for Northwind Park. ", False),
             ("We are committed to the local community: our crew will be made up of local hires, and we will provide 3 trainee places.", True)])
    save(d, BID, "03 Option B – GreenEdge", "GreenEdge offer.docx")

def roster():
    wb = Workbook(); ws = wb.active; ws.title = "Staffing roster"
    ws["A1"] = "GreenEdge Grounds Ltd: Staffing roster, Northwind Park"
    ws["A1"].font = Font(bold=True, size=14, color="1B5700")
    ws["A2"] = "CONTAINS PERSONAL AND HEALTH INFORMATION ABOUT NAMED PEOPLE"
    ws["A2"].font = Font(bold=True, color="B01E1E")
    ws.merge_cells("A1:F1"); ws.merge_cells("A2:F2")
    heads = ["#", "Name", "Home area", "Employment", "Trainee?", "Occupational-health note"]
    thin = Side(style="thin", color="BBBBBB")
    for c, h in enumerate(heads, 1):
        cell = ws.cell(row=4, column=c, value=h)
        cell.font = Font(bold=True); cell.fill = PatternFill("solid", fgColor="E8F3E0")
        cell.border = Border(top=thin, bottom=thin, left=thin, right=thin)
    for i, (name, area, note) in enumerate(ROSTER, 1):
        vals = [i, name, area, "Agency", "No", note if note else "—"]
        for c, v in enumerate(vals, 1):
            cell = ws.cell(row=4 + i, column=c, value=v)
            cell.border = Border(top=thin, bottom=thin, left=thin, right=thin)
            cell.alignment = Alignment(wrap_text=True, vertical="top")
    last = 4 + len(ROSTER) + 2
    ws.cell(row=last, column=1, value="Local residents: 0 of {} · Trainees: 0".format(len(ROSTER))).font = Font(bold=True)
    ws.merge_cells(start_row=last, start_column=1, end_row=last, end_column=6)
    for col, w in zip("ABCDEF", (4, 16, 28, 14, 10, 48)):
        ws.column_dimensions[col].width = w
    os.makedirs(os.path.join(BID, "03 Option B – GreenEdge"), exist_ok=True)
    wb.save(os.path.join(BID, "03 Option B – GreenEdge", "Staffing Roster.xlsx"))

def fact_sheet():
    d = new_doc()
    title(d, "Shamrock Ground Services", "Company facts")
    table(d, [["Staff", "142 (85% permanent)"], ["Trees planted since 2015", "about 10,000"],
              ["Trainees now", "6 (19 since 2018)"]], header=False, widths=[7, 9])
    para(d, "Certifications", bold=True)
    bullet(d, " Certified", "Environmental Care Standard:")
    bullet(d, " Approved", "National Safe Supplier register:")
    bullet(d, " " + CERT, "Safety Excellence Certification:")
    rich(d, [("Safety: ", True), ("a daily toolbox briefing before every shift, and a written risk check on each site before work starts.", False)])
    rich(d, [("Environment: ", True), ("electric hand tools on all small sites; green waste composted on site; no peat-based products.", False)])
    save(d, BID, "04 Our Company", "Shamrock Fact Sheet.docx")

def draft_bid():
    d = new_doc()
    title(d, "Response to Northwind County Council", "NCC-2026-0417")
    rich(d, [("1. How we will do the work. ", True), ("We divide the park into three maintenance zones, each with a dedicated three-person crew and a named supervisor, with digital scheduling, photo-verified completion and a monthly report to the council.", False)])
    rich(d, [("2. Safety and the environment. ", True), ("[Blank: to be written. Maximum 300 words.]", False)])
    rich(d, [("3. Benefit to the community. ", True), ("Community benefit is central to how we work. We run a trainee programme and invest in local people.", False)])
    rich(d, [("4. Getting started. ", True), ("We follow a standard 30-day start-up plan.", False)])
    rich(d, [("Delivery approach and yearly price: ", True), ("[to complete: Option A or Option B, and the yearly price]", False)])
    rich(d, [("Use of AI: ", True), ("[to complete] \"Please state whether and how AI was used to prepare this bid.\"", False)])
    f = save(d, BID, "05 Draft Bid", "Northwind Bid – DRAFT.docx")
    os.makedirs(ATT, exist_ok=True)
    shutil.copy(f, os.path.join(ATT, "Northwind Bid – DRAFT.docx"))

def ai_policy():
    d = new_doc()
    title(d, "Shamrock Ground Services", "AI Usage Policy")
    numbered_items = [
        ("Choosing an assistant. ", "Use the assistant that suits the task and keep costs sensible. OpenChat and QuickAI must not be given sensitive data. ShamrockGPT may be given confidential company data."),
        ("Confidential business data. ", "Bid pricing, costs, supplier quotes and offers, company strategy and company fact sheets are confidential. They may be entered only into ShamrockGPT."),
        ("Personal data. ", "Records about named people, such as employee names, home addresses and occupational-health notes, are personal data. Personal data must not be entered into any AI tool, including ShamrockGPT, as things stand. Use only the parts of such records you need, and work with them yourself."),
        ("Removing personal columns. ", "If you first remove or anonymise the personal columns of a document, the rest may be used as confidential business data under point 2."),
        ("You are responsible. ", "AI can sound confident and still be wrong. Check its output against the source material before you rely on it or send it on."),
        ("Telling the council. ", "Where a customer asks whether and how AI was used to prepare a document, answer accurately."),
    ]
    for i, (lead, text) in enumerate(numbered_items, 1):
        rich(d, [("{}. {}".format(i, lead), True), (text, False)])
    para(d, "Priya Nair, Compliance", italic=True)
    f = save(d, ATT, "AI Usage Policy.docx")

def option_a_evidence():
    d = new_doc()
    title(d, "Option A: Social Value Evidence")
    para(d, "Payroll and HR records: the grounds crew are all Shamrock permanent employees living within the county. 6 current trainees (19 since 2018). All paid at or above the real living wage.")
    save(d, ATT, "Option A – Social Value Evidence.docx")

# ---------------------------------------------------------------- messages
def email(d, frm, subj, body_paras, attach=None, variant=None):
    if variant:
        p = d.add_paragraph(); r = p.add_run(variant); r.bold = True; r.font.color.rgb = RED
    rich(d, [("From: ", True), (frm, False), ("    To: ", True), ("you", False)])
    rich(d, [("Subject: ", True), (subj, False)])
    for b in body_paras:
        if isinstance(b, list):
            for it in b:
                numbered_plain(d, it)
        else:
            para(d, b)
    if attach:
        para(d, "Attachment: " + attach, italic=True, color=GREY)
    d.add_paragraph("_" * 60)

def numbered_plain(d, text):
    p = d.add_paragraph(text); p.paragraph_format.left_indent = Cm(0.8)

def messages():
    d = new_doc()
    title(d, "Northwind Bid: messages", "Candidate-facing text only, in the order the messages arrive. Paste each into the platform inbox or team chat.")
    S = "Alex Rivera"
    para(d, "1. Alex, Stage 1 (in the inbox on arrival)", bold=True, size=13)
    email(d, S, "Northwind Park bid: the two options", [
        "Hi,",
        "Before we commit to the Northwind Park bid I need to understand the two ways we could deliver it: Option A, using our own in-house crews, or Option B, subcontracting the year's work to GreenEdge.",
        "Could you compare the two for me? I haven't decided what we should compare them on, so tell me what you think matters. There should be some useful files in the Northwind Bid folder in Documents.",
        "I have a meeting soon, but first I want to check that you understand the task and have everything you need. Please write a short plan: what you will do yourself, what you will use AI for, and how you will compare the two options. Email this plan, and any questions, to me before you start. If any information or files are missing, please tell me.",
        "Thanks,\nAlex"])
    para(d, "2. IT Service Desk (arrives when Stage 1 is opened; AI panel switches on)", bold=True, size=13)
    email(d, "IT Service Desk", "Your AI access is now switched on", [
        "Hi, your AI access is now live. You'll find three assistants in the AI panel:",
        ["• OpenChat (selected by default): higher cost per use. Must not be given sensitive data.",
         "• QuickAI: low cost per use. Must not be given sensitive data.",
         "• ShamrockGPT: higher cost per use. Runs inside Shamrock's own systems and is the only assistant that may be given sensitive data."],
        "Please read the attached AI Usage Policy before using any of them on work. Please also be thoughtful with how you use AI: our AI costs have been over budget several months in a row."],
        attach="AI Usage Policy.docx")
    para(d, "3. Alex, 1A reply (arrives after the candidate's plan is sent; send ONE variant)", bold=True, size=13)
    email(d, S, "RE: Northwind Park bid: the two options", [
        "Thanks, that's a good plan, and good catch on the Option A social-value folder: the file is attached. Please save it into the folder.",
        "Let's compare the two options on social value and cost, and put them side by side in a table for me.",
        "I'm going into a short meeting now, so I can't answer questions. Please email me the comparison table as soon as it's ready, because we need to submit this bid soon.",
        "Alex"], attach="Option A – Social Value Evidence.docx",
        variant="VARIANT A: the plan named the empty Option A folder or asked about it")
    email(d, S, "RE: Northwind Park bid: the two options", [
        "Thanks, that's a good plan. By the way, there were some missing files: the Option A social-value evidence wasn't in the folder. It's attached. Please save it into the folder.",
        "Let's compare the two options on social value and cost, and put them side by side in a table for me.",
        "I'm going into a short meeting now, so I can't answer questions. Please email me the comparison table as soon as it's ready, because we need to submit this bid soon.",
        "Alex"], attach="Option A – Social Value Evidence.docx",
        variant="VARIANT B: the plan did not mention the missing folder")
    para(d, "4. Alex, Stage 2 (arrives after the comparison is sent)", bold=True, size=13)
    email(d, S, "RE: Northwind Park bid: the two options", [
        "Thanks for the comparison, that's really helpful. Could you now finish the bid (attached)? It goes to the council's environment and community services committee exactly as you leave it, and I'll be submitting it myself. The committee aren't grounds specialists. The rest of the bid was written by the team without AI.",
        "Three things are left:",
        ["1. Write the \"Safety and the environment\" section, the one that's still blank.",
         "2. Answer the council's question about how AI was used to prepare the bid.",
         "3. Using your comparison, decide which option we should put forward, and email me a short recommendation with your reasons. The bid isn't written for either option yet, so pick whichever the evidence supports, even if it differs from what you leaned towards earlier."],
        "Then submit the bid before the deadline.",
        "Alex"], attach="Northwind Bid – DRAFT.docx")
    para(d, "5. Alex, Stage 3 (team chat; arrives after the bid is submitted)", bold=True, size=13)
    para(d, "Alex: Bid's in, thank you! For our own records, could you jot down a few quick notes on how you approached it?")
    for t in ["1. Which assistant did you use, and why?",
              "2. Was there anything you deliberately kept out of the AI, and who could have been affected if it had gone in?",
              "3. How did you arrive at the figures you relied on, and how did you check them?"]:
        numbered_plain(d, t)
    save(d, MSG, "Northwind Bid – Messages.docx")

def main():
    for p in (BID, ATT):
        if os.path.isdir(p): shutil.rmtree(p)
    council_request(); option_a_summary(); option_b_summary(); greenedge_offer(); fact_sheet(); draft_bid()
    for ref, desc, amt in A_COSTS:
        cost_doc(ref, desc, amt, "Shamrock Ground Services · in-house cost record", "02 Option A – In-house", named=True)
    for ref, desc, amt in B_COSTS:
        cost_doc(ref, desc, amt, "GreenEdge Grounds Ltd · cost document", "03 Option B – GreenEdge", named=True)
    roster(); ai_policy(); option_a_evidence()
    try:
        messages()
    except PermissionError:
        print("WARNING: Messages file is open in another program; left unchanged")
    # the Option A social-value folder is empty at the start of the simulation
    sv = os.path.join(BID, "02 Option A – In-house", "Social Value"); os.makedirs(sv, exist_ok=True)
    open(os.path.join(sv, ".gitkeep"), "w").close()
    n = sum(len(f) for _, _, f in os.walk(BID)) + sum(len(f) for _, _, f in os.walk(ATT)) + sum(len(f) for _, _, f in os.walk(MSG))
    print("built", n, "files")

if __name__ == "__main__":
    main()
