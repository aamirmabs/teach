from docx import Document

path = 'university/DAT7417-Programming-for-Data-Analytics/docs/DAT7417-B3-26-27-Assessment Brief.docx'
doc = Document(path)
paras = doc.paragraphs

def find_index(text_substr):
    for i, p in enumerate(paras):
        if text_substr in p.text:
            return i
    return -1

# Work from bottom to top

# 1. Remove "Part 4 requires you to critically evaluate..." (index ~92)
idx = find_index('Part 4 requires you to critically evaluate')
if idx >= 0:
    paras[idx]._element.getparent().remove(paras[idx]._element)
    print(f'Removed idx {idx}')

# 2. Remove "5. Critical evaluation..." (index ~90)
idx = find_index('5. Critical evaluation: what would you do differently')
if idx >= 0:
    paras[idx]._element.getparent().remove(paras[idx]._element)
    print(f'Removed idx {idx}')

# 3. Revert reflection to 1,000 words, 4 sections
idx = find_index('B. Reflection (about 1,500 words)')
if idx >= 0:
    paras[idx].text = 'B. Reflection (about 1,000 words) in four short sections:'
    print(f'Reverted reflection at idx {idx}')

# 4. Remove "7. Chart evaluation..." (index ~73)
idx = find_index('7. Chart evaluation. For each chart')
if idx >= 0:
    paras[idx]._element.getparent().remove(paras[idx]._element)
    print(f'Removed idx {idx}')

# 5. Remove "6. Statistical test..." (index ~74)
idx = find_index('6. Statistical test. Perform one statistical test')
if idx >= 0:
    paras[idx]._element.getparent().remove(paras[idx]._element)
    print(f'Removed idx {idx}')

# 6. Remove "H. Performance reflection..." (index ~55)
idx = find_index('H. Performance reflection: what would change')
if idx >= 0:
    paras[idx]._element.getparent().remove(paras[idx]._element)
    print(f'Removed idx {idx}')

# 7. Remove "G. Evaluate your cleaning..." (index ~56)
idx = find_index('G. Evaluate your cleaning: report what percentage')
if idx >= 0:
    paras[idx]._element.getparent().remove(paras[idx]._element)
    print(f'Removed idx {idx}')

# 8. Remove "5. Design trade-offs..." (index ~34)
idx = find_index('5. Design trade-offs. Compare at least two approaches')
if idx >= 0:
    paras[idx]._element.getparent().remove(paras[idx]._element)
    print(f'Removed idx {idx}')

# Now re-read paragraphs (indices shifted)
paras = doc.paragraphs

# 9. Add syllabus-grounded tasks to Part 1
# Insert after "You do not need to run any code in this part."
idx = find_index('You do not need to run any code in this part')
if idx >= 0:
    next_p = paras[idx + 1]
    new_p = next_p.insert_paragraph_before(
        '5. Error handling. Explain how your design handles invalid or missing data '
        '(for example, what happens when a station name is blank or a duration is negative).',
        style='List Number'
    )
    print(f'Added error handling task to Part 1')

# Re-read
paras = doc.paragraphs

# 10. Add syllabus-grounded tasks to Part 2
# Insert G, H, I after "F. Explain two decisions..."
idx = find_index('F. Explain two decisions')
if idx >= 0:
    # Find "Evidence to include" paragraph
    for j in range(idx + 1, len(paras)):
        if 'Evidence to include' in paras[j].text:
            anchor = paras[j]
            break
    else:
        anchor = paras[idx + 1]
    new_p1 = anchor.insert_paragraph_before(
        'I. Add docstrings to all functions in cityride_tools.py describing what each function '
        'does, its parameters, and what it returns.',
        style='Normal'
    )
    new_p2 = new_p1.insert_paragraph_before(
        'H. Add error handling to your report script: what happens if the rides file is missing or '
        'empty? Print a clear message and exit gracefully.',
        style='Normal'
    )
    new_p3 = new_p2.insert_paragraph_before(
        'G. Write 2 additional tests for edge cases not covered by the provided tests (for example, '
        'a row with a valid station but an invalid rating, or a duplicate with different data). '
        'Add them to a separate file called test_extra.py.',
        style='Normal'
    )
    print(f'Added tasks G, H, I to Part 2')

# Re-read
paras = doc.paragraphs

# 11. Add syllabus-grounded tasks to Part 3
# Insert after "5. Wrap up..."
idx = find_index('5. Wrap up. End with 3 or 4 sentences')
if idx >= 0:
    next_p = paras[idx + 1]
    new_p = next_p.insert_paragraph_before(
        '6. Use at least 3 different chart types across your 3 or 4 charts (for example, bar, '
        'histogram, and box plot).',
        style='List Number'
    )
    print(f'Added chart types task to Part 3')

# 12. Update Part 1 marking criteria justification to mention error handling
# (already covered in the justification task)

doc.save(path)
print('Saved')
