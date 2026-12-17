# DOCX Tools

Scripts for converting Markdown to Word documents and manipulating DOCX files.
Built for DAT7417 (Programming for Data Analytics) assessment materials.

## Scripts

### md_to_docx.py
Converts a Markdown file to a DOCX with proper font styling:
- Body text: Calibri 11pt
- Inline code: Consolas 9.5pt, dark red
- Code blocks: Consolas 9.5pt, grey background shading
- Headings: Calibri bold, dark blue
- Tables: header shading, proper alignment

Usage:
```
python md_to_docx.py <input.md> <output.docx>
```

### create_reference.py
Creates a reference DOCX template with monospace code styling for use with pandoc.

Usage:
```
python create_reference.py
# Creates reference.docx in the same directory
```

### deepen.py
Adds syllabus-grounded depth tasks to an assessment brief DOCX.
Inserts new paragraphs at specific anchor points.

### fix_docx.py
Removes and adds paragraphs in a DOCX file.
Used for restructuring assessment briefs.

## Dependencies
- python-docx (pip install python-docx)

## Notes
- These scripts were built iteratively during the DAT7417 assessment preparation.
- The md_to_docx.py converter handles: headings, paragraphs, lists, tables, code blocks (fenced and indented), inline code, bold, horizontal rules.
- All scripts use python-docx for DOCX manipulation.