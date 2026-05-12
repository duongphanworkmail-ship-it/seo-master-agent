"""Convert markdown articles → Word .docx với định dạng chuyên nghiệp."""
import re
import sys
from pathlib import Path
from docx import Document
from docx.shared import Pt, Cm, RGBColor, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.style import WD_STYLE_TYPE
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

BASE_DIR  = Path(__file__).parent.parent
ARTICLES  = BASE_DIR / "output" / "articles"
DOCS_DIR  = BASE_DIR / "output" / "docs"
DOCS_DIR.mkdir(exist_ok=True)

# ── Colors ────────────────────────────────────────────────────────────────────
NAVY   = RGBColor(0x1F, 0x38, 0x64)
BLUE   = RGBColor(0x2E, 0x75, 0xB6)
GRAY   = RGBColor(0x59, 0x59, 0x59)
BLACK  = RGBColor(0x00, 0x00, 0x00)
LINK_C = RGBColor(0x05, 0x63, 0xC1)
GREEN  = RGBColor(0x37, 0x56, 0x23)

# ── Doc setup ─────────────────────────────────────────────────────────────────

def setup_document() -> Document:
    doc = Document()

    # Page margins: 2cm all sides
    for section in doc.sections:
        section.top_margin    = Cm(2)
        section.bottom_margin = Cm(2)
        section.left_margin   = Cm(2.5)
        section.right_margin  = Cm(2.5)

    styles = doc.styles

    # Normal
    n = styles["Normal"]
    n.font.name = "Calibri"
    n.font.size = Pt(11)
    n.font.color.rgb = GRAY
    n.paragraph_format.space_after = Pt(6)
    n.paragraph_format.line_spacing = Pt(16)

    # Heading 1
    h1 = styles["Heading 1"]
    h1.font.name = "Calibri"
    h1.font.size = Pt(20)
    h1.font.bold = True
    h1.font.color.rgb = NAVY
    h1.paragraph_format.space_before = Pt(0)
    h1.paragraph_format.space_after  = Pt(10)

    # Heading 2
    h2 = styles["Heading 2"]
    h2.font.name = "Calibri"
    h2.font.size = Pt(14)
    h2.font.bold = True
    h2.font.color.rgb = BLUE
    h2.paragraph_format.space_before = Pt(14)
    h2.paragraph_format.space_after  = Pt(4)

    # Heading 3
    h3 = styles["Heading 3"]
    h3.font.name = "Calibri"
    h3.font.size = Pt(11)
    h3.font.bold = True
    h3.font.color.rgb = NAVY
    h3.paragraph_format.space_before = Pt(10)
    h3.paragraph_format.space_after  = Pt(2)

    # Quote style for frontmatter
    if "Intense Quote" in styles:
        q = styles["Intense Quote"]
        q.font.name = "Calibri"
        q.font.size = Pt(9)
        q.font.italic = True
        q.font.color.rgb = GRAY

    return doc


def set_run_font(run, name="Calibri"):
    run.font.name = name
    r = run._r
    rPr = r.get_or_add_rPr()
    rFonts = OxmlElement("w:rFonts")
    rFonts.set(qn("w:ascii"), name)
    rFonts.set(qn("w:hAnsi"), name)
    rPr.insert(0, rFonts)


def add_horizontal_rule(doc):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(4)
    p.paragraph_format.space_after  = Pt(4)
    pPr = p._p.get_or_add_pPr()
    pBdr = OxmlElement("w:pBdr")
    bottom = OxmlElement("w:bottom")
    bottom.set(qn("w:val"), "single")
    bottom.set(qn("w:sz"), "6")
    bottom.set(qn("w:space"), "1")
    bottom.set(qn("w:color"), "2E75B6")
    pBdr.append(bottom)
    pPr.append(pBdr)


def add_frontmatter_box(doc, meta: dict):
    """Render YAML frontmatter as a shaded info box."""
    table = doc.add_table(rows=1, cols=1)
    table.style = "Table Grid"
    cell = table.cell(0, 0)

    # Shade background
    tc = cell._tc
    tcPr = tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), "D6E4F0")
    tcPr.append(shd)

    for key, val in meta.items():
        if key in ("title", "description", "url", "target_keyword",
                   "word_count_estimate", "seo_score"):
            p = cell.add_paragraph()
            p.paragraph_format.space_after  = Pt(2)
            p.paragraph_format.space_before = Pt(2)
            run_k = p.add_run(f"{key}: ")
            run_k.bold = True
            run_k.font.size = Pt(9)
            run_k.font.color.rgb = NAVY
            set_run_font(run_k)
            run_v = p.add_run(str(val))
            run_v.font.size = Pt(9)
            run_v.font.color.rgb = GRAY
            set_run_font(run_v)

    doc.add_paragraph()  # spacing after table


