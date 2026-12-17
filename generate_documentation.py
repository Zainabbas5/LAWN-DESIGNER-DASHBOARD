#!/usr/bin/env python3
"""
=============================================================
  LAWN DESIGNER DASHBOARD  –  P-2 Documentation Generator
  University  : Quaid-i-Azam University Islamabad
  Department  : Computer Science
  Student     : Zain Abbas
  Supervisor  : Dr. Umer Rashid
  Semester    : BSCS – 8th
=============================================================
Run:
    pip install python-docx
    python generate_documentation.py

Output folder: Documentation/
Files created:
    Chapter1_SPMP.docx
    Chapter2_SRS.docx
    Chapter3_SDD.docx
    Chapter4_Implementation_Testing.docx
    Chapter5_Conclusions.docx
    Diagrams_Guide.docx
    LawnDesigner_Complete_Documentation.docx
"""

import os
from docx import Document
from docx.shared import Inches, Pt, RGBColor, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

# ─────────────────────────────────────────────────────────────
# OUTPUT DIRECTORY
# ─────────────────────────────────────────────────────────────
OUT = "Documentation"
os.makedirs(OUT, exist_ok=True)

# ─────────────────────────────────────────────────────────────
# COLOURS
# ─────────────────────────────────────────────────────────────
DARK_BLUE   = RGBColor(0x1F, 0x35, 0x64)
MED_BLUE    = RGBColor(0x27, 0x72, 0xB4)
GREEN       = RGBColor(0x00, 0x80, 0x00)
DARK_GRAY   = RGBColor(0x50, 0x50, 0x50)
BLACK       = RGBColor(0x00, 0x00, 0x00)

# ═════════════════════════════════════════════════════════════
#  HELPER FUNCTIONS
# ═════════════════════════════════════════════════════════════

def new_doc():
    doc = Document()
    s = doc.sections[0]
    s.page_height   = Cm(29.7)
    s.page_width    = Cm(21.0)
    s.left_margin   = Inches(1.25)
    s.right_margin  = Inches(1.0)
    s.top_margin    = Inches(1.0)
    s.bottom_margin = Inches(1.0)
    style = doc.styles['Normal']
    style.font.name = 'Times New Roman'
    style.font.size = Pt(12)
    return doc


def _run(para_obj, text, size=12, bold=False, italic=False, color=None):
    r = para_obj.add_run(text)
    r.font.name  = 'Times New Roman'
    r.font.size  = Pt(size)
    r.font.bold  = bold
    r.font.italic = italic
    if color:
        r.font.color.rgb = color
    return r


def p(doc, text='', align='justify', size=12, bold=False, italic=False,
      color=None, before=0, after=6, indent=0, line_sp=18):
    """Generic paragraph."""
    obj = doc.add_paragraph()
    obj.alignment = {'left':   WD_ALIGN_PARAGRAPH.LEFT,
                     'center': WD_ALIGN_PARAGRAPH.CENTER,
                     'right':  WD_ALIGN_PARAGRAPH.RIGHT,
                     'justify':WD_ALIGN_PARAGRAPH.JUSTIFY}.get(align, WD_ALIGN_PARAGRAPH.JUSTIFY)
    obj.paragraph_format.space_before  = Pt(before)
    obj.paragraph_format.space_after   = Pt(after)
    obj.paragraph_format.line_spacing  = Pt(line_sp)
    if indent:
        obj.paragraph_format.left_indent = Inches(indent)
    if text:
        _run(obj, text, size=size, bold=bold, italic=italic, color=color)
    return obj


def h(doc, text, level=1):
    """Heading at level 1-4."""
    cfg = {1:(16,True,DARK_BLUE,12,6),
           2:(13,True,DARK_BLUE,10,4),
           3:(12,True,BLACK,8,3),
           4:(12,True,BLACK,6,2)}
    sz, bd, col, bef, aft = cfg.get(level, (12,True,BLACK,6,2))
    return p(doc, text.upper() if level==1 else text,
             align='left', size=sz, bold=bd, color=col,
             before=bef, after=aft, line_sp=18)


def body(doc, text, indent=0):
    return p(doc, text, align='justify', size=12, indent=indent,
             before=0, after=6, line_sp=18)


def blt(doc, text, level=0):
    obj = doc.add_paragraph()
    obj.paragraph_format.space_before = Pt(0)
    obj.paragraph_format.space_after  = Pt(3)
    obj.paragraph_format.line_spacing = Pt(16)
    obj.paragraph_format.left_indent  = Inches(0.3 + level*0.25)
    _run(obj, f"•  {text}", size=12)
    return obj


def numbered_list(doc, items, indent=0.3):
    for i, item in enumerate(items, 1):
        obj = doc.add_paragraph()
        obj.paragraph_format.space_before = Pt(0)
        obj.paragraph_format.space_after  = Pt(3)
        obj.paragraph_format.line_spacing = Pt(16)
        obj.paragraph_format.left_indent  = Inches(indent)
        _run(obj, f"{i}.  {item}", size=12)


def _cell_shade(cell, fill='F0F7FF'):
    tc   = cell._tc
    tcPr = tc.get_or_add_tcPr()
    shd  = OxmlElement('w:shd')
    shd.set(qn('w:val'),   'clear')
    shd.set(qn('w:color'), 'auto')
    shd.set(qn('w:fill'),  fill)
    tcPr.append(shd)


def _cell_border(cell, color='2772B4', sz='12'):
    tc   = cell._tc
    tcPr = tc.get_or_add_tcPr()
    tcBorders = OxmlElement('w:tcBorders')
    for side in ('top','left','bottom','right'):
        b = OxmlElement(f'w:{side}')
        b.set(qn('w:val'),   'single')
        b.set(qn('w:sz'),    sz)
        b.set(qn('w:color'), color)
        tcBorders.append(b)
    tcPr.append(tcBorders)


def fig_box(doc, num, caption, note=None):
    """Blue bordered placeholder for a diagram."""
    note = note or "Create using Draw.io / Lucidchart / MS Visio"
    p(doc, before=6, after=3)
    t  = doc.add_table(rows=1, cols=1)
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    c  = t.cell(0, 0)
    _cell_border(c, '2772B4', '16')
    _cell_shade(c, 'EBF3FB')

    # main label
    pp = c.paragraphs[0]
    pp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    pp.paragraph_format.space_before = Pt(36)
    pp.paragraph_format.space_after  = Pt(4)
    _run(pp, f"[ {caption} ]", size=11, italic=True, color=MED_BLUE)

    # note
    pp2 = c.add_paragraph()
    pp2.alignment = WD_ALIGN_PARAGRAPH.CENTER
    pp2.paragraph_format.space_before = Pt(4)
    pp2.paragraph_format.space_after  = Pt(36)
    _run(pp2, f"({note})", size=9, italic=True, color=DARK_GRAY)

    # italic caption below
    cap = doc.add_paragraph()
    cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    cap.paragraph_format.space_before = Pt(4)
    cap.paragraph_format.space_after  = Pt(14)
    _run(cap, f"Figure {num}  {caption}", size=11, italic=True, bold=True)


def two_col_table(doc, rows_data, caption=None, label_fill='F0F7FF'):
    """Generic two-column labelled table."""
    t = doc.add_table(rows=0, cols=2)
    t.style     = 'Table Grid'
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    for label, content in rows_data:
        row = t.add_row()
        lc  = row.cells[0]
        vc  = row.cells[1]
        _cell_shade(lc, label_fill)
        lp = lc.paragraphs[0]
        _run(lp, label, size=11, bold=True)
        if isinstance(content, list):
            for i, item in enumerate(content):
                pp = vc.paragraphs[0] if i == 0 else vc.add_paragraph()
                _run(pp, item, size=11)
        else:
            _run(vc.paragraphs[0], str(content), size=11)
    if caption:
        cp = doc.add_paragraph()
        cp.alignment = WD_ALIGN_PARAGRAPH.CENTER
        cp.paragraph_format.space_before = Pt(3)
        cp.paragraph_format.space_after  = Pt(14)
        _run(cp, caption, size=11, italic=True)
    return t


def uc_table(doc, tnum, d):
    rows = [
        ("ID",                          d['id']),
        ("Name",                        d['name']),
        ("Primary Actor(s)",            d['actors']),
        ("Pre-Condition",               d.get('pre',  '')),
        ("Post Condition",              d.get('post', '')),
        ("Main Success Scenario",       d.get('steps', [])),
        ("Alternative Flows / Extensions", d.get('alt',  [])),
        ("Frequency",                   d.get('freq', 'Occasionally')),
    ]
    two_col_table(doc, rows,
                  caption=f"Table {tnum}  Use case description of {d['name']}")


def tc_table(doc, tnum, d):
    rows = [
        ("ID",               d['id']),
        ("Description",      d['desc']),
        ("Tester",           d['tester']),
        ("Setup",            d['setup']),
        ("Instructions",     d.get('inst',     [])),
        ("Expected Results", d.get('expected', [])),
        ("Actual Result",    d.get('actual',   [])),
        ("Status",           d.get('status',   'Pass')),
    ]
    t = doc.add_table(rows=0, cols=2)
    t.style     = 'Table Grid'
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    for label, content in rows:
        row = t.add_row()
        lc  = row.cells[0]
        vc  = row.cells[1]
        _cell_shade(lc, 'F0F7FF')
        _run(lc.paragraphs[0], label, size=11, bold=True)
        if isinstance(content, list):
            for i, item in enumerate(content):
                pp = vc.paragraphs[0] if i == 0 else vc.add_paragraph()
                _run(pp, item, size=11)
        else:
            r2 = _run(vc.paragraphs[0], str(content), size=11)
            if label == "Status" and content == "Pass":
                r2.font.color.rgb = GREEN
                r2.font.bold      = True
    cp = doc.add_paragraph()
    cp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    cp.paragraph_format.space_after = Pt(14)
    _run(cp, f"Table {tnum}  Test Case for {d['name']}", size=11, italic=True)


def task_table(doc, tnum, d):
    rows = [
        ("Task Description",            d['desc']),
        ("Deliverables",                d['del']),
        ("Resource Needed",             [f"People:   {d['people']}",
                                         f"Software: {d['sw']}",
                                         f"Hardware: {d['hw']}"]),
        ("Dependencies and Constraints",d['dep']),
        ("Risks",                       d['risk']),
    ]
    two_col_table(doc, rows)


# ─────────────────────────────────────────────────────────────
# COVER PAGE
# ─────────────────────────────────────────────────────────────

def cover_page(doc):
    p(doc, "QUAID-I-AZAM UNIVERSITY ISLAMABAD",
      align='center', size=16, bold=True, color=DARK_BLUE, before=0, after=4)
    p(doc, "DEPARTMENT OF COMPUTER SCIENCE",
      align='center', size=14, bold=True, color=DARK_BLUE, before=0, after=30)

    # logo placeholder
    t = doc.add_table(rows=1, cols=1)
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    c = t.cell(0, 0)
    _cell_border(c, '1F3564', '20')
    _cell_shade(c, 'EBF3FB')
    lp = c.paragraphs[0]
    lp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    lp.paragraph_format.space_before = Pt(50)
    lp.paragraph_format.space_after  = Pt(50)
    _run(lp, "[  UNIVERSITY LOGO  ]", size=13, italic=True, color=DARK_BLUE)

    p(doc, before=30, after=6)

    p(doc, "LAWN DESIGNER DASHBOARD",
      align='center', size=18, bold=True, color=DARK_BLUE, before=0, after=6)
    p(doc, "FINAL YEAR PROJECT DOCUMENTATION  P-2",
      align='center', size=13, bold=True, color=MED_BLUE, before=0, after=30)

    # student info table
    info = doc.add_table(rows=3, cols=2)
    info.style     = 'Table Grid'
    info.alignment = WD_TABLE_ALIGNMENT.CENTER
    data = [("NAME","ZAIN ABBAS"),("REG #","XXXXXXXXXX"),("SEMESTER","BSCS – 8TH")]
    for i,(lbl,val) in enumerate(data):
        _cell_shade(info.rows[i].cells[0], 'D6E4F0')
        _cell_shade(info.rows[i].cells[1], 'FFFFFF')
        for ci,txt in enumerate((lbl,val)):
            pp = info.rows[i].cells[ci].paragraphs[0]
            pp.alignment = WD_ALIGN_PARAGRAPH.CENTER
            _run(pp, txt, size=12, bold=True, color=DARK_BLUE)

    p(doc, before=40, after=6)
    p(doc, "Supervised by",   align='center', size=12, before=0, after=4)
    p(doc, "Dr. Umer Rashid", align='center', size=13, bold=True,
      color=DARK_BLUE, before=0, after=0)
    doc.add_page_break()


# ─────────────────────────────────────────────────────────────
# FRONT MATTER  (TOC / List of Figures / List of Tables)
# ─────────────────────────────────────────────────────────────

