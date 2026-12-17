#!/usr/bin/env python3
"""Convert Markdown to DOCX with proper font styling for code.

Usage:
    python md_to_docx.py <input.md> <output.docx>

Features:
- Body text: Calibri 11pt
- Inline code: Consolas 9.5pt, dark red
- Code blocks (fenced and indented): Consolas 9.5pt, grey shading
- Headings: Calibri bold, dark blue
- Tables: header shading, proper alignment
- Lists, bold, horizontal rules supported
"""
import re
import sys
from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

BODY_FONT = "Calibri"
CODE_FONT = "Consolas"
BODY_SIZE = Pt(11)
CODE_SIZE = Pt(9.5)
HEADING_COLOR = RGBColor(0x1F, 0x37, 0x64)


def process_inline(paragraph, text):
    """Process inline formatting: bold, inline code."""
    segments = re.split(r"(\*\*[^*]+\*\*)", text)
    for seg in segments:
        if seg.startswith("**") and seg.endswith("**"):
            bold_text = seg[2:-2]
            code_parts = re.split(r"(`[^`]+`)", bold_text)
            for cp in code_parts:
                if cp.startswith("`") and cp.endswith("`"):
                    run = paragraph.add_run(cp[1:-1])
                    run.bold = True
                    run.font.name = CODE_FONT
                    run.font.size = CODE_SIZE
                    run.font.color.rgb = RGBColor(0x9C, 0x00, 0x06)
                else:
                    run = paragraph.add_run(cp)
                    run.bold = True
                    run.font.name = BODY_FONT
                    run.font.size = BODY_SIZE
        else:
            code_parts = re.split(r"(`[^`]+`)", seg)
            for cp in code_parts:
                if cp.startswith("`") and cp.endswith("`"):
                    run = paragraph.add_run(cp[1:-1])
                    run.font.name = CODE_FONT
                    run.font.size = CODE_SIZE
                    run.font.color.rgb = RGBColor(0x9C, 0x00, 0x06)
                    rPr = run._element.get_or_add_rPr()
                    rFonts = rPr.get_or_add_rFonts()
                    rFonts.set(qn("w:ascii"), CODE_FONT)
                    rFonts.set(qn("w:hAnsi"), CODE_FONT)
                    rFonts.set(qn("w:cs"), CODE_FONT)
                else:
                    run = paragraph.add_run(cp)
                    run.font.name = BODY_FONT
                    run.font.size = BODY_SIZE


def add_code_block(doc, code_text):
    """Add a code block with monospace font and grey shading."""
    for line in code_text.split("\n"):
        p = doc.add_paragraph()
        p.paragraph_format.space_after = Pt(0)
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.line_spacing = 1.0
        run = p.add_run(line if line else " ")
        run.font.name = CODE_FONT
        run.font.size = CODE_SIZE
        run.font.color.rgb = RGBColor(0x1E, 0x1E, 0x1E)
        rPr = run._element.get_or_add_rPr()
        rFonts = rPr.get_or_add_rFonts()
        rFonts.set(qn("w:ascii"), CODE_FONT)
        rFonts.set(qn("w:hAnsi"), CODE_FONT)
        rFonts.set(qn("w:cs"), CODE_FONT)
        pPr = p._p.get_or_add_pPr()
        shd = OxmlElement("w:shd")
        shd.set(qn("w:val"), "clear")
        shd.set(qn("w:color"), "auto")
        shd.set(qn("w:fill"), "F2F2F2")
        pPr.append(shd)


def add_table(doc, headers, rows):
    """Add a formatted table."""
    table = doc.add_table(rows=1, cols=len(headers))
    table.style = "Table Grid"
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    hdr = table.rows[0].cells
    for i, h in enumerate(headers):
        hdr[i].text = ""
        p = hdr[i].paragraphs[0]
        run = p.add_run(h.strip())
        run.bold = True
        run.font.name = BODY_FONT
        run.font.size = Pt(10)
        tcPr = hdr[i]._tc.get_or_add_tcPr()
        shd = OxmlElement("w:shd")
        shd.set(qn("w:val"), "clear")
        shd.set(qn("w:color"), "auto")
        shd.set(qn("w:fill"), "D9E2F3")
        tcPr.append(shd)
    for row in rows:
        cells = table.add_row().cells
        for i, cell_text in enumerate(row):
            cells[i].text = ""
            p = cells[i].paragraphs[0]
            process_inline(p, cell_text.strip())
            for r in p.runs:
                r.font.size = Pt(10)
    doc.add_paragraph()


