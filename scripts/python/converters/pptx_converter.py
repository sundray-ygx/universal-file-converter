"""
PPTX (PowerPoint) file converter.
"""
import re
from pathlib import Path
from typing import Optional, Dict, Any, List
from .base import BaseConverter


class PptxConverter(BaseConverter):
    """Converter for PPTX files."""

    def __init__(self, options: Optional[Dict[str, Any]] = None):
        super().__init__(options)
        try:
            from pptx import Presentation
            self.Presentation = Presentation
        except ImportError:
            self.Presentation = None

    def to_markdown(self, input_path: str, output_path: str) -> bool:
        """Convert PPTX to Markdown."""
        if not self.validate_input(input_path):
            return False

        self.ensure_output_dir(output_path)

        if not self.Presentation:
            print("python-pptx library required")
            return False

        try:
            prs = self.Presentation(input_path)
            markdown_lines = []

            for slide_idx, slide in enumerate(prs.slides, start=1):
                markdown_lines.append(f"\n## Slide {slide_idx}\n")

                for shape in slide.shapes:
                    if hasattr(shape, "text") and shape.text.strip():
                        text = shape.text.strip()

                        # Check if it's a title
                        if shape.shape_type == 14:  # Title shape type
                            markdown_lines.append(f"### {text}")
                        else:
                            # Check for text hierarchy
                            if text.isupper() and len(text) < 50:
                                markdown_lines.append(f"### {text}")
                            else:
                                markdown_lines.append(text)
                        markdown_lines.append('')

            with open(output_path, 'w', encoding='utf-8') as md_file:
                md_file.write('\n'.join(markdown_lines))
            return True
        except Exception as e:
            print(f"Error converting PPTX to Markdown: {e}")
            return False

    def to_html(self, input_path: str, output_path: str) -> bool:
        """Convert PPTX to HTML."""
        if not self.validate_input(input_path):
            return False

        if not self.Presentation:
            return False

        try:
            prs = self.Presentation(input_path)
            html_lines = ['<!DOCTYPE html><html><head><meta charset="utf-8">']
            html_lines.append('<style>.slide{border:1px solid #ccc;margin:20px;padding:20px;}</style>')
            html_lines.append('</head><body>')

            for slide_idx, slide in enumerate(prs.slides, start=1):
                html_lines.append(f'<div class="slide"><h2>Slide {slide_idx}</h2>')

                for shape in slide.shapes:
                    if hasattr(shape, "text") and shape.text.strip():
                        html_lines.append(f'<p>{shape.text}</p>')

                html_lines.append('</div>')

            html_lines.append('</body></html>')

            with open(output_path, 'w', encoding='utf-8') as html_file:
                html_file.write(''.join(html_lines))
            return True
        except Exception as e:
            print(f"Error converting PPTX to HTML: {e}")
            return False

    def to_pdf(self, input_path: str, output_path: str) -> bool:
        """Convert PPTX to PDF."""
        try:
            # Convert to HTML first, then to PDF
            html_temp = output_path.replace('.pdf', '.html')
            if self.to_html(input_path, html_temp):
                from weasyprint import HTML
                HTML(html_temp).write_pdf(output_path)
                return True
            return False
        except Exception as e:
            print(f"Error converting PPTX to PDF: {e}")
            return False

    def from_markdown(self, md_path: str, output_path: str) -> bool:
        """Create PPTX from Markdown."""
        if not self.Presentation:
            return False

        try:
            from pptx.util import Inches, Pt

            prs = self.Presentation()

            with open(md_path, 'r', encoding='utf-8') as md_file:
                content = md_file.read()

            # Split by slide separator (--- or ###)
            slides = re.split(r'\n---\n|\n### (?=[^\n]+$)', content)

            for slide_text in slides:
                if not slide_text.strip():
                    continue

                # Add a slide
                slide_layout = prs.slide_layouts[1]  # Title and Content
                slide = prs.slides.add_slide(slide_layout)

                lines = slide_text.strip().split('\n')
                title_set = False

                for line in lines:
                    line = line.strip()
                    if not line:
                        continue

                    if not title_set and not line.startswith('#'):
                        # First non-empty line is the title
                        title_shape = slide.shapes.title
                        title_shape.text = line
                        title_set = True
                    elif line.startswith('# '):
                        slide.shapes.title.text = line[2:]
                        title_set = True
                    else:
                        # Add content
                        if not title_set:
                            slide.shapes.title.text = "Slide"
                            title_set = True

                        # Add text box for content
                        left = Inches(1)
                        top = Inches(2)
                        width = Inches(8)
                        height = Inches(0.5)

                        tb = slide.shapes.add_textbox(left, top, width, height)
                        tf = tb.text_frame
                        tf.text = line

            prs.save(output_path)
            return True
        except Exception as e:
            print(f"Error creating PPTX from Markdown: {e}")
            return False

    def from_pdf(self, pdf_path: str, output_path: str) -> bool:
        """Create PPTX from PDF."""
        try:
            # First convert PDF to Markdown, then to PPTX
            md_temp = output_path.replace('.pptx', '.md')
            from .pdf_converter import PdfConverter
            pdf_conv = PdfConverter()
            if pdf_conv.to_markdown(pdf_path, md_temp):
                return self.from_markdown(md_temp, output_path)
            return False
        except Exception as e:
            print(f"Error creating PPTX from PDF: {e}")
            return False

    def from_docx(self, docx_path: str, output_path: str) -> bool:
        """Create PPTX from DOCX."""
        try:
            # First convert DOCX to Markdown, then to PPTX
            md_temp = output_path.replace('.pptx', '.md')
            from .docx_converter import DocxConverter
            docx_conv = DocxConverter()
            if docx_conv.to_markdown(docx_path, md_temp):
                return self.from_markdown(md_temp, output_path)
            return False
        except Exception as e:
            print(f"Error creating PPTX from DOCX: {e}")
            return False