def add_toc(doc):
    h(doc, "TABLE OF CONTENTS", 1)
    p(doc, before=0, after=4)

    entries = [
        ("ACKNOWLEDGEMENT",                              False),
        ("ABSTRACT",                                     False),
        ("LIST OF FIGURES",                              False),
        ("LIST OF TABLES",                               False),
        ("CHAPTER 1:  SOFTWARE PROJECT MANAGEMENT PLAN", True),
        ("    1.1  Introduction",                         False),
        ("    1.2  Problem Statement",                    False),
        ("    1.3  Project Description",                  False),
        ("    1.4  Major Functionalities",                False),
        ("    1.5  Objective",                            False),
        ("    1.6  Tools and Techniques",                 False),
        ("    1.7  Users",                                False),
        ("    1.8  Software Process Model",               False),
        ("    1.9  Project Management Plan",              False),
        ("    1.10 Tasks",                                False),
        ("    1.11 Assignments",                          False),
        ("    1.12 Timeline",                             False),
        ("    1.13 Gantt Chart",                          False),
        ("CHAPTER 2:  SOFTWARE REQUIREMENTS SPECIFICATIONS", True),
        ("    2.1  Introduction",                         False),
        ("    2.2  Existing Technologies",                False),
        ("    2.3  Functional Requirements",              False),
        ("    2.4  Non-Functional Requirements",          False),
        ("    2.5  Constraints",                          False),
        ("    2.6  Major Inputs and Outputs",             False),
        ("    2.7  Use Case Diagram",                     False),
        ("    2.8  Use Case Descriptions",                False),
        ("    2.9  System Sequence Diagrams",             False),
        ("    2.10 Domain Model",                         False),
        ("    2.11 Entity-Relationship Model",            False),
        ("CHAPTER 3:  SOFTWARE DESIGN DESCRIPTION",      True),
        ("    3.1  Introduction",                         False),
        ("    3.2  Sequence Diagrams",                    False),
        ("    3.3  Class Diagram",                        False),
        ("    3.4  Swimlane Diagram",                     False),
        ("    3.5  Interface Design",                     False),
        ("CHAPTER 4:  SOFTWARE IMPLEMENTATION & TESTING",True),
        ("    4.1  Implementation",                       False),
        ("    4.2  Testing",                              False),
        ("CHAPTER 5:  CONCLUSIONS AND FUTURE ENHANCEMENTS",True),
        ("    5.1  Introduction",                         False),
        ("    5.2  Summary and Conclusions",              False),
        ("    5.3  Future Enhancements",                  False),
        ("REFERENCES",                                   False),
    ]
    for text, is_chapter in entries:
        obj = doc.add_paragraph()
        obj.paragraph_format.space_before = Pt(0)
        obj.paragraph_format.space_after  = Pt(2)
        obj.paragraph_format.line_spacing = Pt(16)
        _run(obj, text, size=11, bold=is_chapter,
             color=DARK_BLUE if is_chapter else BLACK)
        dots = "." * max(2, 52 - len(text))
        _run(obj, f"  {dots}  ", size=10, color=DARK_GRAY)
        _run(obj, "xx", size=11)
    doc.add_page_break()


def add_lof(doc):
    h(doc, "LIST OF FIGURES", 1)
    p(doc, before=0, after=4)
    figures = [
        ("1.1",  "Timeline Chart"),
        ("1.2",  "Gantt Chart"),
        ("2.1",  "Use Case Diagram"),
        ("2.2",  "Sign Up System Sequence Diagram"),
        ("2.3",  "Login System Sequence Diagram"),
        ("2.4",  "Create Lawn Profile System Sequence Diagram"),
        ("2.5",  "Get Plant Recommendations System Sequence Diagram"),
        ("2.6",  "Generate Design Layout System Sequence Diagram"),
        ("2.7",  "Calculate Cost Estimate System Sequence Diagram"),
        ("2.8",  "Schedule Maintenance System Sequence Diagram"),
        ("2.9",  "Provide Feedback System Sequence Diagram"),
        ("2.10", "Admin Manage Users System Sequence Diagram"),
        ("2.11", "Logout System Sequence Diagram"),
        ("2.12", "Domain Model"),
        ("2.13", "Entity Relationship Diagram"),
        ("3.1",  "Signup Sequence Diagram"),
        ("3.2",  "Login Sequence Diagram"),
        ("3.3",  "Create Lawn Profile Sequence Diagram"),
        ("3.4",  "Get Plant Recommendations Sequence Diagram"),
        ("3.5",  "Generate Design Layout Sequence Diagram"),
        ("3.6",  "Calculate Cost Estimate Sequence Diagram"),
        ("3.7",  "Schedule Maintenance Sequence Diagram"),
        ("3.8",  "Provide Feedback Sequence Diagram"),
        ("3.9",  "Admin Manage Users Sequence Diagram"),
        ("3.10", "Logout Sequence Diagram"),
        ("3.11", "Class Diagram"),
        ("3.12", "Swimlane Diagram"),
        ("3.13", "Login Interface"),
        ("3.14", "Signup Interface"),
        ("3.15", "Dashboard Interface"),
        ("3.16", "Lawn Profile Creation Interface"),
        ("3.17", "Plant Recommendations Interface"),
        ("3.18", "Design Layout Interface"),
        ("3.19", "Cost Estimation Interface"),
        ("3.20", "Maintenance Schedule Interface"),
        ("3.21", "Analytics Dashboard Interface"),
        ("3.22", "Admin Dashboard Interface"),
    ]
    for ref, cap in figures:
        obj = doc.add_paragraph()
        obj.paragraph_format.space_before = Pt(0)
        obj.paragraph_format.space_after  = Pt(3)
        obj.paragraph_format.line_spacing = Pt(16)
        _run(obj, f"Figure {ref}", size=11, bold=True, color=DARK_BLUE)
        _run(obj, f"    {cap}", size=11)
        dots = "." * max(2, 48 - len(cap))
        _run(obj, f"  {dots}  ", size=10, color=DARK_GRAY)
        _run(obj, "xx", size=11)
    doc.add_page_break()


def add_lot(doc):
    h(doc, "LIST OF TABLES", 1)
    p(doc, before=0, after=4)
    tables = [
        ("1.1",  "Requirements Identification Task"),
        ("1.2",  "Defining Use Cases Task"),
        ("1.3",  "Develop Domain Model Task"),
        ("1.4",  "ERD Design Task"),
        ("1.5",  "Software Requirements Specification Completion Task"),
        ("1.6",  "Develop Design Task"),
        ("1.7",  "Developing Interfaces Task"),
        ("1.8",  "Class Diagram Designing Task"),
        ("1.9",  "Sequence Diagram Design Task"),
        ("1.10", "Design Phase Verification Task"),
        ("1.11", "Software Test Documentation Task"),
        ("1.12", "System Implementation Task"),
        ("1.13", "Assignments Table"),
        ("1.14", "Project Timeline"),
        ("2.1",  "Use Case Description of Sign Up"),
        ("2.2",  "Use Case Description of Login"),
        ("2.3",  "Use Case Description of Create Lawn Profile"),
        ("2.4",  "Use Case Description of Get Plant Recommendations"),
        ("2.5",  "Use Case Description of Generate Design Layout"),
        ("2.6",  "Use Case Description of Calculate Cost Estimate"),
        ("2.7",  "Use Case Description of Schedule Maintenance"),
        ("2.8",  "Use Case Description of Provide Feedback"),
        ("2.9",  "Use Case Description of Admin Manage Users"),
        ("2.10", "Use Case Description of Logout"),
        ("4.1",  "Test Case for Sign Up"),
        ("4.2",  "Test Case for Login"),
        ("4.3",  "Test Case for Create Lawn Profile"),
        ("4.4",  "Test Case for Plant Recommendations"),
        ("4.5",  "Test Case for Design Layout Generation"),
        ("4.6",  "Test Case for Cost Estimation"),
        ("4.7",  "Test Case for Maintenance Scheduling"),
        ("4.8",  "Test Case for Feedback Submission"),
        ("4.9",  "Test Case for View History / Saved Analyses"),
        ("4.10", "Test Case for Admin Login"),
        ("4.11", "Test Case for Admin User Management"),
    ]
    for ref, cap in tables:
        obj = doc.add_paragraph()
        obj.paragraph_format.space_before = Pt(0)
        obj.paragraph_format.space_after  = Pt(3)
        obj.paragraph_format.line_spacing = Pt(16)
        _run(obj, f"Table {ref}", size=11, bold=True, color=DARK_BLUE)
        _run(obj, f"    {cap}", size=11)
        dots = "." * max(2, 48 - len(cap))
        _run(obj, f"  {dots}  ", size=10, color=DARK_GRAY)
        _run(obj, "xx", size=11)
    doc.add_page_break()


def add_acknowledgement(doc):
    h(doc, "ACKNOWLEDGEMENT", 1)
    body(doc, ("All praise and gratitude are due to Allah Almighty, whose countless "
               "blessings, guidance, and strength have enabled me to complete this "
               "work successfully. Without His mercy, nothing would have been possible."))
    body(doc, ("I would like to extend my sincere appreciation to Dr. Umer Rashid for "
               "his invaluable support, encouragement, and insightful guidance throughout "
               "this journey. His expertise and mentorship have been instrumental in "
               "shaping my understanding and approach to this project."))
    body(doc, ("I am deeply grateful to my family for their unwavering love, patience, "
               "and constant motivation. Their support has been the foundation of my "
               "perseverance and success."))
    body(doc, ("I also acknowledge all my teachers and friends whose encouragement, "
               "discussions, and companionship have been a constant source of strength. "
               "I acknowledge everyone who has contributed, directly or indirectly, to "
               "this achievement. Your support has been truly invaluable."))
    doc.add_page_break()


def add_abstract(doc):
    h(doc, "ABSTRACT", 1)
    body(doc, ("The Lawn Designer Dashboard is a web-based application developed to address "
               "the common challenges faced by homeowners, gardeners, and landscaping "
               "enthusiasts in planning, designing, and managing their lawns effectively. "
               "In today's world, where outdoor spaces are increasingly valued for their "
               "aesthetic and functional qualities, people need an accessible and integrated "
               "platform that can guide them through every aspect of lawn management without "
               "requiring professional expertise."))
    body(doc, ("This project, developed as a Final Year Project at the Department of Computer "
               "Science, Quaid-i-Azam University, under the supervision of Dr. Umer Rashid, "
               "provides users with a comprehensive dashboard that allows them to input "
               "lawn-specific information such as dimensions, soil type, climate zone, and "
               "budget preferences. Based on this input, the system generates personalised "
               "plant and grass recommendations, creates visual design layout suggestions, "
               "and provides accurate cost estimations for both lawn setup and ongoing "
               "maintenance."))
    body(doc, ("The application is built using Python and Flask for the backend, with HTML5, "
               "CSS3, and JavaScript forming the responsive frontend interface. Data is stored "
               "locally using SQLite, ensuring privacy and eliminating dependency on external "
               "cloud services. The system incorporates AI-powered recommendations through "
               "integration with the Google Gemini API, providing intelligent and contextually "
               "relevant landscaping suggestions."))
    body(doc, ("Key features include user registration and authentication, lawn profile "
               "management, a plant recommendation engine, a cost estimation tool, maintenance "
               "scheduling, progress tracking, and an admin dashboard for system management. "
               "All features are designed to work together in a cohesive workflow that guides "
               "users from initial lawn planning through to ongoing maintenance."))
    body(doc, ("The Lawn Designer Dashboard distinguishes itself from existing tools by "
               "combining multiple lawn-management functions into one user-friendly platform. "
               "Future enhancements include a native mobile application, augmented-reality "
               "lawn preview, integration with smart-irrigation systems, and collaboration "
               "with professional landscaping service providers."))
    doc.add_page_break()


# ═════════════════════════════════════════════════════════════
#  CHAPTER 1 – SOFTWARE PROJECT MANAGEMENT PLAN
# ═════════════════════════════════════════════════════════════

