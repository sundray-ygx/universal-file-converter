"""
DOCX (Microsoft Word) file converter.
"""
import os
from pathlib import Path
from typing import Optional, Dict, Any
from .base import BaseConverter


class DocxConverter(BaseConverter):
    """Converter for DOCX files."""

    def __init__(self, options: Optional[Dict[str, Any]] = None):
        super().__init__(options)
        try:
            import mammoth
            self.mammoth = mammoth
        except ImportError:
            self.mammoth = None

    def to_markdown(self, input_path: str, output_path: str) -> bool:
        """Convert DOCX to Markdown."""
        if not self.validate_input(input_path):
            return False

        self.ensure_output_dir(output_path)

        if self.mammoth:
            return self._to_markdown_mammoth(input_path, output_path)
        else:
            return self._to_markdown_basic(input_path, output_path)

    def _to_markdown_mammoth(self, input_path: str, output_path: str) -> bool:
        """Convert using mammoth library (perfect mode)."""
        try:
            with open(input_path, 'rb') as docx_file:
                result = self.mammoth.convert_to_markdown(
                    docx_file,
                    style_map=self._get_style_map()
                )
                markdown_text = result.value

                with open(output_path, 'w', encoding='utf-8') as md_file:
                    md_file.write(markdown_text)
                return True
        except Exception as e:
            print(f"Error converting DOCX with mammoth: {e}")
            return False

    def _to_markdown_basic(self, input_path: str, output_path: str) -> bool:
        """Basic conversion using XML parsing."""
        try:
            import zipfile
            from xml.etree import ElementTree as ET

            markdown_lines = []

            with zipfile.ZipFile(input_path, 'r') as zip_ref:
                # Parse document.xml
                xml_content = zip_ref.read('word/document.xml')
                root = ET.fromstring(xml_content)

                # Namespace
                ns = {'w': 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'}

                for para in root.findall('.//w:p', ns):
                    text_elements = para.findall('.//w:t', ns)
                    para_text = ''.join([t.text for t in text_elements if t.text])

                    if para_text.strip():
                        # Check if it's a heading
                        style = para.find('.//w:pStyle', ns)
                        if style is not None:
                            style_val = style.get(f'{{{ns["w"]}}}val', '')
                            if 'Heading' in style_val:
                                level = style_val.replace('Heading', '').strip() or '1'
                                markdown_lines.append(f"{'#' * int(level)} {para_text}")
                            else:
                                markdown_lines.append(para_text)
                        else:
                            markdown_lines.append(para_text)
                        markdown_lines.append('')

            with open(output_path, 'w', encoding='utf-8') as md_file:
                md_file.write('\n'.join(markdown_lines))
            return True
        except Exception as e:
            print(f"Error in basic DOCX conversion: {e}")
            return False

    def _get_style_map(self) -> str:
        """Get mammoth style map for better conversion."""
        return """
        p[style-name='Heading 1'] => h1:fresh
        p[style-name='Heading 2'] => h2:fresh
        p[style-name='Heading 3'] => h3:fresh
        p[style-name='Title'] => h1:fresh
        """

    def to_html(self, input_path: str, output_path: str) -> bool:
        """Convert DOCX to HTML."""
        if not self.validate_input(input_path):
            return False

        self.ensure_output_dir(output_path)

        if not self.mammoth:
            return False

        try:
            with open(input_path, 'rb') as docx_file:
                result = self.mammoth.convert_to_html(docx_file)
                html_text = result.value

                with open(output_path, 'w', encoding='utf-8') as html_file:
                    html_file.write(html_text)
                return True
        except Exception as e:
            print(f"Error converting DOCX to HTML: {e}")
            return False

    def to_pdf(self, input_path: str, output_path: str) -> bool:
        """Convert DOCX to PDF (requires additional setup)."""
        try:
            # First convert to HTML, then to PDF
            html_temp = output_path.replace('.pdf', '.html')
            if self.to_html(input_path, html_temp):
                return self._html_to_pdf(html_temp, output_path)
            return False
        except Exception as e:
            print(f"Error converting DOCX to PDF: {e}")
            return False

    def to_pptx(self, input_path: str, output_path: str) -> bool:
        """Convert DOCX to PPTX."""
        try:
            # Convert to markdown first, then to PPTX
            md_temp = output_path.replace('.pptx', '.md')
            if self.to_markdown(input_path, md_temp):
                from .pptx_converter import PptxConverter
                pptx_conv = PptxConverter()
                return pptx_conv.from_markdown(md_temp, output_path)
            return False
        except Exception as e:
            print(f"Error converting DOCX to PPTX: {e}")
            return False

    def _html_to_pdf(self, html_path: str, pdf_path: str) -> bool:
        """Convert HTML to PDF using reportlab or similar."""
        try:
            # Simple implementation using weasyprint if available
            from weasyprint import HTML
            HTML(html_path).write_pdf(pdf_path)
            return True
        except ImportError:
            print("PDF conversion requires weasyprint or similar library")
            return False

    def from_markdown(self, md_path: str, output_path: str) -> bool:
        """Create DOCX from Markdown."""
        try:
            from docx import Document
            from docx.shared import Pt
            from docx.enum.text import WD_PARAGRAPH_ALIGNMENT

            doc = Document()

            with open(md_path, 'r', encoding='utf-8') as md_file:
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
                elif line.match(r'^\d+\. '):
                    doc.add_paragraph(line.split('. ', 1)[1], style='List Number')
                else:
                    doc.add_paragraph(line)

            doc.save(output_path)
            return True
        except ImportError:
            print("DOCX creation requires python-docx library")
            return False
        except Exception as e:
            print(f"Error creating DOCX from Markdown: {e}")
            return False
