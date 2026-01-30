"""
Markdown file converter.
"""
import re
from pathlib import Path
from typing import Optional, Dict, Any
from .base import BaseConverter


class MarkdownConverter(BaseConverter):
    """Converter for Markdown files (as source)."""

    def __init__(self, options: Optional[Dict[str, Any]] = None):
        super().__init__(options)
        try:
            import markdown
            self.markdown = markdown
        except ImportError:
            self.markdown = None

    def to_markdown(self, input_path: str, output_path: str) -> bool:
        """Markdown to Markdown (copy)."""
        if not self.validate_input(input_path):
            return False

        self.ensure_output_dir(output_path)

        try:
            import shutil
            shutil.copy2(input_path, output_path)
            return True
        except Exception as e:
            print(f"Error copying Markdown: {e}")
            return False

    def to_html(self, input_path: str, output_path: str) -> bool:
        """Convert Markdown to HTML."""
        if not self.validate_input(input_path):
            return False

        self.ensure_output_dir(output_path)

        if not self.markdown:
            print("markdown library required")
            return False

        try:
            with open(input_path, 'r', encoding='utf-8') as md_file:
                md_content = md_file.read()

            html = self.markdown.markdown(md_content)

            # Wrap in HTML document
            full_html = f"""<!DOCTYPE html>
<html>
<head>
    <meta charset="utf-8">
    <style>
        body {{ max-width: 800px; margin: 0 auto; padding: 20px; font-family: Arial, sans-serif; }}
        h1, h2, h3 {{ color: #333; }}
        code {{ background: #f4f4f4; padding: 2px 5px; }}
        pre {{ background: #f4f4f4; padding: 10px; overflow-x: auto; }}
    </style>
</head>
<body>
{html}
</body>
</html>"""

            with open(output_path, 'w', encoding='utf-8') as html_file:
                html_file.write(full_html)
            return True
        except Exception as e:
            print(f"Error converting Markdown to HTML: {e}")
            return False

    def to_pdf(self, input_path: str, output_path: str) -> bool:
        """Convert Markdown to PDF."""
        try:
            # First convert to HTML, then to PDF
            html_temp = output_path.replace('.pdf', '.html')
            if self.to_html(input_path, html_temp):
                from weasyprint import HTML
                HTML(html_temp).write_pdf(output_path)
                return True
            return False
        except ImportError:
            print("PDF conversion requires weasyprint library")
            return False
        except Exception as e:
            print(f"Error converting Markdown to PDF: {e}")
            return False

    def to_docx(self, input_path: str, output_path: str) -> bool:
        """Convert Markdown to DOCX."""
        try:
            from docx import Document
            from docx.shared import Pt

            doc = Document()

            with open(input_path, 'r', encoding='utf-8') as md_file:
                content = md_file.read()

            lines = content.split('\n')
            for line in lines:
                line = line.rstrip()
                if not line:
                    doc.add_paragraph()
                elif line.startswith('# '):
                    doc.add_heading(line[2:], level=1)
                elif line.startswith('## '):
                    doc.add_heading(line[3:], level=2)
                elif line.startswith('### '):
                    doc.add_heading(line[4:], level=3)
                elif line.startswith('- ') or line.startswith('* '):
                    doc.add_paragraph(line[2:], style='List Bullet')
                elif re.match(r'^\d+\. ', line):
                    doc.add_paragraph(line.split('. ', 1)[1], style='List Number')
                else:
                    # Check for bold and italic
                    p = doc.add_paragraph()
                    self._add_formatted_text(p, line)

            doc.save(output_path)
            return True
        except ImportError:
            print("DOCX creation requires python-docx library")
            return False
        except Exception as e:
            print(f"Error converting Markdown to DOCX: {e}")
            return False

    def _add_formatted_text(self, paragraph, text: str):
        """Add text with formatting to paragraph."""
        from docx.oxml.shared import OxmlElement
        from docx.oxml.ns import qn

        # Simple parsing for bold and italic
        parts = re.split(r'(\*\*.*?\*\*|_.*?_)', text)
        for part in parts:
            if not part:
                continue
            if part.startswith('**') and part.endswith('**'):
                run = paragraph.add_run(part[2:-2])
                run.bold = True
            elif part.startswith('_') and part.endswith('_'):
                run = paragraph.add_run(part[1:-1])
                run.italic = True
            else:
                paragraph.add_run(part)

    def to_pptx(self, input_path: str, output_path: str) -> bool:
        """Convert Markdown to PPTX."""
        try:
            from pptx import Presentation
            from pptx.util import Inches

            prs = Presentation()

            with open(input_path, 'r', encoding='utf-8') as md_file:
                content = md_file.read()

            # Split by slide separator
            slides = re.split(r'\n---\n', content)

            for slide_text in slides:
                if not slide_text.strip():
                    continue

                slide_layout = prs.slide_layouts[1]
                slide = prs.slides.add_slide(slide_layout)

                lines = slide_text.strip().split('\n')
                title_set = False

                for line in lines:
                    line = line.strip()
                    if not line:
                        continue

                    if not title_set and (line.startswith('# ') or not line.startswith('#')):
                        title = line[2:] if line.startswith('# ') else line
                        slide.shapes.title.text = title
                        title_set = True
                    elif line.startswith('## '):
                        slide.shapes.title.text = line[3:]
                        title_set = True

            prs.save(output_path)
            return True
        except ImportError:
            print("PPTX creation requires python-pptx library")
            return False
        except Exception as e:
            print(f"Error converting Markdown to PPTX: {e}")
            return False

    def to_xlsx(self, input_path: str, output_path: str) -> bool:
        """Convert Markdown tables to XLSX."""
        try:
            import openpyxl

            wb = openpyxl.Workbook()
            ws = wb.active

            with open(input_path, 'r', encoding='utf-8') as md_file:
                lines = md_file.readlines()

            current_row = 1
            for line in lines:
                line = line.strip()
                if line.startswith('|'):
                    cells = [cell.strip() for cell in line.split('|')[1:-1]]
                    # Skip separator lines
                    if not all(re.match(r'^:?\-+:?$', cell) for cell in cells):
                        for col_idx, cell in enumerate(cells, start=1):
                            ws.cell(row=current_row, column=col_idx, value=cell)
                        current_row += 1

            wb.save(output_path)
            return True
        except ImportError:
            print("XLSX creation requires openpyxl library")
            return False
        except Exception as e:
            print(f"Error converting Markdown to XLSX: {e}")
            return False