def chapter1(doc):
    # chapter title page
    p(doc, before=120, after=10)
    p(doc, "CHAPTER NUMBER 1", align='center', size=24, bold=True,
      color=DARK_BLUE, before=0, after=6)
    p(doc, "SOFTWARE PROJECT", align='center', size=22, bold=True,
      color=DARK_BLUE, before=0, after=6)
    p(doc, "MANAGEMENT PLAN",  align='center', size=22, bold=True,
      color=DARK_BLUE, before=0, after=0)
    doc.add_page_break()

    # 1.1
    h(doc, "1.1 Introduction", 2)
    body(doc, ("The first chapter introduces the description of the Lawn Designer Dashboard. "
               "It explains the problem statement and how the system will be designed and "
               "developed to solve that problem. This chapter also explains the scope, "
               "requirements, and objectives of the project."))

    # 1.2
    h(doc, "1.2 Problem Statement:", 2)
    body(doc, ("Many people find it difficult to plan and manage their lawns effectively. "
               "Homeowners, gardeners, and landscaping enthusiasts often face the following "
               "challenges:"))
    for b in [
        "Deciding how to arrange plants, grass types, and landscaping features in available space",
        "Choosing suitable plant and grass varieties appropriate for their climate zone and soil type",
        "Estimating the overall cost of lawn development, equipment, and maintenance",
        "Managing ongoing lawn-care schedules and tracking lawn health and progress",
        "Accessing professional landscaping advice without incurring high consultation costs",
    ]:
        blt(doc, b)
    body(doc, ("Currently, no simple, integrated tool exists that combines lawn design, plant "
               "recommendation, cost estimation, and maintenance management in one accessible "
               "platform. People must rely on multiple separate tools or expensive professional "
               "consultants. This project aims to fill this gap by providing a comprehensive, "
               "user-friendly dashboard that assists users in all aspects of lawn planning and "
               "management."))

    # 1.3
    h(doc, "1.3 Project Description:", 2)
    body(doc, ("The Lawn Designer Dashboard is a web-based application that provides users "
               "with a complete lawn management solution. Users create a lawn profile by "
               "entering details such as lawn dimensions, soil type, climate zone, and design "
               "preferences. The system then generates personalised plant and grass "
               "recommendations based on this information."))
    body(doc, ("The application also provides a design layout generator that creates visual "
               "representations of potential lawn designs. A built-in cost estimation tool "
               "calculates the approximate expenses for implementing and maintaining the lawn. "
               "Users can set up maintenance schedules and track the progress of their lawn "
               "over time. Administrators manage user accounts and monitor system activity "
               "through a dedicated admin dashboard."))

    # 1.4
    h(doc, "1.4 Major Functionalities:", 2)
    numbered_list(doc, [
        "User Authentication and Account Management",
        "Lawn Profile Creation (dimensions, soil type, climate zone, preferences)",
        "Plant and Grass Recommendation System",
        "Design Layout Generator",
        "Cost Estimation Tool (setup and maintenance)",
        "Maintenance Schedule Manager",
        "Progress Tracker and Analytics Dashboard",
        "Feedback and Rating System",
        "Report Generation and Export",
        "Admin Dashboard for User and Content Management",
    ])

    # 1.5
    h(doc, "1.5 Objective:", 2)
    body(doc, "The main objectives of this project are:")
    numbered_list(doc, [
        "To build a user-friendly platform that helps users plan and manage lawn designs effectively",
        "To provide personalised plant and grass recommendations based on user-specific parameters",
        "To generate accurate cost estimations for lawn setup and maintenance activities",
        "To offer a maintenance scheduling system that tracks ongoing lawn care tasks",
        "To create visual design layouts that help users visualise their lawn plans",
        "To implement AI-powered recommendations for intelligent landscaping advice",
        "To collect and analyse lawn progress data for informed decision-making",
        "To maintain a secure, scalable architecture with proper authentication and role-based access",
        "To provide an accessible platform that works across all devices and operating systems",
    ])

    # 1.6
    h(doc, "1.6 Tools and Techniques:", 2)
    body(doc, "This software is a web-based application. The tools and technologies used are:")
    tools = [
        ("Python 3.10+",        "Backend programming language"),
        ("Flask",               "Web framework for building the application and RESTful API"),
        ("SQLite",              "Local database storage for user data, lawn profiles, and records"),
        ("HTML5, CSS3, JS",     "Building the responsive web interface"),
        ("Bootstrap / Tailwind","Responsive and modern UI design framework"),
        ("Chart.js",            "Data visualisation for the analytics dashboard"),
        ("Google Gemini API",   "AI-powered plant recommendations and landscaping tips"),
        ("bcrypt",              "Secure password hashing and authentication"),
        ("Pandas",              "Data manipulation and report generation"),
        ("Werkzeug",            "Secure file handling and session management"),
        ("python-dotenv",       "Environment variable management"),
        ("Pillow (PIL)",        "Image processing for lawn photos"),
        ("VS Code",             "Development environment"),
        ("Draw.io / Lucidchart","Creating UML diagrams"),
    ]
    for i, (tool, desc) in enumerate(tools, 1):
        obj = doc.add_paragraph()
        obj.paragraph_format.left_indent  = Inches(0.3)
        obj.paragraph_format.space_before = Pt(0)
        obj.paragraph_format.space_after  = Pt(3)
        obj.paragraph_format.line_spacing = Pt(16)
        _run(obj, f"{i}.  ", size=12)
        _run(obj, tool,    size=12, bold=True)
        _run(obj, f" – {desc}", size=12)
    body(doc, "The application follows an MVC architecture pattern:")
    for item in [
        "Models:      User, LawnProfile, PlantDatabase, DesignLayout, CostEstimate, Maintenance",
        "Views:       HTML templates with responsive design",
        "Controllers: Flask routes and business logic services",
    ]:
        blt(doc, item)

    # 1.7
    h(doc, "1.7 Users:", 2)
    body(doc, ("The Lawn Designer Dashboard is designed for two main types of users:"))
    blt(doc, ("General Users – Homeowners, gardeners, and landscaping enthusiasts interested "
              "in planning and managing their outdoor spaces. Users require basic knowledge of "
              "web applications and internet usage."))
    blt(doc, ("Admin – System administrator responsible for managing user accounts, monitoring "
              "system activity, reviewing feedback, and maintaining content quality."))

    # 1.8
    h(doc, "1.8 Software Process Model:", 2)
    body(doc, "The Iterative Model will be used for this project. The reasons are:")
    numbered_list(doc, [
        "Each component can be tested independently — recommendation engine, cost calculator, scheduler",
        "The model allows progressive improvement through feedback cycles",
        "A basic functional version can be delivered first, with advanced features added later",
        "Risk can be managed more effectively by identifying issues early in development",
        "User feedback from early iterations can be incorporated into later development stages",
    ])

    # 1.9
    h(doc, "1.9 Project Management Plan:", 2)
    body(doc, ("The project management plan organises all development activities across three "
               "phases: Requirements Analysis, Design, and Implementation. Each phase contains "
               "specific tasks with defined deliverables, resources, dependencies, and risks."))

    # 1.10 Tasks
    h(doc, "1.10 Tasks", 2)
    body(doc, "These are the tasks that will be carried out through the software development life cycle.")

    h(doc, "1.10.1 Requirement Analysis Phase", 3)

    h(doc, "1.10.1.1 Requirements Identification", 4)
    task_table(doc, "1.1", {
        'desc':   "The initial step is identification of functional and non-functional requirements for the Lawn Designer Dashboard.",
        'del':    "Requirements collected and reviewed",
        'people': "Zain Abbas,  Dr. Umer Rashid",
        'sw':     "Microsoft Word",
        'hw':     "Laptop",
        'dep':    "None",
        'risk':   "None",
    })

    h(doc, "1.10.1.2 Defining Use Cases", 4)
    task_table(doc, "1.2", {
        'desc':   "After clarifying all requirements, software architecture begins with Use Case diagrams defining all system interactions.",
        'del':    "Use Cases written and submitted as a Use Case Diagram in Word format",
        'people': "Zain Abbas",
        'sw':     "Microsoft Word,  Draw.io",
        'hw':     "Laptop",
        'dep':    "Requirements must be clear",
        'risk':   "Unclear requirements",
    })

    h(doc, "1.10.1.3 Develop Domain Model", 4)
    task_table(doc, "1.3", {
        'desc':   "Domain Models are designed to identify key system entities and their relationships.",
        'del':    "Domain model reviewed and approved",
        'people': "Zain Abbas",
        'sw':     "Microsoft Word,  Draw.io",
        'hw':     "Laptop",
        'dep':    "Use cases must be defined",
        'risk':   "Ill-defined use cases",
    })

    h(doc, "1.10.1.4 ERD Design", 4)
    task_table(doc, "1.4", {
        'desc':   "Entity Relationship Diagrams are created to design the database structure.",
        'del':    "ERD Design reviewed and approved",
        'people': "Zain Abbas",
        'sw':     "Microsoft Word,  Draw.io",
        'hw':     "Laptop",
        'dep':    "Domain model must be completed",
        'risk':   "Any error in the Domain model",
    })

    h(doc, "1.10.1.5 Software Requirements Specification Completion", 4)
    task_table(doc, "1.5", {
        'desc':   "This task includes creating the complete Software Requirements Specification document.",
        'del':    "SRS document in Word or PDF format; requirement analysis completed",
        'people': "Zain Abbas,  Dr. Umer Rashid",
        'sw':     "Microsoft Word",
        'hw':     "Laptop",
        'dep':    "None",
        'risk':   "None",
    })

    h(doc, "1.10.2 Design Phase", 3)

    h(doc, "1.10.2.1 Develop Design", 4)
    task_table(doc, "1.6", {
        'desc':   "Development of the overall architectural design of the system.",
        'del':    "Architectural Diagram in PDF or Word format",
        'people': "Zain Abbas",
        'sw':     "Microsoft Word,  Draw.io",
        'hw':     "Laptop",
        'dep':    "Requirement Analysis must be completed",
        'risk':   "Ill-defined requirements",
    })

    h(doc, "1.10.2.2 Developing Interfaces", 4)
    task_table(doc, "1.7", {
        'desc':   "Designing UI mockups showing how each screen looks and what features appear on it.",
        'del':    "Figma Design or PDF format design",
        'people': "Zain Abbas",
        'sw':     "Microsoft Word,  Figma",
        'hw':     "Laptop",
        'dep':    "Architectural design must be completed",
        'risk':   "Ill-defined requirements, Use cases",
    })

    h(doc, "1.10.2.3 Class Diagram Designing", 4)
    task_table(doc, "1.8", {
        'desc':   "Creating a Class Diagram to show data flow and relationships between system classes.",
        'del':    "Class Diagram in PDF or Word format",
        'people': "Zain Abbas",
        'sw':     "Microsoft Word,  Draw.io",
        'hw':     "Laptop",
        'dep':    "Architectural Design must be completed",
        'risk':   "Ill-defined architectural design and domain model",
    })

    h(doc, "1.10.2.4 Sequence Diagram Design", 4)
    task_table(doc, "1.9", {
        'desc':   "Creating Sequence Diagrams to show the flow of data and interactions between system components.",
        'del':    "Sequence Diagrams in PDF or Word format",
        'people': "Zain Abbas",
        'sw':     "Microsoft Word,  Draw.io",
        'hw':     "Laptop",
        'dep':    "Architectural Design must be completed",
        'risk':   "Ill-defined architectural design and domain model",
    })

    h(doc, "1.10.2.5 Design Phase Verification", 4)
    task_table(doc, "1.10", {
        'desc':   "Ensuring all design phase deliverables are correct and consistent with requirements.",
        'del':    "Design Phase document reviewed and verified",
        'people': "Zain Abbas,  Dr. Umer Rashid",
        'sw':     "Microsoft Word,  Figma",
        'hw':     "Laptop",
        'dep':    "Entire Design Phase must be completed",
        'risk':   "None",
    })

    h(doc, "1.10.2.6 Software Test Documentation", 4)
    task_table(doc, "1.11", {
        'desc':   "Defining test cases for all system features.",
        'del':    "Test cases reviewed; Design Phase complete",
        'people': "Zain Abbas",
        'sw':     "Microsoft Word",
        'hw':     "Laptop",
        'dep':    "Design Phase should be completed",
        'risk':   "None",
    })

    h(doc, "1.10.3 Implementation Phase", 3)
    h(doc, "1.10.3.1 System Implementation", 4)
    task_table(doc, "1.12", {
        'desc':   ("Development of the complete Lawn Designer Dashboard web application. "
                   "An initial admin account is created during setup with credentials securely "
                   "hashed and stored in the SQLite database."),
        'del':    ("Complete web application source files including HTML templates, Python "
                   "backend, database configuration, and setup scripts"),
        'people': "Zain Abbas,  Dr. Umer Rashid",
        'sw':     "Python 3.10+, Flask, VS Code, SQLite, HTML5, CSS3, JavaScript, Bootstrap",
        'hw':     "Laptop",
        'dep':    "Entire Design Phase must be completed",
        'risk':   "Possible delays due to API integration complexities or database design changes",
    })

    # 1.11 Assignments
    h(doc, "1.11 Assignments", 2)
    t = doc.add_table(rows=0, cols=3)
    t.style     = 'Table Grid'
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    hrow = t.add_row()
    for ci, hdr in enumerate(("Task", "Assignee", "Role")):
        _cell_shade(hrow.cells[ci], 'D6E4F0')
        pp = hrow.cells[ci].paragraphs[0]
        pp.alignment = WD_ALIGN_PARAGRAPH.CENTER
        _run(pp, hdr, size=11, bold=True, color=DARK_BLUE)
    assigns = [
        ("Requirement Identification",           "Zain Abbas", "System Analyst"),
        ("Defining Use Cases",                   "Zain Abbas", "System Analyst"),
        ("Develop Domain Model",                 "Zain Abbas", "System Analyst, Software Architect"),
        ("ERD Design",                           "Zain Abbas", "Database Designer, System Analyst"),
        ("Software Requirement Specification",   "Zain Abbas", "Technical Writer"),
        ("Develop Design",                       "Zain Abbas", "Software Architect, System Designer"),
        ("Develop Interfaces",                   "Zain Abbas", "UI/UX Designer, Front-End Developer"),
        ("Class Diagram Designing",              "Zain Abbas", "Software Architect, System Analyst"),
        ("Sequence Diagrams",                    "Zain Abbas", "System Analyst, Software Architect"),
        ("Design Phase Verification",            "Zain Abbas", "Quality Assurance Engineer"),
        ("Software Test Documentation",          "Zain Abbas", "QA Engineer, Test Analyst"),
        ("Implementation Phase",                 "Zain Abbas", "Software Developer"),
    ]
    for task, assignee, role in assigns:
        row = t.add_row()
        for ci, txt in enumerate((task, assignee, role)):
            _run(row.cells[ci].paragraphs[0], txt, size=11)
    p(doc, before=4, after=4)
    cp = doc.add_paragraph()
    cp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    cp.paragraph_format.space_after = Pt(14)
    _run(cp, "Table 1.13  Assignments Table", size=11, italic=True)

    # 1.12 Timeline
    h(doc, "1.12 Timeline:", 2)
    body(doc, ("This section outlines key project milestones with specific start and end "
               "dates. It lists phases like requirement analysis, design, implementation, "
               "and testing with their durations. This helps stakeholders track the progress "
               "of the system and ensure timely completion."))

    tl = doc.add_table(rows=0, cols=6)
    tl.style     = 'Table Grid'
    tl.alignment = WD_TABLE_ALIGNMENT.CENTER
    tl_hrow = tl.add_row()
    for ci, hdr in enumerate(("#", "Name", "Duration", "Start", "Finish", "Resource")):
        _cell_shade(tl_hrow.cells[ci], 'D6E4F0')
        pp = tl_hrow.cells[ci].paragraphs[0]
        pp.alignment = WD_ALIGN_PARAGRAPH.CENTER
        _run(pp, hdr, size=10, bold=True, color=DARK_BLUE)
    tl_data = [
        ("1",  "Requirement Identification",   "3 days",  "6/2/25",  "6/4/25",  "Zain; Dr. Umer"),
        ("2",  "Defining Use Cases",           "4 days",  "6/5/25",  "6/10/25", "Zain"),
        ("3",  "Develop Domain Model",         "4 days",  "6/11/25", "6/16/25", "Zain"),
        ("4",  "ERD Design",                   "3 days",  "6/5/25",  "6/9/25",  "Zain"),
        ("5",  "SRS Completion",               "3 days",  "6/11/25", "6/13/25", "Zain; Dr. Umer"),
        ("6",  "Develop Design",               "8 days",  "6/16/25", "6/27/25", "Zain"),
        ("7",  "Develop Interfaces",           "6 days",  "6/30/25", "7/8/25",  "Zain"),
        ("8",  "Class Diagram",                "6 days",  "6/30/25", "7/8/25",  "Zain"),
        ("9",  "Sequence Diagrams",            "4 days",  "7/9/25",  "7/14/25", "Zain"),
        ("10", "Design Phase Verification",    "4 days",  "7/15/25", "7/18/25", "Zain"),
        ("11", "Test Documentation",           "1 day",   "7/21/25", "7/21/25", "Zain; Dr. Umer"),
        ("12", "Implementation Phase",         "60 days", "7/22/25", "10/20/25","Zain"),
    ]
    for row_vals in tl_data:
        row = tl.add_row()
        for ci, val in enumerate(row_vals):
            pp = row.cells[ci].paragraphs[0]
            pp.alignment = WD_ALIGN_PARAGRAPH.CENTER
            _run(pp, val, size=10)
    cp2 = doc.add_paragraph()
    cp2.alignment = WD_ALIGN_PARAGRAPH.CENTER
    cp2.paragraph_format.space_after = Pt(14)
    _run(cp2, "Table 1.14  Project Timeline", size=11, italic=True)

    fig_box(doc, "1.1", "Timeline Chart",
            "Create using MS Project, Excel, or ProjectLibre")

    # 1.13 Gantt Chart
    h(doc, "1.13 Gantt Chart", 2)
    body(doc, ("This chart visually represents the project timeline, showing tasks, their "
               "durations, and dependencies. It includes bars for each task (e.g., requirement "
               "analysis, coding, testing) with start and end dates. This chart ensures clear "
               "scheduling and task overlap visibility."))
    fig_box(doc, "1.2", "Gantt Chart",
            "Create using MS Project, Excel, or ProjectLibre and insert screenshot here")