def inline_format(para, text: str):
    """Parse inline **bold**, *italic*, `code`, [text](url) and plain text."""
    # Combined pattern
    pattern = re.compile(
        r"\*\*(.+?)\*\*"      # bold
        r"|\*(.+?)\*"          # italic
        r"|`(.+?)`"            # code
        r"|\[(.+?)\]\((.+?)\)" # link [text](url)
    )
    pos = 0
    for m in pattern.finditer(text):
        # Plain text before match
        if m.start() > pos:
            run = para.add_run(text[pos:m.start()])
            run.font.size = Pt(11)
            set_run_font(run)

        if m.group(1):   # bold
            run = para.add_run(m.group(1))
            run.bold = True
            run.font.size = Pt(11)
            set_run_font(run)
        elif m.group(2): # italic
            run = para.add_run(m.group(2))
            run.italic = True
            run.font.size = Pt(11)
            set_run_font(run)
        elif m.group(3): # code
            run = para.add_run(m.group(3))
            run.font.name = "Courier New"
            run.font.size = Pt(9.5)
            run.font.color.rgb = RGBColor(0xC7, 0x25, 0x4E)
        elif m.group(4): # link
            run = para.add_run(m.group(4))
            run.font.color.rgb = LINK_C
            run.underline = True
            run.font.size = Pt(11)
            set_run_font(run)

        pos = m.end()

    # Remaining plain text
    if pos < len(text):
        run = para.add_run(text[pos:])
        run.font.size = Pt(11)
        set_run_font(run)


def parse_frontmatter(lines):
    """Extract YAML frontmatter between --- markers. Returns (meta_dict, remaining_lines)."""
    meta = {}
    if not lines or lines[0].strip() != "---":
        return meta, lines
    end = None
    for i, line in enumerate(lines[1:], 1):
        if line.strip() == "---":
            end = i
            break
    if end is None:
        return meta, lines
    for line in lines[1:end]:
        if ":" in line:
            k, _, v = line.partition(":")
            meta[k.strip()] = v.strip().strip('"')
    return meta, lines[end+1:]


