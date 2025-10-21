"""
Helpers to save research outputs in Markdown, HTML, or PDF.
"""

import markdown
import pdfkit
from pathlib import Path

def md_to_html(md_content: str, output_file: str):
    """
    Convert Markdown string to HTML and save to a file.
    """
    html_content = markdown.markdown(md_content, extensions=['extra', 'toc', 'tables'])
    Path(output_file).parent.mkdir(parents=True, exist_ok=True)
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write(html_content)
    return output_file


def md_to_pdf(md_content: str, output_file: str):
    """
    Convert Markdown string to PDF using pdfkit (requires wkhtmltopdf).
    """
    html_content = markdown.markdown(md_content, extensions=['extra', 'toc', 'tables'])
    Path(output_file).parent.mkdir(parents=True, exist_ok=True)
    pdfkit.from_string(html_content, output_file)
    return output_file


# Save raw text to file
def save_text(content: str, output_file: str):
    Path(output_file).parent.mkdir(parents=True, exist_ok=True)
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write(content)
    return output_file