# ═════════════════════════════════════════════════════════════
#  CHAPTER 2 – SOFTWARE REQUIREMENTS SPECIFICATIONS
# ═════════════════════════════════════════════════════════════

def chapter2(doc):
    p(doc, before=120, after=10)
    p(doc, "CHAPTER NUMBER 2", align='center', size=24, bold=True, color=DARK_BLUE)
    p(doc, "SOFTWARE REQUIREMENTS", align='center', size=22, bold=True, color=DARK_BLUE)
    p(doc, "SPECIFICATIONS",        align='center', size=22, bold=True, color=DARK_BLUE)
    doc.add_page_break()

    # 2.1
    h(doc, "2.1 Introduction:", 2)
    body(doc, ("This document outlines the requirements for the Lawn Designer Dashboard, a "
               "web application designed to help users plan, design, and manage their lawns "
               "effectively. The tool combines a plant-recommendation engine, design layout "
               "generator, cost estimation, and maintenance scheduling into one integrated "
               "platform. Its primary goal is to offer an accessible and intuitive system for "
               "individuals and professionals to manage their outdoor spaces efficiently."))

    # 2.2 Existing Technologies
    h(doc, "2.2 EXISTING TECHNOLOGIES", 2)
    h(doc, "2.2.1 Introduction", 3)
    body(doc, ("Several tools already exist that address parts of the lawn and garden "
               "management problem. Each one works differently and has its own limitations. "
               "Below are some well-known tools and a comparison showing how the Lawn Designer "
               "Dashboard improves upon them."))

    existing = [
        ("2.2.2 iScape:",
         "Uses augmented reality to overlay landscaping designs on real photos of outdoor spaces.",
         "Requires a smartphone camera; no cost estimation or plant database for local conditions.",
         "We provide a web-based design layout generator with plant recommendations linked to soil type and climate zone."),
        ("2.2.3 Home Outside:",
         "A professional-grade landscape design application with drag-and-drop plant placement.",
         "Subscription-based pricing; steep learning curve for beginners; no maintenance scheduling.",
         "Our platform is free and beginner-friendly, with built-in maintenance scheduling."),
        ("2.2.4 PRO Landscape Home:",
         "Offers garden design tools with an extensive plant library and photo transformation.",
         "Desktop-only, paid software; does not provide cost estimations or fertiliser schedules.",
         "We include cost estimation and are accessible via any web browser."),
        ("2.2.5 Garden Planner (Growveg):",
         "An online garden and vegetable plot planner with seasonal planting guides.",
         "Focused on vegetable gardens; lacks lawn-specific grass recommendations or cost tools.",
         "We target full lawn management including grass, ornamental plants, and landscaping features."),
        ("2.2.6 PlantNet:",
         "An AI-powered plant identification application.",
         "Identifies plants from photos but does not assist with lawn design or scheduling.",
         "We go beyond identification and provide integrated design and maintenance planning."),
        ("2.2.7 SmartPlant:",
         "Provides personalised plant care reminders and identification.",
         "No design layout feature or cost estimation; focused only on care of existing plants.",
         "We cover the full lifecycle from planning to maintenance."),
        ("2.2.8 Lawn Love:",
         "A platform that connects homeowners with professional lawn care service providers.",
         "Depends on third-party service providers; no DIY design or self-management tools.",
         "We empower users to design and manage their lawns independently."),
        ("2.2.9 TaskEasy:",
         "An outdoor service marketplace that matches users with lawn care professionals.",
         "Service-booking only; no planning, design, or cost self-estimation tools.",
         "We integrate planning, design, cost estimation, and tracking in one self-service dashboard."),
    ]
    for heading_text, how, shortfall, better in existing:
        h(doc, heading_text, 3)
        for label, text in [
            ("•  How it works: ", how),
            ("•  Where it falls short: ", shortfall),
            ("•  What our system does better: ", better),
        ]:
            obj = doc.add_paragraph()
            obj.paragraph_format.left_indent  = Inches(0.25)
            obj.paragraph_format.space_before = Pt(0)
            obj.paragraph_format.space_after  = Pt(4)
            obj.paragraph_format.line_spacing = Pt(16)
            _run(obj, label,  size=12, bold=True)
            _run(obj, text,   size=12)

    h(doc, "2.2.10 Solution", 3)
    body(doc, "Summary of Issues in Existing Tools:")
    for b in ["Over-reliance on static rules or single-purpose functionality",
              "No integration of design, recommendation, cost, and scheduling in one tool",
              "Lack of locally-relevant plant databases and personalised recommendations"]:
        blt(doc, b)
    body(doc, "How the Lawn Designer Dashboard Solves These Issues:")
    for b in ["Combines design layout, plant recommendations, cost estimation, and scheduling",
              "Personalised recommendations based on climate zone, soil type, and preferences",
              "Free, web-based, and accessible to all users without specialist knowledge",
              "Supports ongoing maintenance with scheduling and progress tracking features"]:
        blt(doc, b)

    # 2.3 Functional Requirements
    h(doc, "2.3 Functional Requirements:", 2)
    body(doc, "Functional Requirements for this system are listed below.")

    fr_sections = [
        ("2.3.1 User Authentication",
         ["Allow new users to register with username, email, and password",
          "Support secure login and logout with session management",
          "Implement role-based access control (user and admin roles)",
          "Provide password hashing using bcrypt for security"]),
        ("2.3.2 Lawn Profile Management",
         ["Allow users to create, edit, and delete lawn profiles",
          "Capture lawn dimensions (length x width in metres)",
          "Record soil type, climate zone, sun exposure, and budget",
          "Support multiple profiles per user account"]),
        ("2.3.3 Plant and Grass Recommendation System",
         ["Generate personalised recommendations based on lawn profile parameters",
          "Filter recommendations by climate zone, soil type, and maintenance level",
          "Display plant details including growth habits, water needs, and sun requirements",
          "Allow users to save and shortlist recommended plants"]),
        ("2.3.4 Design Layout Generator",
         ["Create a visual grid-based layout of the user's lawn",
          "Allow drag-and-drop or selection of design elements (plants, paths, water features)",
          "Display a summary of selected elements with estimated coverage and quantities",
          "Save and export design layouts as PNG or PDF"]),
        ("2.3.5 Cost Estimation",
         ["Calculate total estimated setup cost based on selected plants and design elements",
          "Estimate annual maintenance cost based on lawn size and plant types",
          "Break down costs by category (plants, soil, equipment, labour estimate)",
          "Allow budget input and flag if design exceeds the specified budget"]),
        ("2.3.6 Maintenance Schedule Manager",
         ["Allow users to set up recurring maintenance tasks (mowing, watering, fertilising)",
          "Send in-app notifications or visual reminders for upcoming tasks",
          "Allow task completion tracking and history viewing",
          "Support custom task creation beyond the default schedule templates"]),
        ("2.3.7 Progress Tracker and Analytics",
         ["Display analytics on lawn score trends over time",
          "Show charts comparing different lawn profiles or time periods",
          "Track completed vs pending maintenance tasks",
          "Allow users to upload photos to document lawn progress"]),
        ("2.3.8 Feedback System",
         ["Allow users to rate the accuracy of recommendations",
          "Provide a text comment field for detailed feedback",
          "Store feedback in the database for admin review",
          "Use feedback data to improve recommendation quality"]),
        ("2.3.9 Admin Dashboard",
         ["Allow admin to view, edit, and delete user accounts",
          "Review and moderate user feedback and flagged content",
          "View system statistics such as total users, profiles, and analyses",
          "Access all user lawn profiles and analysis data for oversight"]),
        ("2.3.10 Report Generation",
         ["Generate a PDF summary report of a lawn profile and its recommendations",
          "Include cost estimates, design layout, and maintenance schedule in the report",
          "Allow users to download or print the report from the dashboard"]),
    ]
    for sec_heading, items in fr_sections:
        h(doc, sec_heading, 3)
        for item in items:
            blt(doc, item)

    # 2.4 Non-Functional Requirements
    h(doc, "2.4 Non-Functional Requirements", 2)
    nfr = [
        ("2.4.1 Performance:",
         ["Respond to user requests within 3 seconds under normal conditions",
          "Generate plant recommendations and cost estimates within 5 seconds"]),
        ("2.4.2 Usability",
         ["Ensure the GUI is intuitive with tooltips for first-time users",
          "Display results in visually clear dashboards with charts and summaries"]),
        ("2.4.3 Compatibility",
         ["Run on Windows, macOS, and Linux operating systems",
          "Compatible with Chrome, Firefox, Edge, and Safari browsers"]),
        ("2.4.4 Security",
         ["Store user data locally; no external cloud storage without permission",
          "Hash all passwords using bcrypt",
          "Implement session-based authentication with secure cookie handling",
          "Predefined admin account created during setup with restricted access"]),
        ("2.4.5 Scalability",
         ["Handle up to 500+ user accounts without significant performance loss",
          "Database designed to efficiently scale to 10,000+ lawn profile records"]),
        ("2.4.6 Accuracy",
         ["Recommendation engine accuracy validated against known horticultural guidelines",
          "Cost estimations within ±10% of average market rates"]),
    ]
    for sec_heading, items in nfr:
        h(doc, sec_heading, 3)
        for item in items:
            blt(doc, item)

    # 2.5 Constraints
    h(doc, "2.5 Constraints", 2)
    body(doc, ("Users must have a PC or laptop with internet access and a minimum of 4 GB "
               "RAM for smooth operations. Lawn design recommendations are based on the "
               "available plant database and do not substitute for professional horticultural "
               "advice. Cost estimations are suggestive and based on average market rates "
               "and may vary by region."))

    # 2.6 Major Inputs and Outputs
    h(doc, "2.6 Major Inputs and Outputs:", 2)
    h(doc, "2.6.1 Major Inputs:", 3)
    numbered_list(doc, [
        "User registration data (username, email, password)",
        "Login credentials (username/email, password)",
        "Lawn profile data (dimensions, soil type, climate zone, budget, preferences)",
        "Design layout selections (plant types, quantities, positions)",
        "Maintenance task preferences (frequency, task type)",
        "User feedback data (rating, comments)",
        "Admin management actions (view, edit, delete users or data)",
    ])
    h(doc, "2.6.2 Major Outputs:", 3)
    numbered_list(doc, [
        "User registration confirmation and login access",
        "Personalised plant and grass recommendations list",
        "Visual design layout of the lawn",
        "Detailed cost estimation breakdown",
        "Maintenance schedule with reminders",
        "Analytics charts and progress reports",
        "PDF summary report of lawn profile and plans",
        "Feedback acknowledgement and storage confirmation",
    ])

    # 2.7 Use Case Diagram
    h(doc, "2.7 Use Case Diagram:", 2)
    body(doc, ("The Use Case Diagram illustrates interactions between the User and Admin "
               "actors. The User initiates all core use cases. The Admin uses a predefined "
               "account for Login and accesses administrative functions such as Manage Users "
               "and Review Analysis Data."))
    fig_box(doc, "2.1", "Use Case Diagram")

    # 2.8 Use Case Descriptions
    h(doc, "2.8 Use Case Descriptions:", 2)

    h(doc, "2.8.1 Sign Up", 3)
    body(doc, ("Describes how a new user registers by entering username, email, and password. "
               "The system validates the inputs and confirms successful account creation."))
    uc_table(doc, "2.1", {
        'id':     "UC1",
        'name':   "Sign Up",
        'actors': "User",
        'pre':    "The user is not already registered. The application is running.",
        'post':   "User is successfully registered. System stores credentials securely.",
        'steps':  ["1. The user opens the application.",
                   "2. The system displays the registration screen.",
                   "3. The user enters username, email, and password.",
                   "4. The system validates the entered data.",
                   "5. The system confirms successful registration."],
        'alt':    ["• Invalid Email Format: System prompts for a valid email.",
                   "• Username Already Taken: System requests a different username.",
                   "• Weak Password: System prompts for a stronger password."],
        'freq':   "Once per user",
    })

    h(doc, "2.8.2 Login", 3)
    body(doc, ("Explains the process of a registered user or admin logging in with credentials. "
               "The system checks credentials and directs the actor to the appropriate dashboard."))
    uc_table(doc, "2.2", {
        'id':     "UC2",
        'name':   "Login",
        'actors': "User, Admin",
        'pre':    "The user has already registered. The user has the correct credentials.",
        'post':   "User/Admin is logged in and redirected to the appropriate dashboard.",
        'steps':  ["1. The user opens the application.",
                   "2. The system displays the login screen.",
                   "3. The user enters email and password.",
                   "4. The system validates the credentials.",
                   "5. The system redirects to the appropriate dashboard."],
        'alt':    ["• Incorrect Password: System prompts to re-enter the password.",
                   "• User Not Registered: System directs user to the registration page.",
                   "• Role Mismatch: System restricts access and prompts correct login."],
        'freq':   "Frequently",
    })

    h(doc, "2.8.3 Create Lawn Profile", 3)
    body(doc, "Describes how a user creates a new lawn profile by entering lawn details.")
    uc_table(doc, "2.3", {
        'id':     "UC3",
        'name':   "Create Lawn Profile",
        'actors': "User",
        'pre':    "The user is logged in.",
        'post':   "Lawn profile is saved to the database.",
        'steps':  ["1. User selects 'Create New Lawn Profile'.",
                   "2. System displays the lawn profile form.",
                   "3. User enters lawn name, dimensions, soil type, climate zone, and budget.",
                   "4. System validates the entered data.",
                   "5. System saves the profile and confirms success."],
        'alt':    ["• Incomplete Data: System highlights missing required fields.",
                   "• Invalid Dimensions: System requests valid numeric values.",
                   "• Database Error: System notifies user to try again."],
        'freq':   "Occasionally",
    })

    h(doc, "2.8.4 Get Plant Recommendations", 3)
    body(doc, "Covers how the system generates personalised plant and grass recommendations based on the lawn profile.")
    uc_table(doc, "2.4", {
        'id':     "UC4",
        'name':   "Get Plant Recommendations",
        'actors': "User",
        'pre':    "User has a saved lawn profile.",
        'post':   "A personalised list of recommended plants and grasses is displayed.",
        'steps':  ["1. User selects a lawn profile and clicks 'Get Recommendations'.",
                   "2. System analyses the profile parameters.",
                   "3. System queries the plant database.",
                   "4. System displays the recommended plants with details.",
                   "5. User can save or shortlist preferred plants."],
        'alt':    ["• No Matching Plants: System suggests adjusting profile parameters.",
                   "• API Error: System falls back to the local database."],
        'freq':   "Repeatedly",
    })

    h(doc, "2.8.5 Generate Design Layout", 3)
    body(doc, "Describes the process of generating a visual grid-based lawn design layout.")
    uc_table(doc, "2.5", {
        'id':     "UC5",
        'name':   "Generate Design Layout",
        'actors': "User",
        'pre':    "User has a saved lawn profile and selected plants.",
        'post':   "A visual design layout is generated and displayed.",
        'steps':  ["1. User selects 'Generate Design Layout' for a lawn profile.",
                   "2. System creates a grid based on lawn dimensions.",
                   "3. User places selected plants and features on the grid.",
                   "4. System calculates coverage and quantities.",
                   "5. System displays the completed layout with a summary."],
        'alt':    ["• Dimension Error: System requests valid dimensions.",
                   "• No Plants Selected: System prompts user to select plants first."],
        'freq':   "Repeatedly",
    })

    h(doc, "2.8.6 Calculate Cost Estimate", 3)
    body(doc, "Describes how the system calculates setup and maintenance cost estimates.")
    uc_table(doc, "2.6", {
        'id':     "UC6",
        'name':   "Calculate Cost Estimate",
        'actors': "User",
        'pre':    "User has a design layout with selected plants and features.",
        'post':   "A detailed cost estimation breakdown is displayed.",
        'steps':  ["1. User selects 'Calculate Cost Estimate'.",
                   "2. System retrieves the design layout and selected elements.",
                   "3. System applies cost data for each element.",
                   "4. System calculates total setup and annual maintenance cost.",
                   "5. System displays the itemised cost breakdown."],
        'alt':    ["• Budget Exceeded: System highlights over-budget items.",
                   "• Missing Price Data: System uses average market rate estimates."],
        'freq':   "Repeatedly",
    })

    h(doc, "2.8.7 Schedule Maintenance", 3)
    body(doc, "Describes how users set up recurring lawn maintenance schedules.")
    uc_table(doc, "2.7", {
        'id':     "UC7",
        'name':   "Schedule Maintenance",
        'actors': "User",
        'pre':    "User is logged in and has a lawn profile.",
        'post':   "Maintenance schedule saved; reminders activated.",
        'steps':  ["1. User selects 'Maintenance Schedule'.",
                   "2. System displays default schedule templates.",
                   "3. User configures or customises tasks and frequencies.",
                   "4. System saves the schedule.",
                   "5. System confirms and activates reminders."],
        'alt':    ["• Invalid Date/Frequency: System requests valid schedule parameters.",
                   "• No Profile Found: System prompts user to create a profile first."],
        'freq':   "Occasionally",
    })

    h(doc, "2.8.8 Provide Feedback", 3)
    body(doc, "Describes the user submitting feedback on recommendation accuracy.")
    uc_table(doc, "2.8", {
        'id':     "UC8",
        'name':   "Provide Feedback",
        'actors': "User",
        'pre':    "User has received plant recommendations or used a system feature.",
        'post':   "Feedback is stored in the database for admin review.",
        'steps':  ["1. User selects 'Provide Feedback'.",
                   "2. System displays the feedback form.",
                   "3. User provides a rating and optional comments.",
                   "4. User submits the feedback.",
                   "5. System confirms and stores the feedback."],
        'alt':    ["• Feedback Not Submitted: System notifies user of submission error.",
                   "• Network Error: System prompts user to retry."],
        'freq':   "Occasionally",
    })

    h(doc, "2.8.9 Admin Manage Users", 3)
    body(doc, "Describes how the admin manages user accounts.")
    uc_table(doc, "2.9", {
        'id':     "UC9",
        'name':   "Admin Manage Users",
        'actors': "Admin",
        'pre':    "Admin is logged in with admin privileges. User database exists.",
        'post':   "User account is viewed, edited, or deleted. Database updated.",
        'steps':  ["1. Admin selects 'Manage Users'.",
                   "2. System displays a list of user accounts.",
                   "3. Admin chooses an action (view, edit, or delete).",
                   "4. System processes the action.",
                   "5. System confirms the action success."],
        'alt':    ["• User Not Found: System notifies admin.",
                   "• Permission Denied: System restricts unauthorised actions.",
                   "• Database Error: Admin prompted to try again."],
        'freq':   "Occasionally",
    })

    h(doc, "2.8.10 Logout", 3)
    body(doc, "Describes the user ending their session.")
    uc_table(doc, "2.10", {
        'id':     "UC10",
        'name':   "Logout",
        'actors': "User, Admin",
        'pre':    "User is logged into the system.",
        'post':   "User is logged out; session cleared; redirected to login screen.",
        'steps':  ["1. User selects 'Logout'.",
                   "2. System clears the session data.",
                   "3. System redirects to the login screen."],
        'alt':    ["• Session Error: System notifies user to try again."],
        'freq':   "Occasionally",
    })

    # 2.9 SSDs
    h(doc, "2.9 System Sequence Diagrams", 2)
    body(doc, ("An interaction diagram which shows the interactions between the external actor "
               "and the system, and the events generated by those actors, is called a System "
               "Sequence Diagram (SSD)."))

    ssds = [
        ("2.9.1 Sign Up",
         "2.2", "Sign Up System Sequence Diagram",
         ("This SSD shows the user entering registration details (username, email, password) "
          "and the system validating and storing them before confirming successful registration.")),
        ("2.9.2 Login",
         "2.3", "Login System Sequence Diagram",
         ("This SSD depicts the user or admin inputting login credentials, the system verifying "
          "them, and granting access to the appropriate dashboard.")),
        ("2.9.3 Create Lawn Profile",
         "2.4", "Create Lawn Profile System Sequence Diagram",
         ("This SSD shows the user submitting lawn profile details, the system validating the "
          "data, saving the profile to the database, and returning a success confirmation.")),
        ("2.9.4 Get Plant Recommendations",
         "2.5", "Get Plant Recommendations System Sequence Diagram",
         ("This SSD shows the user requesting recommendations for a lawn profile and the system "
          "querying the plant database to return a personalised recommendation list.")),
        ("2.9.5 Generate Design Layout",
         "2.6", "Generate Design Layout System Sequence Diagram",
         ("This SSD shows the user selecting design elements and the system generating a visual "
          "grid layout with a coverage and quantity summary.")),
        ("2.9.6 Calculate Cost Estimate",
         "2.7", "Calculate Cost Estimate System Sequence Diagram",
         ("This SSD shows the user requesting a cost estimate and the system calculating "
          "and returning an itemised cost breakdown for setup and maintenance.")),
        ("2.9.7 Schedule Maintenance",
         "2.8", "Schedule Maintenance System Sequence Diagram",
         ("This SSD shows the user configuring maintenance tasks and the system saving the "
          "schedule and activating reminders.")),
        ("2.9.8 Provide Feedback",
         "2.9", "Provide Feedback System Sequence Diagram",
         ("This SSD shows the user submitting a rating and comments, and the system recording "
          "the feedback in the database.")),
        ("2.9.9 Admin Manage Users",
         "2.10", "Admin Manage Users System Sequence Diagram",
         ("This SSD shows the admin selecting user management options and the system "
          "performing the requested action (view/edit/delete) and confirming the result.")),
        ("2.9.10 Logout",
         "2.11", "Logout System Sequence Diagram",
         ("This SSD depicts the user selecting logout and the system terminating the session "
          "and redirecting to the login screen.")),
    ]
    for sec_title, fig_num, fig_cap, desc in ssds:
        h(doc, sec_title, 3)
        body(doc, desc)
        fig_box(doc, fig_num, fig_cap)

    # 2.10 Domain Model
    h(doc, "2.10 Domain Model", 2)
    body(doc, ("The Domain Model shows the main entities: User, LawnProfile, PlantDatabase, "
               "DesignLayout, CostEstimate, MaintenanceSchedule, Feedback, and Session — with "
               "their attributes and relationships. It illustrates connections such as a User "
               "creating multiple LawnProfiles, to clarify the system's core concepts."))
    fig_box(doc, "2.12", "Domain Model")

    # 2.11 ERD
    h(doc, "2.11 Entity-Relationship Model", 2)
    body(doc, ("This diagram maps the database structure in standard format, showing entities "
               "such as users, lawn_profiles, plants, recommendations, designs, costs, "
               "maintenance_schedules, and feedback — with their attributes, primary/foreign "
               "keys, and relationships."))
    fig_box(doc, "2.13", "Entity Relationship Diagram")


