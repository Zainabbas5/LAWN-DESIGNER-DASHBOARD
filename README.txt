=========================================================
  LAWN DESIGNER DASHBOARD  –  P-2 Documentation
  Student  : Zain Abbas
  Supervisor: Dr. Umer Rashid
  Project   : Quaid-i-Azam University, Dept. of CS
=========================================================

STEP 1 – INSTALL PYTHON
─────────────────────────
If Python is not installed:
  Download from: https://www.python.org/downloads/
  During install, check ☑ "Add Python to PATH"

STEP 2 – INSTALL DEPENDENCY
─────────────────────────────
Open Command Prompt in this folder and run:

    pip install python-docx

  OR use the requirements file:

    pip install -r requirements.txt

STEP 3 – GENERATE DOCUMENTS
─────────────────────────────
In the same Command Prompt, run:

    python generate_documentation.py

STEP 4 – OPEN YOUR DOCUMENTS
──────────────────────────────
A folder called  Documentation/  will be created.
It contains 7 Word (.docx) files:

    Chapter1_SPMP.docx
        Chapter 1 – Software Project Management Plan

    Chapter2_SRS.docx
        Chapter 2 – Software Requirements Specifications

    Chapter3_SDD.docx
        Chapter 3 – Software Design Description

    Chapter4_Implementation_Testing.docx
        Chapter 4 – Software Implementation & Testing

    Chapter5_Conclusions.docx
        Chapter 5 – Conclusions and Future Enhancements

    Diagrams_Guide.docx
        List of all diagrams + how to create & insert them

    LawnDesigner_Complete_Documentation.docx
        ALL chapters combined in one professional document

=========================================================
ADDING YOUR DIAGRAMS
=========================================================
Each chapter has blue placeholder boxes like:

    [ Use Case Diagram ]
    (Create using Draw.io / Lucidchart / MS Visio)

Steps to replace a placeholder with a real diagram:
  1. Create the diagram in Draw.io (free: app.diagrams.net)
  2. Export as PNG (150 DPI or higher)
  3. Open the .docx in MS Word
  4. Select the placeholder box and delete it
  5. Go to Insert → Pictures → insert your PNG
  6. Centre the image, set width to ~14 cm
  7. The italic caption below each box is already written

See  Diagrams_Guide.docx  for detailed instructions on
what each diagram should contain.

=========================================================
DOCUMENTS STRUCTURE OVERVIEW
=========================================================

  Cover Page
  ├── University: Quaid-i-Azam University Islamabad
  ├── Dept:       Department of Computer Science
  ├── Project:    Lawn Designer Dashboard
  ├── Student:    Zain Abbas
  └── Supervisor: Dr. Umer Rashid

  Front Matter (in Combined document)
  ├── Acknowledgement
  ├── Abstract
  ├── Table of Contents
  ├── List of Figures  (37 figures listed)
  └── List of Tables   (35 tables listed)

  Chapter 1 – SPMP
  ├── Problem Statement
  ├── Project Description
  ├── Tools & Technologies
  ├── 12 Task Tables (1.1–1.12)
  ├── Assignments Table (1.13)
  └── Timeline Table + Gantt (1.14)

  Chapter 2 – SRS
  ├── 8 Existing Technologies reviewed
  ├── 10 Functional Requirements
  ├── 6 Non-Functional Requirements
  ├── Use Case Diagram placeholder
  ├── 10 Use Case Tables (2.1–2.10)
  ├── 10 SSD placeholders (2.2–2.11)
  ├── Domain Model placeholder
  └── ERD placeholder

  Chapter 3 – SDD
  ├── 10 Sequence Diagram placeholders (3.1–3.10)
  ├── Class Diagram placeholder (3.11)
  ├── Swimlane Diagram placeholder (3.12)
  └── 10 Interface Design placeholders (3.13–3.22)

  Chapter 4 – Implementation & Testing
  ├── Implementation approach
  ├── Front-End design description
  ├── APIs & Libraries
  ├── Database structure
  └── 11 Test Case Tables (4.1–4.11)

  Chapter 5 – Conclusions
  ├── Summary and Conclusions
  ├── 10 Future Enhancements
  └── 7 References

=========================================================
SUPPORT
=========================================================
If you see an error like "ModuleNotFoundError: docx"
run:  pip install python-docx

If you see "pip is not recognised"
run:  python -m pip install python-docx
=========================================================
