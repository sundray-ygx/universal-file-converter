"""
XLSX (Excel) file converter.
"""
import re
from pathlib import Path
from typing import Optional, Dict, Any, List
from .base import BaseConverter


class XlsxConverter(BaseConverter):
    """Converter for XLSX files."""

    def __init__(self, options: Optional[Dict[str, Any]] = None):
        super().__init__(options)
        try:
            import openpyxl
            self.openpyxl = openpyxl
        except ImportError:
            self.openpyxl = None

    def to_markdown(self, input_path: str, output_path: str) -> bool:
        """Convert XLSX to Markdown tables."""
        if not self.validate_input(input_path):
            return False

        self.ensure_output_dir(output_path)

        if not self.openpyxl:
            print("openpyxl library required for XLSX conversion")
            return False

        try:
            wb = self.openpyxl.load_workbook(input_path, data_only=True)
            markdown_content = []

            for sheet_name in wb.sheetnames:
                ws = wb[sheet_name]
                markdown_content.append(f"\n## {sheet_name}\n")

                # Find the actual data range
                data = []
                for row in ws.iter_rows(values_only=True):
                    if any(cell is not None for cell in row):
                        data.append(row)

                if not data:
                    continue

                # Convert to markdown table
                if len(data) > 0:
                    # Header row
                    header = [str(cell) if cell is not None else '' for cell in data[0]]
                    markdown_content.append('| ' + ' | '.join(header) + ' |')
                    markdown_content.append('| ' + ' | '.join(['---'] * len(header)) + ' |')

                    # Data rows
                    for row in data[1:]:
                        row_data = [str(cell) if cell is not None else '' for cell in row]
                        # Pad row if necessary
                        while len(row_data) < len(header):
                            row_data.append('')
                        markdown_content.append('| ' + ' | '.join(row_data[:len(header)]) + ' |')

                    markdown_content.append('')

            with open(output_path, 'w', encoding='utf-8') as md_file:
                md_file.write('\n'.join(markdown_content))
            return True
        except Exception as e:
            print(f"Error converting XLSX to Markdown: {e}")
            return False

    def to_html(self, input_path: str, output_path: str) -> bool:
        """Convert XLSX to HTML tables."""
        if not self.validate_input(input_path):
            return False

        if not self.openpyxl:
            return False

        try:
            wb = self.openpyxl.load_workbook(input_path, data_only=True)
            html_content = ['<!DOCTYPE html><html><head><meta charset="utf-8">']
            html_content.append('<style>table{border-collapse:collapse}td,th{border:1px solid #ccc;padding:8px}</style>')
            html_content.append('</head><body>')

            for sheet_name in wb.sheetnames:
                ws = wb[sheet_name]
                html_content.append(f'<h2>{sheet_name}</h2>')
                html_content.append('<table>')

                for row in ws.iter_rows(values_only=True):
                    html_content.append('<tr>')
                    for cell in row:
                        html_content.append(f'<td>{cell if cell is not None else ""}</td>')
                    html_content.append('</tr>')

                html_content.append('</table>')

            html_content.append('</body></html>')

            with open(output_path, 'w', encoding='utf-8') as html_file:
                html_file.write(''.join(html_content))
            return True
        except Exception as e:
            print(f"Error converting XLSX to HTML: {e}")
            return False

    def to_pdf(self, input_path: str, output_path: str) -> bool:
        """Convert XLSX to PDF."""
        try:
            # Convert to HTML first, then to PDF
            html_temp = output_path.replace('.pdf', '.html')
            if self.to_html(input_path, html_temp):
                from weasyprint import HTML
                HTML(html_temp).write_pdf(output_path)
                return True
            return False
        except Exception as e:
            print(f"Error converting XLSX to PDF: {e}")
            return False

    def from_markdown(self, md_path: str, output_path: str) -> bool:
        """Create XLSX from Markdown tables."""
        if not self.openpyxl:
            return False

        try:
            import re

            wb = self.openpyxl.Workbook()
            ws = wb.active
            ws.title = "Sheet1"

            with open(md_path, 'r', encoding='utf-8') as md_file:
                lines = md_file.readlines()

            current_row = 1
            for line in lines:
                line = line.strip()
                if line.startswith('##'):
                    # New sheet
                    if current_row > 1:
                        ws = wb.create_sheet(title=line[2:].strip())
                        current_row = 1
                elif line.startswith('|'):
                    # Table row
                    cells = [cell.strip() for cell in line.split('|')[1:-1]]
                    # Skip separator lines
                    if not all(re.match(r'^:?\-+:?$', cell) for cell in cells):
                        for col_idx, cell in enumerate(cells, start=1):
                            ws.cell(row=current_row, column=col_idx, value=cell)
                        current_row += 1

            wb.save(output_path)
            return True
        except Exception as e:
            print(f"Error creating XLSX from Markdown: {e}")
            return False

    def from_csv(self, csv_path: str, output_path: str) -> bool:
        """Create XLSX from CSV."""
        if not self.openpyxl:
            return False

        try:
            import csv

            wb = self.openpyxl.Workbook()
            ws = wb.active

            with open(csv_path, 'r', encoding='utf-8') as csv_file:
                reader = csv.reader(csv_file)
                for row_idx, row in enumerate(reader, start=1):
                    for col_idx, cell in enumerate(row, start=1):
                        ws.cell(row=row_idx, column=col_idx, value=cell)

            wb.save(output_path)
            return True
        except Exception as e:
            print(f"Error creating XLSX from CSV: {e}")
            return False