# ═════════════════════════════════════════════════════════════
#  CHAPTER 3 – SOFTWARE DESIGN DESCRIPTION
# ═════════════════════════════════════════════════════════════

def chapter3(doc):
    p(doc, before=120, after=10)
    p(doc, "CHAPTER NUMBER 3", align='center', size=24, bold=True, color=DARK_BLUE)
    p(doc, "SOFTWARE DESIGN",  align='center', size=22, bold=True, color=DARK_BLUE)
    p(doc, "DESCRIPTION",      align='center', size=22, bold=True, color=DARK_BLUE)
    doc.add_page_break()

    h(doc, "3.1 Introduction", 2)
    body(doc, ("The Software Design Description (SDD) is a representation of a software "
               "design used to communicate system design information to all stakeholders. "
               "It shows how the software system will be structured to satisfy the requirements "
               "identified in Chapter 2."))

    # 3.2 Sequence Diagrams
    h(doc, "3.2 Sequence Diagrams", 2)
    body(doc, ("A sequence diagram is an interaction diagram that shows how objects operate "
               "with one another and in what order. It depicts the objects and classes involved "
               "in the scenario and the sequence of messages exchanged between the objects "
               "needed to carry out the functionality of the scenario. Sequence diagrams are "
               "developed against the use cases."))

    seq_diagrams = [
        ("3.2.1 Signup",
         "3.1", "Signup Sequence Diagram",
         ("This diagram shows what happens if a user already exists or how a new user signs up. "
          "It shows credentials validation and, if correct, the success message of registration.")),
        ("3.2.2 Login",
         "3.2", "Login Sequence Diagram",
         ("This diagram shows how the system interacts when a user or admin enters login "
          "credentials, validates the role, retrieves the user from the database, and redirects "
          "to the appropriate dashboard.")),
        ("3.2.3 Create Lawn Profile",
         "3.3", "Create Lawn Profile Sequence Diagram",
         ("This diagram shows how the controller coordinates with the LawnProfile and Database "
          "objects to validate profile data, persist it, and return a success confirmation.")),
        ("3.2.4 Get Plant Recommendations",
         "3.4", "Get Plant Recommendations Sequence Diagram",
         ("This diagram shows how the controller interacts with the PlantDatabase and "
          "RecommendationEngine to query plants matching the profile, and returns a curated list.")),
        ("3.2.5 Generate Design Layout",
         "3.5", "Generate Design Layout Sequence Diagram",
         ("This diagram shows how the DesignGenerator receives the lawn profile and selected "
          "plants, creates the grid layout, computes quantities, and returns the design to the "
          "controller.")),
        ("3.2.6 Calculate Cost Estimate",
         "3.6", "Calculate Cost Estimate Sequence Diagram",
         ("This diagram shows how the CostCalculator retrieves element pricing from the "
          "database, computes setup and maintenance totals, and returns an itemised breakdown.")),
        ("3.2.7 Schedule Maintenance",
         "3.7", "Schedule Maintenance Sequence Diagram",
         ("This diagram shows how the MaintenanceManager receives task configurations, saves "
          "them to the database, and activates the reminder system.")),
        ("3.2.8 Provide Feedback",
         "3.8", "Provide Feedback Sequence Diagram",
         ("This diagram shows how user feedback (rating, comment) flows through the controller "
          "to the Feedback class and is stored in the database.")),
        ("3.2.9 Admin Manage Users",
         "3.9", "Admin Manage Users Sequence Diagram",
         ("This diagram shows how the Admin interacts with the controller, User class, and "
          "database to view, edit, or delete user accounts, with the database confirming each "
          "update.")),
        ("3.2.10 Logout",
         "3.10", "Logout Sequence Diagram",
         ("This diagram shows how the logout action calls terminateSession() on the Session "
          "class and the system redirects to the login screen.")),
    ]
    for sec_title, fig_num, fig_cap, desc in seq_diagrams:
        h(doc, sec_title, 3)
        body(doc, desc)
        fig_box(doc, fig_num, fig_cap)

    # 3.3 Class Diagram
    h(doc, "3.3 Class Diagram", 2)
    body(doc, ("The class diagram illustrates the system's classes, their attributes, methods, "
               "and relationships. It shows entities such as User, Admin, LawnProfile, "
               "PlantDatabase, DesignGenerator, CostCalculator, MaintenanceManager, "
               "FeedbackManager, and ReportGenerator with their interactions. This clarifies "
               "the software's structure for developers."))
    fig_box(doc, "3.11", "Class Diagram")

    # 3.4 Swimlane
    h(doc, "3.4 Swimlane Diagram", 2)
    body(doc, ("The Swimlane Diagram details the user's actions (creating an account, building "
               "a lawn profile, requesting recommendations, scheduling maintenance, providing "
               "feedback) alongside the system's validation and processing steps, and the "
               "database operations that persist results."))
    fig_box(doc, "3.12", "Swimlane Diagram")

    # 3.5 Interface Design
    h(doc, "3.5 Interface Design:", 2)
    body(doc, ("Interface design is the process of creating prototypes of screen layouts. "
               "In this section, interfaces are drawn based on requirements. These prototypes "
               "are used as the basis for actual development during the implementation phase."))

    interfaces = [
        ("3.5.1 Login Interface",           "3.13"),
        ("3.5.2 Signup Interface",          "3.14"),
        ("3.5.3 Dashboard Interface",       "3.15"),
        ("3.5.4 Lawn Profile Creation Interface", "3.16"),
        ("3.5.5 Plant Recommendations Interface", "3.17"),
        ("3.5.6 Design Layout Interface",   "3.18"),
        ("3.5.7 Cost Estimation Interface", "3.19"),
        ("3.5.8 Maintenance Schedule Interface", "3.20"),
        ("3.5.9 Analytics Dashboard Interface",  "3.21"),
        ("3.5.10 Admin Dashboard Interface",     "3.22"),
    ]
    for iface_title, fig_num in interfaces:
        h(doc, iface_title, 3)
        fig_box(doc, fig_num, iface_title.split(" ", 1)[1],
                "Create mockup using Figma or draw by hand and insert screenshot")


