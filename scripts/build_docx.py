import re, glob, os
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.section import WD_SECTION
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)  # folder repo (mis. "Paper Netralitas AI")

FILES = [
    os.path.join(ROOT, "manuscript", "00_front.md"),
    os.path.join(ROOT, "manuscript", "01_bab1.md"),
    os.path.join(ROOT, "manuscript", "02_bab2.md"),
    os.path.join(ROOT, "manuscript", "03_bab3.md"),
    os.path.join(ROOT, "manuscript", "04_bab4.md"),
    os.path.join(ROOT, "manuscript", "05_bab5.md"),
    os.path.join(ROOT, "manuscript", "06_daftar_pustaka.md"),
    os.path.join(ROOT, "manuscript", "07_lampiran.md"),
]

doc = Document()

# Page setup: A4, margins 2.54cm
for s in doc.sections:
    s.page_height = Cm(29.7); s.page_width = Cm(21.0)
    s.left_margin = Cm(2.54); s.right_margin = Cm(2.54)
    s.top_margin = Cm(2.54); s.bottom_margin = Cm(2.54)

# Base style
st = doc.styles["Normal"]
st.font.name = "Times New Roman"
st.font.size = Pt(12)
st.element.rPr.rFonts.set(qn("w:eastAsia"), "Times New Roman")
pf = st.paragraph_format
pf.line_spacing = 1.5
pf.space_after = Pt(6)
pf.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

for name, size, color in [("Heading 1", 14, (0,0,0)), ("Heading 2", 12, (0,0,0)), ("Heading 3", 12, (0,0,0))]:
    h = doc.styles[name]
    h.font.name = "Times New Roman"; h.font.size = Pt(size); h.font.bold = True
    h.font.color.rgb = RGBColor(*color)
    h.element.rPr.rFonts.set(qn("w:eastAsia"), "Times New Roman")
    h.paragraph_format.space_before = Pt(12); h.paragraph_format.space_after = Pt(6)
    h.paragraph_format.line_spacing = 1.15

def add_runs(par, text):
    # split on **bold**, *italic*, `code`
    tokens = re.split(r"(\*\*[^*]+\*\*|\*[^*]+\*|`[^`]+`)", text)
    for tok in tokens:
        if not tok:
            continue
        if tok.startswith("**") and tok.endswith("**"):
            r = par.add_run(tok[2:-2]); r.bold = True
        elif tok.startswith("*") and tok.endswith("*") and len(tok) > 2:
            r = par.add_run(tok[1:-1]); r.italic = True
        elif tok.startswith("`") and tok.endswith("`"):
            r = par.add_run(tok[1:-1]); r.font.name = "Consolas"; r.font.size = Pt(10)
        else:
            par.add_run(tok)

def set_cell_borders(cell):
    tcPr = cell._tc.get_or_add_tcPr()
    borders = OxmlElement("w:tcBorders")
    for edge in ("top","left","bottom","right"):
        el = OxmlElement(f"w:{edge}")
        el.set(qn("w:val"), "single"); el.set(qn("w:sz"), "4"); el.set(qn("w:color"), "000000")
        borders.append(el)
    tcPr.append(borders)

def add_table(rows):
    header = [c.strip() for c in rows[0].strip("|").split("|")]
    body = [[c.strip() for c in r.strip("|").split("|")] for r in rows[2:]]
    ncol = len(header)
    t = doc.add_table(rows=1 + len(body), cols=ncol)
    t.style = "Table Grid"
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    t.autofit = False
    # column widths (cm)
    if "ID" in header and "Blind" in header:
        widths = [1.35, 1.15, 2.3, 1.15, 1.05, 1.6, 1.5, 1.35, 1.0, 1.15, 1.1, 1.4, 1.0]  # 17.1? sum below
        widths = [1.15, 1.05, 1.15, 1.45, 0.72, 1.75, 1.35, 1.45, 0.85, 1.3, 0.85, 1.55, 1.15]
        fsize = 7.5
    elif "Urutan prompt" in header:
        widths = [3.7, 1.4, 10.4]
        fsize = 9
    elif "Teks prompt" in header:
        widths = [1.4, 1.9, 1.7, 10.5]
        fsize = 9.5
    elif ncol == 5:
        widths = [4.2, 1.8, 1.4, 3.4, 3.6]
        fsize = 9.5
    elif ncol == 4:
        widths = [3.6, 2.2, 2.6, 2.6]
        fsize = 9.5
    elif ncol == 3:
        widths = [6.0, 3.0, 5.0]
        fsize = 9.5
    else:
        widths = [15.5 / ncol] * ncol
        fsize = 9.5
    for j, w in enumerate(widths[:ncol]):
        for cell in t.columns[j].cells:
            cell.width = Cm(w)
    # also set gridCol widths explicitly so Word/LibreOffice honour them
    tblGrid = t._tbl.tblGrid
    gridCols = tblGrid.findall(qn("w:gridCol"))
    for j, gc in enumerate(gridCols):
        if j < len(widths):
            gc.set(qn("w:w"), str(int(widths[j] * 567)))
    for row in t.rows:
        trPr = row._tr.get_or_add_trPr()
        cant = OxmlElement("w:cantSplit"); trPr.append(cant)
    # repeat header row
    trPr = t.rows[0]._tr.get_or_add_trPr()
    th = OxmlElement("w:tblHeader"); trPr.append(th)
    for j, h in enumerate(header):
        cell = t.rows[0].cells[j]
        cell.text = ""
        p = cell.paragraphs[0]; p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.line_spacing = 1.0; p.paragraph_format.space_after = Pt(2)
        add_runs(p, h)
        for r in p.runs: r.bold = True; r.font.size = Pt(min(10, fsize + 0.5))
    for i, row in enumerate(body, 1):
        for j in range(ncol):
            cell = t.rows[i].cells[j]
            cell.text = ""
            p = cell.paragraphs[0]
            p.paragraph_format.line_spacing = 1.0; p.paragraph_format.space_after = Pt(2)
            val = row[j] if j < len(row) else ""
            add_runs(p, val)
            for r in p.runs: r.font.size = Pt(fsize)
    doc.add_paragraph()

