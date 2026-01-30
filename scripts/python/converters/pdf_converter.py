"""
PDF file converter.
"""
import re
from pathlib import Path
from typing import Optional, Dict, Any, List
from .base import BaseConverter


class PdfConverter(BaseConverter):
    """Converter for PDF files."""

    def __init__(self, options: Optional[Dict[str, Any]] = None):
        super().__init__(options)
        self.quality_mode = options.get('quality', 'perfect') if options else 'perfect'
        try:
            import pypdf
            self.pypdf = pypdf
        except ImportError:
            self.pypdf = None
        try:
            import pdfplumber
            self.pdfplumber = pdfplumber
        except ImportError:
            self.pdfplumber = None

    def to_markdown(self, input_path: str, output_path: str) -> bool:
        """Convert PDF to Markdown."""
        if not self.validate_input(input_path):
            return False

        self.ensure_output_dir(output_path)

        if self.quality_mode == 'perfect' and self.pdfplumber:
            return self._to_markdown_perfect(input_path, output_path)
        elif self.pypdf:
            return self._to_markdown_standard(input_path, output_path)
        else:
            print("PDF conversion requires pypdf or pdfplumber library")
            return False

    def _to_markdown_perfect(self, input_path: str, output_path: str) -> bool:
        """Convert using pdfplumber (perfect mode)."""
        try:
            markdown_lines = []

            with self.pdfplumber.open(input_path) as pdf:
                for page_num, page in enumerate(pdf.pages, start=1):
                    text = page.extract_text()
                    if text:
                        markdown_lines.append(f"\n## Page {page_num}\n")
                        markdown_lines.append(text)
                        markdown_lines.append('')

                    # Extract tables
                    tables = page.extract_tables()
                    if tables:
                        for table in tables:
                            markdown_lines.append('\n| ' + ' | '.join(
                                str(cell) if cell is not None else '' for cell in table[0]
                            ) + ' |')
                            markdown_lines.append('| ' + ' | '.join(['---'] * len(table[0])) + ' |')
                            for row in table[1:]:
                                markdown_lines.append('| ' + ' | '.join(
                                    str(cell) if cell is not None else '' for cell in row
                                ) + ' |')
                            markdown_lines.append('')

            with open(output_path, 'w', encoding='utf-8') as md_file:
                md_file.write('\n'.join(markdown_lines))
            return True
        except Exception as e:
            print(f"Error in perfect PDF conversion: {e}")
            return self._to_markdown_standard(input_path, output_path)

    def _to_markdown_standard(self, input_path: str, output_path: str) -> bool:
        """Convert using pypdf (standard mode)."""
        try:
            markdown_lines = []

            with open(input_path, 'rb') as file:
                pdf_reader = self.pypdf.PdfReader(file)

                for page_num, page in enumerate(pdf_reader.pages, start=1):
                    text = page.extract_text()
                    if text.strip():
                        markdown_lines.append(f"\n## Page {page_num}\n")
                        markdown_lines.append(text)
                        markdown_lines.append('')

            with open(output_path, 'w', encoding='utf-8') as md_file:
                md_file.write('\n'.join(markdown_lines))
            return True
        except Exception as e:
            print(f"Error converting PDF to Markdown: {e}")
            return False

    def to_html(self, input_path: str, output_path: str) -> bool:
        """Convert PDF to HTML."""
        if not self.validate_input(input_path):
            return False

        if not self.pypdf:
            return False

        try:
            html_lines = ['<!DOCTYPE html><html><head><meta charset="utf-8">']
            html_lines.append('<style>.page{margin:20px;padding:20px;border:1px solid #ccc;}</style>')
            html_lines.append('</head><body>')

            with open(input_path, 'rb') as file:
                pdf_reader = self.pypdf.PdfReader(file)

                for page_num, page in enumerate(pdf_reader.pages, start=1):
                    text = page.extract_text()
                    html_lines.append(f'<div class="page">')
                    html_lines.append(f'<h2>Page {page_num}</h2>')
                    html_lines.append(f'<pre>{text}</pre>')
                    html_lines.append('</div>')

            html_lines.append('</body></html>')

            with open(output_path, 'w', encoding='utf-8') as html_file:
                html_file.write(''.join(html_lines))
            return True
        except Exception as e:
            print(f"Error converting PDF to HTML: {e}")
            return False

    def to_docx(self, input_path: str, output_path: str) -> bool:
        """Convert PDF to DOCX."""
        try:
            # First convert to Markdown, then to DOCX
            md_temp = output_path.replace('.docx', '.md')
            if self.to_markdown(input_path, md_temp):
                from .docx_converter import DocxConverter
                docx_conv = DocxConverter()
                return docx_conv.from_markdown(md_temp, output_path)
            return False
        except Exception as e:
            print(f"Error converting PDF to DOCX: {e}")
            return False

    def to_pptx(self, input_path: str, output_path: str) -> bool:
        """Convert PDF to PPTX."""
        try:
            # First convert to Markdown, then to PPTX
            md_temp = output_path.replace('.pptx', '.md')
            if self.to_markdown(input_path, md_temp):
                from .pptx_converter import PptxConverter
                pptx_conv = PptxConverter()
                return pptx_conv.from_markdown(md_temp, output_path)
            return False
        except Exception as e:
            print(f"Error converting PDF to PPTX: {e}")
            return False