# ═════════════════════════════════════════════════════════════
#  CHAPTER 4 – SOFTWARE IMPLEMENTATION & TESTING
# ═════════════════════════════════════════════════════════════

def chapter4(doc):
    p(doc, before=120, after=10)
    p(doc, "CHAPTER NUMBER 4",          align='center', size=24, bold=True, color=DARK_BLUE)
    p(doc, "SOFTWARE IMPLEMENTATION",   align='center', size=22, bold=True, color=DARK_BLUE)
    p(doc, "& TESTING",                 align='center', size=22, bold=True, color=DARK_BLUE)
    doc.add_page_break()

    # ── 4.1 Implementation ──────────────────────────────────
    h(doc, "4.1 IMPLEMENTATION", 2)

    h(doc, "4.1.1 Introduction", 3)
    body(doc, ("The Lawn Designer Dashboard is a web-based lawn management system designed to "
               "provide an easy and smooth user experience. It combines plant science data, "
               "cost modelling, and scheduling logic to help users plan and maintain their "
               "lawns efficiently. The application is developed using Flask and allows users "
               "to create lawn profiles, view design layouts, receive recommendations, estimate "
               "costs, and schedule maintenance. Administrators manage users and review content "
               "through a dedicated admin interface."))

    h(doc, "4.1.2 Approach", 3)
    body(doc, ("The development of the Lawn Designer Dashboard follows an iterative approach, "
               "where the system is improved step by step through testing and validation. Each "
               "stage focuses on meeting user needs and improving system performance."))

    h(doc, "Key Stages of Implementation", 4)
    stages = [
        ("1. Requirement Analysis:",
         ["Identify functional and non-functional requirements",
          "Define user roles and system boundaries",
          "Document use cases and system interactions"]),
        ("2. System Design:",
         ["Design UML diagrams (class, sequence, use case, ERD)",
          "Create database schema and API endpoint structure",
          "Design UI wireframes and navigation flow"]),
        ("3. Development:",
         ["Implement user registration, login, and session management",
          "Build lawn profile creation and management",
          "Develop plant recommendation engine with database queries",
          "Create design layout generator with grid system",
          "Implement cost calculation module",
          "Build maintenance scheduling system with reminders",
          "Integrate Google Gemini API for AI-powered landscaping tips",
          "Develop analytics dashboard with Chart.js visualisations",
          "Build admin dashboard for user and content management",
          "Implement feedback collection and storage system"]),
        ("4. Testing:",
         ["Unit testing of individual components",
          "Integration testing of the full workflow pipeline",
          "System testing of complete user journeys",
          "Acceptance testing to confirm requirements are met"]),
    ]
    for stage_title, items in stages:
        h(doc, stage_title, 4)
        for item in items:
            blt(doc, item)

    h(doc, "4.1.3 Front-End Design", 3)
    body(doc, ("The front end of the Lawn Designer Dashboard is a responsive web interface "
               "built using Flask and Jinja2 templates. It is designed to be simple, clean, "
               "and accessible on all devices."))
    h(doc, "Main Screens and Features", 4)
    screens = [
        "Landing Page: Introduction with login and registration options",
        "Login Page: Secure user authentication with input validation",
        "Registration Page: New account creation with input checks",
        "Dashboard: Main user area for lawn profile management and quick navigation",
        ("Analysis / Results Page: Recommendations list with plant details, "
         "design layout preview, cost breakdown, and maintenance summary"),
        "Saved Profiles Page: View, edit, and delete saved lawn profiles",
        "Analytics Dashboard: Charts showing cost trends and maintenance progress",
        "Maintenance Schedule Page: Calendar view of upcoming and completed tasks",
        "Design Layout Page: Interactive grid for placing plants and features",
        "Cost Estimator Page: Itemised cost breakdown with budget comparison",
        "Beauty Tips / Landscaping Tips Page: AI-powered advice via Gemini API chat interface",
        "Settings Page: Account and privacy management",
        "Help Page: User guides and FAQs",
    ]
    for s in screens:
        blt(doc, s)
    h(doc, "Admin Features", 4)
    for s in ["Admin Dashboard: System overview with user and activity statistics",
              "User Management: View, edit, or delete user accounts",
              "Feedback Review: Review and moderate user feedback",
              "Content Management: Manage plant database entries"]:
        blt(doc, s)

    h(doc, "4.1.4 APIs and Libraries Used", 3)
    body(doc, "The Lawn Designer Dashboard uses the following libraries and APIs:")
    libs = [
        ("Flask",            "Web framework for routing and session management"),
        ("Werkzeug",         "Security and utility functions"),
        ("SQLite3",          "Local relational database"),
        ("Jinja2",           "HTML templating engine"),
        ("Bootstrap / Tailwind CSS", "Responsive UI framework"),
        ("Chart.js",         "Data visualisation in analytics dashboard"),
        ("bcrypt",           "Secure password hashing"),
        ("Pandas",           "Data analysis and CSV export"),
        ("Pillow (PIL)",     "Image processing for lawn photos"),
        ("Google Gemini API","AI-powered landscaping tips and recommendations"),
        ("python-dotenv",    "Environment variable management"),
        ("Werkzeug",         "Secure file handling"),
    ]
    for lib, desc in libs:
        obj = doc.add_paragraph()
        obj.paragraph_format.left_indent  = Inches(0.3)
        obj.paragraph_format.space_before = Pt(0)
        obj.paragraph_format.space_after  = Pt(3)
        obj.paragraph_format.line_spacing = Pt(16)
        _run(obj, f"•  {lib}", size=12, bold=True)
        _run(obj, f": {desc}", size=12)

    h(doc, "4.1.5 Database Structure", 3)
    body(doc, "The SQLite database contains the following main tables:")
    tables_db = [
        ("users",                "Stores user account data including hashed passwords and roles"),
        ("lawn_profiles",        "Stores lawn profile data: dimensions, soil type, climate zone, budget"),
        ("plants",               "Plant database with name, type, climate compatibility, care requirements"),
        ("recommendations",      "Links users/profiles to recommended plants"),
        ("design_layouts",       "Stores saved design grid configurations"),
        ("cost_estimates",       "Stores itemised cost calculations per design"),
        ("maintenance_schedules","Stores recurring maintenance tasks and frequencies"),
        ("feedback",             "Stores user ratings and comments"),
        ("sessions",             "Manages active user sessions"),
    ]
    for tbl, desc in tables_db:
        obj = doc.add_paragraph()
        obj.paragraph_format.left_indent  = Inches(0.3)
        obj.paragraph_format.space_before = Pt(0)
        obj.paragraph_format.space_after  = Pt(3)
        obj.paragraph_format.line_spacing = Pt(16)
        _run(obj, f"•  {tbl}", size=12, bold=True)
        _run(obj, f": {desc}", size=12)

    h(doc, "4.1.6 Data Pre-Processing", 3)
    body(doc, "Before generating recommendations, input data is pre-processed to ensure accuracy:")
    for item in [
        "Dimension Validation: Width and length must be positive numeric values",
        "Climate Zone Normalisation: Zone names standardised to match the plant database",
        "Budget Parsing: Budget values parsed and validated as floats",
        "Soil Type Matching: Input soil type matched against predefined categories",
        "Image Processing: Uploaded lawn photos resized and validated using Pillow",
        "Text Sanitisation: User inputs sanitised to prevent SQL injection and XSS attacks",
    ]:
        blt(doc, item)

    # ── 4.2 Testing ─────────────────────────────────────────
    h(doc, "4.2 TESTING", 2)

    h(doc, "4.2.1 Introduction", 3)
    body(doc, ("A Software Test Document determines whether the system under test satisfies "
               "requirements and works correctly. Developing test cases also helps find "
               "problems in the requirements or design of an application."))

    h(doc, "4.2.2 Test Plan", 3)
    body(doc, ("Test planning ensures there is a list of tasks and milestones to track the "
               "progress of quality assurance. The test plan determines the scope, the risks "
               "to be tested, and defines pass/fail criteria."))
    h(doc, "Test Objectives", 4)
    for obj_text in [
        "To verify that all functional requirements are correctly implemented",
        "To validate non-functional requirements such as performance, usability, and security",
        "To identify and fix defects before system release",
        "To ensure system reliability and stability across all major workflows",
    ]:
        blt(doc, obj_text)

    h(doc, "4.2.3 Features For Testing", 3)
    body(doc, "Features to be tested are the following:")
    numbered_list(doc, [
        "Sign Up",
        "Login",
        "Create Lawn Profile",
        "Get Plant Recommendations",
        "Generate Design Layout",
        "Calculate Cost Estimate",
        "Schedule Maintenance",
        "Provide Feedback",
        "View Saved Profiles / History",
        "Admin Login",
        "Admin User Management",
    ])

    h(doc, "4.2.4 Test Cases", 3)

    # TC 1
    h(doc, "1. Sign Up", 4)
    tc_table(doc, "4.1", {
        'id':       "T1",
        'name':     "Sign Up",
        'desc':     "Check if a new user can register successfully.",
        'tester':   "User",
        'setup':    "Application installed and running on the web.",
        'inst':     ["Launch Lawn Designer Dashboard.",
                     "Click on Register.",
                     "Enter username as 'zainabbas', email as 'zain@example.com', password as 'Pass@1234'.",
                     "Click Create Account."],
        'expected': ["New user account created successfully.",
                     "Success message displayed.",
                     "User redirected to login page."],
        'actual':   ["Navigated to /signup page successfully.",
                     "Entered valid credentials.",
                     "Clicked 'Sign Up' button.",
                     "Success message displayed: 'Account created successfully. Please login.'",
                     "Redirected to /login page.",
                     "Database verified: new user record created with bcrypt hashed password and role 'user'."],
        'status':   "Pass",
    })

    # TC 2
    h(doc, "2. Login", 4)
    tc_table(doc, "4.2", {
        'id':       "T2",
        'name':     "Login",
        'desc':     "Check if a registered user can log in successfully.",
        'tester':   "User",
        'setup':    "User is already registered in the system.",
        'inst':     ["Navigate to the Login page.",
                     "Enter email: 'zain@example.com' and password: 'Pass@1234'.",
                     "Click Login."],
        'expected': ["User logged in successfully.",
                     "User redirected to the main dashboard."],
        'actual':   ["Navigated to /login page.",
                     "Entered valid credentials and clicked 'Login'.",
                     "Session created successfully.",
                     "Success message: 'Login successful. Welcome back!'",
                     "Redirected to /dashboard. Dashboard displayed correctly."],
        'status':   "Pass",
    })

    # TC 3
    h(doc, "3. Create Lawn Profile", 4)
    tc_table(doc, "4.3", {
        'id':       "T3",
        'name':     "Create Lawn Profile",
        'desc':     "Check if a logged-in user can create a new lawn profile.",
        'tester':   "User",
        'setup':    "User is logged in and on the dashboard.",
        'inst':     ["Click 'Create New Lawn Profile'.",
                     "Enter lawn name: 'My Garden', dimensions: 10m x 8m.",
                     "Select soil type: 'Clay', climate zone: 'Temperate', budget: Rs. 50,000.",
                     "Click Save Profile."],
        'expected': ["Lawn profile saved successfully.",
                     "Profile appears in the user's profile list.",
                     "Success confirmation message displayed."],
        'actual':   ["Navigated to /create-profile.",
                     "Filled in all required fields.",
                     "Clicked 'Save Profile'.",
                     "Success message: 'Lawn profile created successfully.'",
                     "Profile visible in the profile list with correct data.",
                     "Database record confirmed."],
        'status':   "Pass",
    })

    # TC 4
    h(doc, "4. Get Plant Recommendations", 4)
    tc_table(doc, "4.4", {
        'id':       "T4",
        'name':     "Plant Recommendations",
        'desc':     "Test that the system generates relevant plant recommendations based on the lawn profile.",
        'tester':   "User",
        'setup':    "User is logged in and has a saved lawn profile.",
        'inst':     ["Select a lawn profile.",
                     "Click 'Get Recommendations'.",
                     "View the recommendations list."],
        'expected': ["System displays a list of recommended plants.",
                     "Plants are relevant to the climate zone and soil type.",
                     "Each plant shows name, care requirements, and suitability."],
        'actual':   ["Selected profile 'My Garden'.",
                     "Clicked 'Get Recommendations'.",
                     "System returned 12 recommended plants within 4 seconds.",
                     "All plants matched clay soil + temperate zone criteria.",
                     "Plant details displayed correctly."],
        'status':   "Pass",
    })

    # TC 5
    h(doc, "5. Generate Design Layout", 4)
    tc_table(doc, "4.5", {
        'id':       "T5",
        'name':     "Design Layout Generation",
        'desc':     "Test that the system generates a visual design layout for the lawn.",
        'tester':   "User",
        'setup':    "User has a lawn profile and has selected plants.",
        'inst':     ["Select a lawn profile.",
                     "Click 'Generate Design Layout'.",
                     "Place selected plants on the grid.",
                     "View the layout summary."],
        'expected': ["Grid layout generated matching lawn dimensions.",
                     "User can place plants on the grid.",
                     "Coverage and quantity summary displayed.",
                     "Layout can be saved."],
        'actual':   ["Layout grid generated: 10m x 8m.",
                     "Placed 5 plant types on the grid.",
                     "Coverage summary shown: 65% coverage.",
                     "Quantities calculated correctly.",
                     "Layout saved successfully."],
        'status':   "Pass",
    })

    # TC 6
    h(doc, "6. Calculate Cost Estimate", 4)
    tc_table(doc, "4.6", {
        'id':       "T6",
        'name':     "Cost Estimation",
        'desc':     "Test that the cost estimation module calculates correct setup and maintenance costs.",
        'tester':   "User",
        'setup':    "User has a design layout with selected elements.",
        'inst':     ["Select a design layout.",
                     "Click 'Calculate Cost Estimate'.",
                     "Review the itemised cost breakdown."],
        'expected': ["Itemised setup cost displayed per element.",
                     "Annual maintenance cost estimated.",
                     "Total cost compared to budget.",
                     "Budget exceeded flag shown if applicable."],
        'actual':   ["Selected design layout with 5 plant types.",
                     "Setup cost calculated: Rs. 32,400.",
                     "Annual maintenance: Rs. 8,200.",
                     "Total within Rs. 50,000 budget – no flag.",
                     "Itemised breakdown displayed correctly."],
        'status':   "Pass",
    })

    # TC 7
    h(doc, "7. Schedule Maintenance", 4)
    tc_table(doc, "4.7", {
        'id':       "T7",
        'name':     "Maintenance Scheduling",
        'desc':     "Test that the user can create and save a maintenance schedule.",
        'tester':   "User",
        'setup':    "User is logged in and has a lawn profile.",
        'inst':     ["Navigate to 'Maintenance Schedule'.",
                     "Select tasks: Mowing (weekly), Watering (daily), Fertilising (monthly).",
                     "Set start date and confirm.",
                     "Click Save Schedule."],
        'expected': ["Schedule saved successfully.",
                     "Tasks displayed in the schedule view.",
                     "Reminder system activated."],
        'actual':   ["Navigated to /schedule.",
                     "Selected 3 maintenance tasks with frequencies.",
                     "Clicked 'Save Schedule'.",
                     "Success message: 'Maintenance schedule saved.'",
                     "Tasks visible in calendar view.",
                     "Reminders activated."],
        'status':   "Pass",
    })

    # TC 8
    h(doc, "8. Provide Feedback", 4)
    tc_table(doc, "4.8", {
        'id':       "T8",
        'name':     "Feedback Submission",
        'desc':     "Test that the user can submit feedback on recommendations.",
        'tester':   "User",
        'setup':    "User has received plant recommendations.",
        'inst':     ["Click 'Provide Feedback'.",
                     "Select 4 stars and enter comment: 'Very helpful recommendations!'",
                     "Click Submit Feedback."],
        'expected': ["Feedback submitted successfully.",
                     "Confirmation message displayed.",
                     "Feedback stored in database."],
        'actual':   ["Feedback form opened successfully.",
                     "4-star rating selected and comment entered.",
                     "Clicked 'Submit Feedback'.",
                     "Confirmation: 'Thank you for your feedback!'",
                     "Database record confirmed: rating=4, comment stored."],
        'status':   "Pass",
    })

    # TC 9
    h(doc, "9. View Saved Profiles / History", 4)
    tc_table(doc, "4.9", {
        'id':       "T9",
        'name':     "View History / Saved Analyses",
        'desc':     "Verify that users can view their previously saved lawn profiles and analyses.",
        'tester':   "User",
        'setup':    "User is logged in and has at least one saved lawn profile.",
        'inst':     ["Navigate to 'Saved Profiles' or 'History'.",
                     "View list of saved profiles.",
                     "Click on a profile to view details."],
        'expected': ["List of profiles displayed in chronological order.",
                     "Each entry shows name, date, and summary.",
                     "Clicking a profile shows full details including recommendations and costs."],
        'actual':   ["Saved Profiles page loaded with 3 existing profiles.",
                     "Profiles displayed in chronological order (newest first).",
                     "Clicked 'My Garden' profile.",
                     "Full details displayed: recommendations, design layout, cost, and schedule.",
                     "All data matched original input."],
        'status':   "Pass",
    })

    # TC 10
    h(doc, "10. Admin Login", 4)
    tc_table(doc, "4.10", {
        'id':       "T10",
        'name':     "Admin Login",
        'desc':     "Check if the predefined admin account can log in and access the admin dashboard.",
        'tester':   "Developer",
        'setup':    "Application running with predefined admin account (admin@lawndesigner.com).",
        'inst':     ["Launch application and navigate to /login.",
                     "Enter admin email and predefined password.",
                     "Click Login."],
        'expected': ["Admin logged in successfully.",
                     "System redirects to the admin dashboard.",
                     "Admin-only options visible."],
        'actual':   ["Entered admin credentials.",
                     "Admin dashboard loaded with full admin access.",
                     "User management, feedback review, and content tools all visible."],
        'status':   "Pass",
    })

    # TC 11
    h(doc, "11. Admin User Management", 4)
    tc_table(doc, "4.11", {
        'id':       "T11",
        'name':     "Admin User Management",
        'desc':     "Verify that admins can view, edit, and delete user accounts.",
        'tester':   "Admin",
        'setup':    "Admin is logged in and on the admin dashboard.",
        'inst':     ["Navigate to 'Manage Users'.",
                     "View the list of registered users.",
                     "Edit a user's email address.",
                     "Delete a test user account."],
        'expected': ["All registered users listed with ID, name, email, role, and date.",
                     "Edit saves successfully and updates the database.",
                     "Delete removes user and all associated data (cascade delete)."],
        'actual':   ["Admin users page loaded with all registered users.",
                     "Edited user ID 5's email – saved successfully.",
                     "Deleted test user – account removed.",
                     "Cascade delete confirmed: user's profiles, recommendations, and feedback removed.",
                     "All operations completed without errors."],
        'status':   "Pass",
    })