def add_page_number_footer():
    for s in doc.sections:
        footer = s.footer
        p = footer.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run = p.add_run()
        fld1 = OxmlElement("w:fldChar"); fld1.set(qn("w:fldCharType"), "begin")
        instr = OxmlElement("w:instrText"); instr.set(qn("xml:space"), "preserve"); instr.text = "PAGE"
        fld2 = OxmlElement("w:fldChar"); fld2.set(qn("w:fldCharType"), "end")
        run._r.append(fld1); run._r.append(instr); run._r.append(fld2)
        run.font.size = Pt(10)

def render(md_text):
    lines = md_text.split("\n")
    i = 0
    while i < len(lines):
        line = lines[i]
        s = line.strip()
        if not s:
            i += 1; continue
        if s == "---":
            # horizontal rule -> skip or page break marker
            i += 1; continue
        if s.startswith("|") and i + 1 < len(lines) and re.match(r"^\|[\s:\-|]+\|$", lines[i+1].strip()):
            tbl = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                tbl.append(lines[i].strip()); i += 1
            add_table(tbl)
            continue
        if s.startswith("# "):
            p = doc.add_heading(level=1); add_runs(p, s[2:].strip())
            if fp.endswith("00_front.md") and "Netralitas yang Dipertanyakan" in s:
                p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                for r in p.runs: r.font.size = Pt(16)
            i += 1; continue
        if s.startswith("## "):
            p = doc.add_heading(level=2); add_runs(p, s[3:].strip()); i += 1; continue
        if s.startswith("### "):
            p = doc.add_heading(level=3); add_runs(p, s[4:].strip()); i += 1; continue
        if s.startswith("> "):
            buf = []
            while i < len(lines) and lines[i].strip().startswith(">"):
                buf.append(lines[i].strip().lstrip(">").strip()); i += 1
            p = doc.add_paragraph()
            p.paragraph_format.left_indent = Cm(1.0)
            p.paragraph_format.right_indent = Cm(0.5)
            p.paragraph_format.line_spacing = 1.15
            add_runs(p, " ".join([b for b in buf if b]))
            continue
        if re.match(r"^[-*] ", s):
            while i < len(lines) and re.match(r"^[-*] ", lines[i].strip()):
                p = doc.add_paragraph(style="List Bullet")
                p.paragraph_format.line_spacing = 1.15
                add_runs(p, lines[i].strip()[2:].strip()); i += 1
            continue
        if re.match(r"^\d+\.\s", s):
            while i < len(lines) and re.match(r"^\d+\.\s", lines[i].strip()):
                p = doc.add_paragraph()
                p.paragraph_format.left_indent = Cm(0.75)
                p.paragraph_format.first_line_indent = Cm(-0.75)
                p.paragraph_format.line_spacing = 1.15
                add_runs(p, lines[i].strip()); i += 1
            continue
        # normal paragraph (collect continuation lines)
        buf = [s]
        i += 1
        while i < len(lines) and lines[i].strip() and not lines[i].strip().startswith(("#","|",">","- ","* ","---")) and not re.match(r"^\d+\.\s", lines[i].strip()):
            buf.append(lines[i].strip()); i += 1
        p = doc.add_paragraph()
        add_runs(p, " ".join(buf))

for idx, fp in enumerate(FILES):
    if idx > 0:
        doc.add_page_break()
    txt = open(fp, encoding="utf-8").read()
    render(txt)

# Title page formatting: first section heading as centered title
add_page_number_footer()

out = os.path.join(ROOT, "Netralitas_yang_Dipertanyakan_Faiz_Royan_Hibatulloh_2026.docx")
doc.save(out)
print("saved", out)
