from docx import Document
from docx.shared import Pt

path = 'university/DAT7417-Programming-for-Data-Analytics/docs/DAT7417-B3-26-27-Assessment Brief.docx'
doc = Document(path)
paras = doc.paragraphs

def find_index(text_substr):
    for i, p in enumerate(paras):
        if text_substr in p.text:
            return i
    return -1

# Work from bottom to top to avoid index shifting

# 1. After "Support any claim..." (index 85) - add critical evaluation note
idx = find_index('Support any claim with evidence')
if idx >= 0:
    next_p = paras[idx + 1]
    new_p = next_p.insert_paragraph_before(
        'Part 4 requires you to critically evaluate your own work, not just describe it. '
        'Show where your solution falls short and what you would change with more time, data, or resources.',
        style='Normal'
    )
    print(f'Inserted after idx {idx}')

# 2. Modify "B. Reflection (about 1,000 words)" (index 80)
idx = find_index('B. Reflection (about 1,000 words)')
if idx >= 0:
    paras[idx].text = 'B. Reflection (about 1,500 words) in five short sections:'
    # Add 5th section after the 4th (which is "AI use: ...")
    # Find the next paragraph after idx that contains "AI use:"
    for j in range(idx + 1, len(paras)):
        if 'AI use:' in paras[j].text:
            next_p = paras[j + 1]
            new_p = next_p.insert_paragraph_before(
                '5. Critical evaluation: what would you do differently with more time, data, or resources? '
                'What are the limitations of your own solution? Support every claim with evidence from your own work.',
                style='List Number'
            )
            print(f'Added 5th reflection section after idx {j}')
            break

# 3. After "Wrap up..." (index ~69)
idx = find_index('Wrap up. End with 3 or 4 sentences')
if idx >= 0:
    next_p = paras[idx + 1]
    new_p1 = next_p.insert_paragraph_before(
        '6. Statistical test. Perform one statistical test (e.g., an independent-samples t-test) to check '
        'whether weekend and weekday ride durations differ significantly. Report the test statistic, '
        'p-value, and what the result means in plain language (50-100 words).',
        style='List Number'
    )
    new_p2 = new_p1.insert_paragraph_before(
        '7. Chart evaluation. For each chart, explain why you chose that chart type, what alternative '
        'you considered, and one thing the chart does not show (50-100 words total).',
        style='List Number'
    )
    print(f'Added tasks 6 and 7 after idx {idx}')

# 4. After "F. Explain two decisions..." (index ~53)
idx = find_index('F. Explain two decisions')
if idx >= 0:
    # Find next paragraph (Evidence to include)
    for j in range(idx + 1, len(paras)):
        if 'Evidence to include' in paras[j].text:
            anchor = paras[j]
            break
    else:
        anchor = paras[idx + 1]
    new_p1 = anchor.insert_paragraph_before(
        'G. Evaluate your cleaning: report what percentage of rows were removed and whether that is '
        'acceptable for this dataset. Suggest one additional data-quality check you would perform with '
        'more time (50-100 words).',
        style='Normal'
    )
    new_p2 = new_p1.insert_paragraph_before(
        'H. Performance reflection: what would change in your code if the dataset were 100 times larger? '
        'Consider memory usage, execution speed, and file size (50-100 words).',
        style='Normal'
    )
    print(f'Added tasks G and H before Evidence section')

# 5. After "You do not need to run any code in this part." (index ~33)
idx = find_index('You do not need to run any code in this part')
if idx >= 0:
    next_p = paras[idx + 1]
    new_p = next_p.insert_paragraph_before(
        '5. Design trade-offs. Compare at least two approaches to one design decision (for example, '
        'how to handle missing values, or whether to validate before or after standardising). Justify '
        'your choice with evidence from your own reasoning (100-150 words).',
        style='List Number'
    )
    print(f'Added design trade-offs task after idx {idx}')

doc.save(path)
print('Saved')
