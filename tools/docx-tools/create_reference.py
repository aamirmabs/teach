#!/usr/bin/env python3
"""Create a reference DOCX template with monospace code styling for pandoc."""
from docx import Document
from docx.shared import Pt, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

doc = Document()

# Set default font for body text
style = doc.styles['Normal']
style.font.name = 'Calibri'
style.font.size = Pt(11)
style.element.rPr.rFonts.set(qn('w:eastAsia'), 'Calibri')

# Set heading styles
for i in range(1, 5):
    h_style = doc.styles[f'Heading {i}']
    h_style.font.name = 'Calibri'
    h_style.font.bold = True
    h_style.font.color.rgb = None  # default black

# Set 'Intense Quote' or 'Quote' style for code blocks
# Pandoc uses 'Source Code' style for code blocks
# Let's create it if it doesn't exist
try:
    code_style = doc.styles['Source Code']
except KeyError:
    code_style = doc.styles.add_style('Source Code', 1)  # 1 = paragraph style
    code_style.font.name = 'Consolas'
    code_style.font.size = Pt(9.5)
    code_style.font.color.rgb = None
    # Set shading
    rPr = code_style.element.get_or_add_rPr()
    rFonts = rPr.get_or_add_rFonts()
    rFonts.set(qn('w:ascii'), 'Consolas')
    rFonts.set(qn('w:hAnsi'), 'Consolas')
    rFonts.set(qn('w:cs'), 'Consolas')

# Also set 'Verbatim Char' for inline code
try:
    verbatim_style = doc.styles['Verbatim Char']
except KeyError:
    verbatim_style = doc.styles.add_style('Verbatim Char', 2)  # 2 = character style
    verbatim_style.font.name = 'Consolas'
    verbatim_style.font.size = Pt(9.5)

# Set table style
try:
    table_style = doc.styles['Table Grid']
except KeyError:
    pass  # pandoc will handle tables

# Set margins
for section in doc.sections:
    section.top_margin = Inches(1)
    section.bottom_margin = Inches(1)
    section.left_margin = Inches(1)
    section.right_margin = Inches(1)

doc.save('/home/asdf/.hermes/cache/scratch/reference.docx')
print("Reference template created")