def convert(md_path, out_path):
    """Convert a Markdown file to DOCX."""
    with open(md_path, "r", encoding="utf-8") as f:
        content = f.read()

    doc = Document()
    normal = doc.styles["Normal"]
    normal.font.name = BODY_FONT
    normal.font.size = BODY_SIZE
    for i in range(1, 5):
        h = doc.styles[f"Heading {i}"]
        h.font.name = BODY_FONT
        h.font.bold = True
        h.font.color.rgb = HEADING_COLOR
    for section in doc.sections:
        section.top_margin = Inches(0.8)
        section.bottom_margin = Inches(0.8)
        section.left_margin = Inches(1)
        section.right_margin = Inches(1)

    lines = content.split("\n")
    i = 0
    while i < len(lines):
        line = lines[i]

        # Fenced code block
        if line.strip().startswith("```"):
            code_lines = []
            i += 1
            while i < len(lines) and not lines[i].strip().startswith("```"):
                code_lines.append(lines[i])
                i += 1
            i += 1
            add_code_block(doc, "\n".join(code_lines))
            continue

        # Indented code block (4+ spaces)
        if line.startswith("    ") and not line.strip().startswith(("-", "*")):
            code_lines = []
            while i < len(lines) and (
                lines[i].startswith("    ") or lines[i].strip() == ""
            ):
                if lines[i].strip() == "":
                    if code_lines and i + 1 < len(lines) and lines[i + 1].startswith("    "):
                        code_lines.append("")
                        i += 1
                        continue
                    break
                code_lines.append(lines[i][4:] if lines[i].startswith("    ") else lines[i])
                i += 1
            if code_lines:
                add_code_block(doc, "\n".join(code_lines))
            continue

        # Heading
        if line.startswith("#"):
            level = 0
            while level < len(line) and line[level] == "#":
                level += 1
            text = line[level:].strip()
            if level <= 4:
                doc.add_heading(text, level=level)
            else:
                p = doc.add_paragraph()
                run = p.add_run(text)
                run.bold = True
            i += 1
            continue

        # Table
        if "|" in line and i + 1 < len(lines) and "---" in lines[i + 1]:
            headers = [h.strip() for h in line.split("|") if h.strip()]
            i += 2
            rows = []
            while i < len(lines) and "|" in lines[i] and lines[i].strip():
                raw_cells = lines[i].split("|")
                if raw_cells and raw_cells[0].strip() == "":
                    raw_cells = raw_cells[1:]
                if raw_cells and raw_cells[-1].strip() == "":
                    raw_cells = raw_cells[:-1]
                row = [c.strip() for c in raw_cells]
                if len(row) == len(headers):
                    rows.append(row)
                i += 1
            add_table(doc, headers, rows)
            continue

        # Horizontal rule
        if line.strip() == "---":
            p = doc.add_paragraph()
            pPr = p._p.get_or_add_pPr()
            pbdr = OxmlElement("w:pBdr")
            bottom = OxmlElement("w:bottom")
            bottom.set(qn("w:val"), "single")
            bottom.set(qn("w:sz"), "6")
            bottom.set(qn("w:space"), "1")
            bottom.set(qn("w:color"), "BFBFBF")
            pbdr.append(bottom)
            pPr.append(pbdr)
            i += 1
            continue

        # Bullet list
        if line.strip().startswith("- ") or line.strip().startswith("* "):
            text = line.strip()[2:]
            p = doc.add_paragraph(style="List Bullet")
            process_inline(p, text)
            for r in p.runs:
                r.font.size = BODY_SIZE
            i += 1
            continue

        # Numbered list
        if re.match(r"^\d+\.\s", line.strip()):
            text = re.sub(r"^\d+\.\s", "", line.strip())
            p = doc.add_paragraph(style="List Number")
            process_inline(p, text)
            for r in p.runs:
                r.font.size = BODY_SIZE
            i += 1
            continue

        # Empty line
        if line.strip() == "":
            i += 1
            continue

        # Regular paragraph
        p = doc.add_paragraph()
        process_inline(p, line.strip())
        for r in p.runs:
            r.font.size = BODY_SIZE
        i += 1

    doc.save(out_path)
    print(f"Saved to {out_path}")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: python md_to_docx.py <input.md> <output.docx>")
        sys.exit(1)
    convert(sys.argv[1], sys.argv[2])
