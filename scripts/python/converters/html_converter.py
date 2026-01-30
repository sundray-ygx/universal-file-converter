"""
HTML file converter.
"""
import re
from pathlib import Path
from typing import Optional, Dict, Any
from .base import BaseConverter


class HtmlConverter(BaseConverter):
    """Converter for HTML files."""

    def __init__(self, options: Optional[Dict[str, Any]] = None):
        super().__init__(options)
        try:
            import html2text
            self.html2text = html2text
        except ImportError:
            self.html2text = None
        try:
            from bs4 import BeautifulSoup
            self.BeautifulSoup = BeautifulSoup
        except ImportError:
            self.BeautifulSoup = None

    def to_markdown(self, input_path: str, output_path: str) -> bool:
        """Convert HTML to Markdown."""
        if not self.validate_input(input_path):
            return False

        self.ensure_output_dir(output_path)

        if self.html2text:
            return self._to_markdown_html2text(input_path, output_path)
        elif self.BeautifulSoup:
            return self._to_markdown_basic(input_path, output_path)
        else:
            print("HTML conversion requires html2text or beautifulsoup4 library")
            return False

    def _to_markdown_html2text(self, input_path: str, output_path: str) -> bool:
        """Convert using html2text library."""
        try:
            with open(input_path, 'r', encoding='utf-8') as html_file:
                html_content = html_file.read()

            h = self.html2text.HTML2Text()
            h.ignore_links = False
            h.ignore_images = False
            markdown_text = h.handle(html_content)

            with open(output_path, 'w', encoding='utf-8') as md_file:
                md_file.write(markdown_text)
            return True
        except Exception as e:
            print(f"Error converting HTML with html2text: {e}")
            return False

    def _to_markdown_basic(self, input_path: str, output_path: str) -> bool:
        """Basic conversion using BeautifulSoup."""
        try:
            with open(input_path, 'r', encoding='utf-8') as html_file:
                soup = self.BeautifulSoup(html_file, 'html.parser')

            markdown_lines = []

            # Convert HTML elements to Markdown
            for element in soup.find_all(['h1', 'h2', 'h3', 'h4', 'h5', 'h6', 'p', 'ul', 'ol', 'li', 'strong', 'em', 'a', 'img', 'br', 'hr']):
                if element.name == 'h1':
                    markdown_lines.append(f"# {element.get_text()}\n")
                elif element.name == 'h2':
                    markdown_lines.append(f"## {element.get_text()}\n")
                elif element.name == 'h3':
                    markdown_lines.append(f"### {element.get_text()}\n")
                elif element.name in ['h4', 'h5', 'h6']:
                    markdown_lines.append(f"{'#' * int(element.name[1])} {element.get_text()}\n")
                elif element.name == 'p':
                    markdown_lines.append(f"{element.get_text()}\n")
                elif element.name == 'a':
                    text = element.get_text()
                    href = element.get('href', '')
                    markdown_lines.append(f"[{text}]({href})")
                elif element.name == 'img':
                    src = element.get('src', '')
                    alt = element.get('alt', '')
                    markdown_lines.append(f"![{alt}]({src})")
                elif element.name == 'br':
                    markdown_lines.append('\n')
                elif element.name == 'hr':
                    markdown_lines.append('---\n')

            with open(output_path, 'w', encoding='utf-8') as md_file:
                md_file.write('\n'.join(markdown_lines))
            return True
        except Exception as e:
            print(f"Error converting HTML to Markdown: {e}")
            return False

    def to_html(self, input_path: str, output_path: str) -> bool:
        """HTML to HTML (copy with cleanup)."""
        if not self.validate_input(input_path):
            return False

        self.ensure_output_dir(output_path)

        try:
            import shutil
            shutil.copy2(input_path, output_path)
            return True
        except Exception as e:
            print(f"Error copying HTML: {e}")
            return False

    def to_docx(self, input_path: str, output_path: str) -> bool:
        """Convert HTML to DOCX."""
        try:
            # First convert to Markdown, then to DOCX
            md_temp = output_path.replace('.docx', '.md')
            if self.to_markdown(input_path, md_temp):
                from .markdown_converter import MarkdownConverter
                md_conv = MarkdownConverter()
                return md_conv.to_docx(md_temp, output_path)
            return False
        except Exception as e:
            print(f"Error converting HTML to DOCX: {e}")
            return False