# ═════════════════════════════════════════════════════════════
#  CHAPTER 5 – CONCLUSIONS AND FUTURE ENHANCEMENTS
# ═════════════════════════════════════════════════════════════

def chapter5(doc):
    p(doc, before=120, after=10)
    p(doc, "CHAPTER NUMBER 5",              align='center', size=24, bold=True, color=DARK_BLUE)
    p(doc, "CONCLUSIONS AND FUTURE",        align='center', size=22, bold=True, color=DARK_BLUE)
    p(doc, "ENHANCEMENTS",                  align='center', size=22, bold=True, color=DARK_BLUE)
    doc.add_page_break()

    h(doc, "Introduction", 2)
    body(doc, ("This chapter describes the conclusions drawn from the development of the "
               "Lawn Designer Dashboard and outlines future enhancements that can extend "
               "the platform's capabilities."))

    h(doc, "Summary and Conclusions", 2)
    body(doc, ("The Lawn Designer Dashboard was developed to help users plan, design, and "
               "manage their lawns more effectively. The project successfully delivers a "
               "comprehensive web-based platform that addresses the core challenges of lawn "
               "management: the absence of an integrated tool for design, recommendation, "
               "cost estimation, and scheduling."))
    body(doc, ("The system allows users to create detailed lawn profiles, receive personalised "
               "plant and grass recommendations, generate interactive design layouts, estimate "
               "costs, and manage maintenance schedules — all within a single, easy-to-use "
               "interface. Role-based access control ensures that regular users and "
               "administrators have appropriate levels of access and functionality."))
    body(doc, ("All major features were implemented, tested, and verified against the stated "
               "requirements. All eleven test cases passed, demonstrating the reliability and "
               "correctness of the core system workflows. The project demonstrates that a "
               "well-designed, integrated lawn management tool can significantly reduce the "
               "effort, cost, and uncertainty involved in lawn planning."))

    h(doc, "Future Enhancements", 2)
    body(doc, "In the future, the application can be enhanced by:")
    for fe in [
        "Native iOS and Android mobile applications for on-the-go lawn management",
        "Augmented Reality (AR) lawn preview — visualise design layouts overlaid on real photos",
        "Real-time weather API integration to adjust maintenance schedules based on forecasts",
        "Smart irrigation system integration for automated watering control",
        "AI-powered chatbot using the latest Gemini or GPT models for interactive advice",
        "Social features allowing users to share lawn designs and progress photos",
        "Collaboration with nurseries and landscaping brands for in-app product purchasing",
        "Plant health monitoring via photo upload and AI-based disease detection",
        "Integration with e-commerce APIs for direct plant and equipment ordering",
        "Multi-language support to serve a wider user base",
    ]:
        blt(doc, fe)

    h(doc, "References", 2)
    refs = [
        ("1.", "IEEE SRS Template – https://dspmuranchi.ac.in/pdf/Blog/srs_template-ieee.pdf"),
        ("2.", "Python Flask Documentation – https://flask.palletsprojects.com/"),
        ("3.", "Google Gemini API Documentation – https://ai.google.dev/"),
        ("4.", "Bootstrap CSS Framework – https://getbootstrap.com/"),
        ("5.", "Chart.js Documentation – https://www.chartjs.org/"),
        ("6.", ("Sommerville, I. (2016). Software Engineering (10th ed.). "
                "Pearson Education.")),
        ("7.", ("Pressman, R. & Maxim, B. (2019). Software Engineering: A Practitioner's "
                "Approach (9th ed.). McGraw-Hill.")),
    ]
    for num, ref_text in refs:
        obj = doc.add_paragraph()
        obj.paragraph_format.left_indent  = Inches(0.3)
        obj.paragraph_format.space_before = Pt(0)
        obj.paragraph_format.space_after  = Pt(4)
        obj.paragraph_format.line_spacing = Pt(16)
        _run(obj, f"{num}  {ref_text}", size=12)