def convert_md_to_docx(md_path: Path) -> Path:
    text  = md_path.read_text(encoding="utf-8")
    lines = text.splitlines()

    doc  = setup_document()
    meta, lines = parse_frontmatter(lines)

    if meta:
        add_frontmatter_box(doc, meta)

    # ── SEO Score badge ──
    if "seo_score" in meta:
        p = doc.add_paragraph()
        run = p.add_run(f"  SEO Score: {meta['seo_score']}  ")
        run.bold = True
        run.font.size = Pt(10)
        run.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
        rPr = run._r.get_or_add_rPr()
        shd = OxmlElement("w:shd")
        shd.set(qn("w:val"), "clear")
        shd.set(qn("w:color"), "auto")
        shd.set(qn("w:fill"), "375623")
        rPr.append(shd)
        set_run_font(run)
        p.paragraph_format.space_after = Pt(10)

    in_table      = False
    table_rows    = []
    in_code_block = False
    code_lines    = []
    i = 0

    def flush_table():
        nonlocal in_table, table_rows
        if not table_rows:
            return
        # First row = header (skip separator row)
        data_rows = [r for r in table_rows if not re.match(r"^\|[-| :]+\|$", r.strip())]
        if not data_rows:
            in_table = False; table_rows = []; return

        cols = [c.strip() for c in data_rows[0].strip("|").split("|")]
        ncols = len(cols)
        t = doc.add_table(rows=len(data_rows), cols=ncols)
        t.style = "Table Grid"

        for ri, row_line in enumerate(data_rows):
            cells = [c.strip() for c in row_line.strip("|").split("|")]
            for ci in range(ncols):
                val = cells[ci] if ci < len(cells) else ""
                cell = t.cell(ri, ci)
                p = cell.paragraphs[0]
                p.paragraph_format.space_after  = Pt(2)
                p.paragraph_format.space_before = Pt(2)

                # Shade header row
                if ri == 0:
                    tc = cell._tc
                    tcPr = tc.get_or_add_tcPr()
                    shd = OxmlElement("w:shd")
                    shd.set(qn("w:val"), "clear")
                    shd.set(qn("w:color"), "auto")
                    shd.set(qn("w:fill"), "2E75B6")
                    tcPr.append(shd)
                    run = p.add_run(val)
                    run.bold = True
                    run.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
                    run.font.size = Pt(9)
                    set_run_font(run)
                else:
                    p.paragraph_format.space_after = Pt(1)
                    inline_format(p, val)
                    for run in p.runs:
                        run.font.size = Pt(9.5)

        doc.add_paragraph()
        in_table = False; table_rows = []

    def flush_code(lines_buf):
        if not lines_buf:
            return
        p = doc.add_paragraph()
        p.paragraph_format.left_indent  = Cm(0.8)
        p.paragraph_format.space_before = Pt(4)
        p.paragraph_format.space_after  = Pt(4)
        pPr = p._p.get_or_add_pPr()
        shd = OxmlElement("w:shd")
        shd.set(qn("w:val"), "clear")
        shd.set(qn("w:color"), "auto")
        shd.set(qn("w:fill"), "F2F2F2")
        pPr.append(shd)
        run = p.add_run("\n".join(lines_buf))
        run.font.name = "Courier New"
        run.font.size = Pt(9)
        run.font.color.rgb = RGBColor(0x19, 0x19, 0x19)

    while i < len(lines):
        line = lines[i]
        stripped = line.strip()

        # ── Code block ──────────────────────────────────────────
        if stripped.startswith("```"):
            if not in_code_block:
                in_code_block = True
                code_lines = []
            else:
                flush_code(code_lines)
                in_code_block = False
                code_lines = []
            i += 1; continue

        if in_code_block:
            code_lines.append(line)
            i += 1; continue

        # ── Table ───────────────────────────────────────────────
        if stripped.startswith("|"):
            in_table = True
            table_rows.append(stripped)
            i += 1; continue
        elif in_table:
            flush_table()

        # ── Horizontal rule ────────────────────────────────────
        if stripped in ("---", "***", "___"):
            add_horizontal_rule(doc)
            i += 1; continue

        # ── Headings ────────────────────────────────────────────
        if stripped.startswith("#### "):
            p = doc.add_paragraph(stripped[5:], style="Heading 3")
            p.runs[0].font.size = Pt(10)
            i += 1; continue
        if stripped.startswith("### "):
            doc.add_paragraph(stripped[4:], style="Heading 3")
            i += 1; continue
        if stripped.startswith("## "):
            doc.add_paragraph(stripped[3:], style="Heading 2")
            i += 1; continue
        if stripped.startswith("# "):
            doc.add_paragraph(stripped[2:], style="Heading 1")
            i += 1; continue

        # ── Bullet list ─────────────────────────────────────────
        if stripped.startswith("- ") or stripped.startswith("* "):
            p = doc.add_paragraph(style="List Bullet")
            p.paragraph_format.left_indent  = Cm(0.5)
            p.paragraph_format.space_after  = Pt(3)
            inline_format(p, stripped[2:])
            i += 1; continue

        # ── Numbered list ───────────────────────────────────────
        m = re.match(r"^(\d+)\.\s+(.*)", stripped)
        if m:
            p = doc.add_paragraph(style="List Number")
            p.paragraph_format.left_indent = Cm(0.5)
            p.paragraph_format.space_after = Pt(3)
            inline_format(p, m.group(2))
            i += 1; continue

        # ── Italic metadata footer (lines starting with *) ──────
        if stripped.startswith("*") and stripped.endswith("*") and not stripped.startswith("**"):
            p = doc.add_paragraph()
            run = p.add_run(stripped.strip("*"))
            run.italic = True
            run.font.size = Pt(8.5)
            run.font.color.rgb = RGBColor(0x88, 0x88, 0x88)
            set_run_font(run)
            i += 1; continue

        # ── Empty line ──────────────────────────────────────────
        if not stripped:
            i += 1; continue

        # ── Normal paragraph ────────────────────────────────────
        p = doc.add_paragraph()
        p.paragraph_format.space_after = Pt(6)
        inline_format(p, stripped)
        i += 1

    if in_table:
        flush_table()
    if in_code_block:
        flush_code(code_lines)

    # ── Footer ──────────────────────────────────────────────────────────────
    section = doc.sections[0]
    footer  = section.footer
    fp = footer.paragraphs[0]
    fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = fp.add_run(f"dsg-tech.com  |  {md_path.stem}  |  SEO Content")
    run.font.size = Pt(8)
    run.font.color.rgb = RGBColor(0xAA, 0xAA, 0xAA)
    run.font.name = "Calibri"

    out_path = DOCS_DIR / (md_path.stem + ".docx")
    doc.save(str(out_path))
    return out_path


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    md_files = list(ARTICLES.glob("*.md"))
    if not md_files:
        print("Không tìm thấy file .md trong output/articles/")
        return

    print(f"Tìm thấy {len(md_files)} bài viết, đang convert...\n")
    for md in md_files:
        out = convert_md_to_docx(md)
        print(f"  ✅ {md.name}  →  {out.name}")

    print(f"\nTất cả file docs được lưu tại:\n  {DOCS_DIR}")


if __name__ == "__main__":
    main()
