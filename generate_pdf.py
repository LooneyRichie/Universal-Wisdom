#!/usr/bin/env python3
"""
Generate Universal Wisdom Synthesis PDF
Handles Unicode characters properly
"""

from fpdf import FPDF
import sys

def create_wisdom_pdf():
    """Create a PDF from the universal wisdom synthesis"""
    
    # Read the text file
    with open('universal_wisdom_synthesis.txt', 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Replace problematic Unicode characters with ASCII equivalents
    replacements = {
        '\u2014': '-',  # Em dash
        '\u2013': '-',  # En dash
        '\u2018': "'",  # Left single quote
        '\u2019': "'",  # Right single quote
        '\u201c': '"',  # Left double quote
        '\u201d': '"',  # Right double quote
        '\u2026': '...' # Ellipsis
    }
    
    for unicode_char, ascii_char in replacements.items():
        content = content.replace(unicode_char, ascii_char)
    
    # Create PDF
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font('Arial', 'B', 16)
    
    # Add title
    pdf.cell(0, 10, 'Universal Wisdom Synthesis', 0, 1, 'C')
    pdf.ln(10)
    
    # Add content
    pdf.set_font('Arial', '', 12)
    
    # Split content into lines and add to PDF
    lines = content.split('\n')
    for line in lines:
        if line.strip():
            # Handle headers (lines with = or -)
            if '=' in line and len(line.strip()) == line.count('='):
                continue  # Skip separator lines
            elif line.strip() == 'Universal Wisdom Synthesis':
                continue  # Skip title (already added)
            elif line.startswith('---'):
                pdf.ln(5)
                continue
            else:
                try:
                    pdf.multi_cell(0, 6, line.encode('latin1', 'replace').decode('latin1'))
                except:
                    # If still having issues, use ASCII only
                    clean_line = line.encode('ascii', 'replace').decode('ascii')
                    pdf.multi_cell(0, 6, clean_line)
                pdf.ln(2)
    
    # Output PDF
    pdf.output('universal_wisdom_synthesis.pdf')
    print("✅ PDF created successfully: universal_wisdom_synthesis.pdf")

if __name__ == "__main__":
    try:
        create_wisdom_pdf()
    except Exception as e:
        print(f"❌ Error creating PDF: {e}")
        sys.exit(1)