# ═════════════════════════════════════════════════════════════
#  DIAGRAMS GUIDE
# ═════════════════════════════════════════════════════════════

def diagrams_guide(doc):
    h(doc, "DIAGRAMS CREATION GUIDE", 1)
    body(doc, ("This guide lists every diagram required for the Lawn Designer Dashboard "
               "P-2 documentation and provides instructions on how to create each one."))
    p(doc, before=0, after=8)

    guide_items = [
        # (Figure ref, Title, Tool, Key elements to show)
        ("Figure 1.1", "Timeline Chart",
         "MS Project / Excel / ProjectLibre",
         "Table with columns: #, Name, Duration, Start, Finish, Resource"),
        ("Figure 1.2", "Gantt Chart",
         "MS Project / Excel / ProjectLibre",
         "Horizontal bar chart spanning Jun 2025 – Oct 2025"),
        ("Figure 2.1", "Use Case Diagram",
         "Draw.io / Lucidchart / MS Visio",
         ("Actors: User, Admin. Use Cases: Sign Up, Login, Create Lawn Profile, "
          "Get Plant Recommendations, Generate Design Layout, Calculate Cost Estimate, "
          "Schedule Maintenance, Provide Feedback, Admin Manage Users, View Analytics, Logout")),
        ("Figure 2.2–2.11", "System Sequence Diagrams (10 SSDs)",
         "Draw.io / Lucidchart",
         ("One SSD per use case. Each SSD: actor stick figure on left, :System box on right, "
          "message arrow → and return dashed arrow ←")),
        ("Figure 2.12", "Domain Model",
         "Draw.io / Lucidchart",
         ("Entities: User, LawnProfile, PlantDatabase, DesignLayout, CostEstimate, "
          "MaintenanceSchedule, Feedback, Session. Show multiplicity on associations.")),
        ("Figure 2.13", "Entity Relationship Diagram",
         "Draw.io / MySQL Workbench",
         ("Tables: users, lawn_profiles, plants, recommendations, designs, costs, "
          "maintenance_schedules, feedback. Show PK/FK and cardinality.")),
        ("Figure 3.1–3.10", "Sequence Diagrams (10 detailed)",
         "Draw.io / Lucidchart",
         ("Include :controller, domain objects (:LawnProfile, :PlantDB, etc.), and :Database "
          "lifelines. Show if/else alt frames for error paths.")),
        ("Figure 3.11", "Class Diagram",
         "Draw.io / Lucidchart",
         ("Classes: User, Admin, LawnProfile, PlantDatabase, DesignGenerator, "
          "CostCalculator, MaintenanceManager, FeedbackManager, ReportGenerator. "
          "Show attributes, methods, and relationships (association, aggregation, dependency).")),
        ("Figure 3.12", "Swimlane Diagram",
         "Draw.io / Lucidchart",
         ("Lanes: User | System | Database. "
          "Flow: Create Account → Validate → Store → Login → Build Profile → "
          "Get Recommendations → Design → Cost → Schedule → Feedback → Logout")),
        ("Figure 3.13–3.22", "Interface Designs (10 screens)",
         "Figma / Balsamiq / Hand-drawn",
         ("Login, Signup, Dashboard, Lawn Profile Form, Recommendations List, "
          "Design Grid, Cost Breakdown, Maintenance Calendar, Analytics Charts, Admin Panel")),
    ]

    for fig_ref, title, tool, elements in guide_items:
        obj = doc.add_paragraph()
        obj.paragraph_format.space_before = Pt(10)
        obj.paragraph_format.space_after  = Pt(3)
        obj.paragraph_format.line_spacing = Pt(18)
        _run(obj, f"{fig_ref}  –  {title}", size=12, bold=True, color=DARK_BLUE)

        for label, val in [("Tool:     ", tool), ("Contains: ", elements)]:
            obj2 = doc.add_paragraph()
            obj2.paragraph_format.left_indent  = Inches(0.25)
            obj2.paragraph_format.space_before = Pt(0)
            obj2.paragraph_format.space_after  = Pt(2)
            obj2.paragraph_format.line_spacing = Pt(16)
            _run(obj2, label, size=11, bold=True)
            _run(obj2, val,   size=11)

    doc.add_page_break()
    h(doc, "HOW TO INSERT DIAGRAMS INTO YOUR WORD DOCUMENT", 2)
    for step in [
        "Create each diagram using Draw.io (free: app.diagrams.net) or Lucidchart.",
        "Export the diagram as a PNG image (minimum 150 DPI for clear printing).",
        "In your Word document, place the cursor where the placeholder is.",
        "Go to Insert → Pictures → This Device and select the PNG file.",
        "Resize the image to fit the page width (typically 14–15 cm wide).",
        "Set Text Wrapping to 'Top and Bottom' and centre the image.",
        "Add or verify the figure caption below the image.",
    ]:
        blt(doc, step)


# ═════════════════════════════════════════════════════════════
#  DOCUMENT BUILDERS
# ═════════════════════════════════════════════════════════════

def build_chapter(ch_func, filename, title):
    """Build a single chapter document."""
    doc = new_doc()
    cover_page(doc)

    # mini page count note
    p(doc, f"[Document: {title}]",
      align='center', size=11, italic=True, color=DARK_GRAY, before=0, after=20)
    doc.add_page_break()

    ch_func(doc)
    path = os.path.join(OUT, filename)
    doc.save(path)
    print(f"  [OK]  Saved: {path}")


def build_combined():
    """Build the complete combined documentation."""
    doc = new_doc()
    cover_page(doc)
    add_acknowledgement(doc)
    add_abstract(doc)
    add_toc(doc)
    add_lof(doc)
    add_lot(doc)

    chapter1(doc)
    doc.add_page_break()
    chapter2(doc)
    doc.add_page_break()
    chapter3(doc)
    doc.add_page_break()
    chapter4(doc)
    doc.add_page_break()
    chapter5(doc)

    path = os.path.join(OUT, "LawnDesigner_Complete_Documentation.docx")
    doc.save(path)
    print(f"  [OK]  Saved: {path}")


def build_diagrams_guide():
    doc = new_doc()
    cover_page(doc)
    diagrams_guide(doc)
    path = os.path.join(OUT, "Diagrams_Guide.docx")
    doc.save(path)
    print(f"  [OK]  Saved: {path}")


# ═════════════════════════════════════════════════════════════
#  MAIN
# ═════════════════════════════════════════════════════════════

def main():
    print("\nLawn Designer Dashboard – Documentation Generator")
    print("=" * 52)
    print(f"Output directory: {os.path.abspath(OUT)}\n")

    print("Building individual chapters...")

    build_chapter(chapter1,
                  "Chapter1_SPMP.docx",
                  "Chapter 1 – Software Project Management Plan")

    build_chapter(chapter2,
                  "Chapter2_SRS.docx",
                  "Chapter 2 – Software Requirements Specifications")

    build_chapter(chapter3,
                  "Chapter3_SDD.docx",
                  "Chapter 3 – Software Design Description")

    build_chapter(chapter4,
                  "Chapter4_Implementation_Testing.docx",
                  "Chapter 4 – Software Implementation & Testing")

    build_chapter(chapter5,
                  "Chapter5_Conclusions.docx",
                  "Chapter 5 – Conclusions and Future Enhancements")

    print("\nBuilding Diagrams Guide...")
    build_diagrams_guide()

    print("\nBuilding complete combined documentation...")
    build_combined()

    print("\n" + "=" * 52)
    print("All documents generated successfully!")
    print(f"Open the Documentation/ folder to find your files.")
    print("=" * 52 + "\n")


if __name__ == "__main__":
    main()
