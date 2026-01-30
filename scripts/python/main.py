#!/usr/bin/env python3
"""
Universal File Converter - Main Entry Point

This module provides file format conversion capabilities for:
- DOCX (Microsoft Word)
- XLSX (Microsoft Excel)
- PPTX (Microsoft PowerPoint)
- PDF
- HTML
- Markdown

Usage:
    python main.py convert <input_file> <output_file> [options]
    python main.py batch <directory> <target_format> [options]
    python main.py list-formats
"""
import argparse
import json
import sys
from pathlib import Path
from typing import Optional, Dict, Any, List


# Format mapping
FORMAT_MAP = {
    '.docx': 'docx',
    '.xlsx': 'xlsx',
    '.pptx': 'pptx',
    '.pdf': 'pdf',
    '.html': 'html',
    '.htm': 'html',
    '.md': 'markdown',
    '.markdown': 'markdown',
    '.txt': 'markdown',
    '.csv': 'csv',
    '.png': 'png',
    '.jpg': 'png',
    '.jpeg': 'png',
}


def get_converter(source_format: str, options: Optional[Dict[str, Any]] = None):
    """
    Get the appropriate converter for the source format.

    Args:
        source_format: Source file format (e.g., 'docx', 'pdf')
        options: Optional conversion options

    Returns:
        Converter instance or None if format not supported
    """
    from converters import (
        DocxConverter,
        XlsxConverter,
        PptxConverter,
        PdfConverter,
        MarkdownConverter,
        HtmlConverter,
    )

    converter_map = {
        'docx': DocxConverter,
        'xlsx': XlsxConverter,
        'pptx': PptxConverter,
        'pdf': PdfConverter,
        'markdown': MarkdownConverter,
        'html': HtmlConverter,
    }

    converter_class = converter_map.get(source_format)
    if converter_class:
        return converter_class(options)
    return None


def detect_format(file_path: str) -> Optional[str]:
    """
    Detect file format from extension.

    Args:
        file_path: Path to the file

    Returns:
        Format string or None if not detected
    """
    path = Path(file_path)
    ext = path.suffix.lower()
    return FORMAT_MAP.get(ext)


def validate_input(input_path: str) -> bool:
    """
    Validate that the input file exists.

    Args:
        input_path: Path to input file

    Returns:
        True if valid, False otherwise
    """
    path = Path(input_path)
    if not path.exists():
        print(f"Error: Input file '{input_path}' does not exist")
        return False
    if not path.is_file():
        print(f"Error: '{input_path}' is not a file")
        return False
    return True


def convert_file(
    input_path: str,
    output_path: Optional[str] = None,
    target_format: Optional[str] = None,
    **options
) -> bool:
    """
    Convert a file from one format to another.

    Args:
        input_path: Path to input file
        output_path: Path to output file (auto-detected if not specified)
        target_format: Target format (auto-detected from output_path if not specified)
        **options: Additional conversion options

    Returns:
        True if conversion successful, False otherwise
    """
    # Validate input
    if not validate_input(input_path):
        return False

    # Detect source format
    source_format = detect_format(input_path)
    if not source_format:
        print(f"Error: Unsupported input format for '{input_path}'")
        return False

    # Determine output path if not specified
    if not output_path:
        if not target_format:
            print("Error: Either output_path or target_format must be specified")
            return False
        input_stem = Path(input_path).stem
        output_ext = f'.{target_format}' if not target_format.startswith('.') else target_format
        output_path = f"{input_stem}{output_ext}"

    # Determine target format if not specified
    if not target_format:
        target_format = detect_format(output_path)
        if not target_format:
            print(f"Error: Unsupported output format for '{output_path}'")
            return False

    # Get converter
    converter = get_converter(source_format, options)
    if not converter:
        print(f"Error: No converter available for '{source_format}' format")
        return False

    # Perform conversion
    print(f"Converting '{input_path}' to '{output_path}' ({source_format} -> {target_format})...")

    # Call appropriate conversion method
    conversion_map = {
        'docx': {
            'markdown': converter.to_markdown,
            'html': converter.to_html,
            'pdf': 'to_pdf' if hasattr(converter, 'to_pdf') else None,
        },
        'xlsx': {
            'markdown': converter.to_markdown,
            'html': converter.to_html,
            'pdf': 'to_pdf' if hasattr(converter, 'to_pdf') else None,
        },
        'pptx': {
            'markdown': converter.to_markdown,
            'html': converter.to_html,
            'pdf': 'to_pdf' if hasattr(converter, 'to_pdf') else None,
        },
        'pdf': {
            'markdown': converter.to_markdown,
            'html': converter.to_html,
        },
        'markdown': {
            'html': converter.to_html,
            'pdf': 'to_pdf' if hasattr(converter, 'to_pdf') else None,
            'docx': 'to_docx' if hasattr(converter, 'to_docx') else None,
            'pptx': 'to_pptx' if hasattr(converter, 'to_pptx') else None,
            'xlsx': 'to_xlsx' if hasattr(converter, 'to_xlsx') else None,
        },
        'html': {
            'markdown': converter.to_markdown,
            'docx': 'to_docx' if hasattr(converter, 'to_docx') else None,
        },
    }

    # Get conversion method
    conversions = conversion_map.get(source_format, {})
    method_name = conversions.get(target_format)

    if method_name is None:
        # Try direct method call
        method_name = f'to_{target_format}'

    if method_name and isinstance(method_name, str):
        if hasattr(converter, method_name):
            method = getattr(converter, method_name)
        else:
            # Try reverse conversion (from_*)
            reverse_method = f'from_{source_format}'
            if target_format == 'pptx' and hasattr(converter, reverse_method):
                # For PPTX conversion from other formats
                target_converter = get_converter('pptx')
                if target_converter and hasattr(target_converter, reverse_method):
                    method = getattr(target_converter, reverse_method)
                    result = method(input_path, output_path)
                    if result:
                        print(f"Successfully converted to '{output_path}'")
                    return result
            print(f"Error: Conversion from {source_format} to {target_format} is not supported")
            return False
    else:
        method = method_name

    if not method:
        print(f"Error: Conversion from {source_format} to {target_format} is not supported")
        return False

    # Execute conversion
    try:
        result = method(input_path, output_path)
        if result:
            print(f"Successfully converted to '{output_path}'")
        else:
            print(f"Conversion failed")
        return result
    except Exception as e:
        print(f"Error during conversion: {e}")
        return False


def batch_convert(
    directory: str,
    target_format: str,
    pattern: str = '*',
    **options
) -> int:
    """
    Convert multiple files in a directory.

    Args:
        directory: Directory containing files to convert
        target_format: Target format (e.g., 'md', 'pdf')
        pattern: File pattern to match (default: '*')
        **options: Additional conversion options

    Returns:
        Number of successfully converted files
    """
    dir_path = Path(directory)
    if not dir_path.exists() or not dir_path.is_dir():
        print(f"Error: '{directory}' is not a valid directory")
        return 0

    # Find matching files
    files = list(dir_path.glob(pattern))
    if not files:
        print(f"No files found matching pattern '{pattern}' in '{directory}'")
        return 0

    # Filter files that can be converted
    convertible_files = [f for f in files if detect_format(str(f))]

    if not convertible_files:
        print(f"No convertible files found in '{directory}'")
        return 0

    print(f"Found {len(convertible_files)} file(s) to convert")

    # Convert each file
    success_count = 0
    for file_path in convertible_files:
        output_path = str(file_path.with_suffix(f'.{target_format}'))
        if convert_file(str(file_path), output_path, **options):
            success_count += 1

    print(f"Converted {success_count}/{len(convertible_files)} files successfully")
    return success_count


def list_formats() -> None:
    """List all supported file formats."""
    print("Supported file formats:")
    print("\nInput formats:")
    for ext, fmt in sorted(FORMAT_MAP.items()):
        print(f"  {ext} -> {fmt}")

    print("\nSupported conversions:")
    conversions = [
        ("DOCX", "Markdown", "docx -> md"),
        ("DOCX", "HTML", "docx -> html"),
        ("XLSX", "Markdown", "xlsx -> md (tables)"),
        ("PPTX", "Markdown", "pptx -> md"),
        ("PDF", "Markdown", "pdf -> md"),
        ("PDF", "HTML", "pdf -> html"),
        ("HTML", "Markdown", "html -> md"),
        ("Markdown", "HTML", "md -> html"),
        ("Markdown", "PDF", "md -> pdf"),
        ("Markdown", "DOCX", "md -> docx"),
        ("Markdown", "PPTX", "md -> pptx"),
        ("Markdown", "XLSX", "md -> xlsx (tables)"),
        ("CSV", "XLSX", "csv -> xlsx"),
    ]

    for source, target, conversion in conversions:
        print(f"  - {source:12} -> {target:12} ({conversion})")


def main():
    """Main entry point."""
    parser = argparse.ArgumentParser(
        description='Universal File Converter - Convert between various file formats',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Convert DOCX to Markdown
  python main.py convert document.docx document.md

  # Convert PDF to HTML (perfect mode)
  python main.py convert report.pdf report.html --quality perfect

  # Batch convert all DOCX files in a directory to Markdown
  python main.py batch ./documents md --pattern "*.docx"

  # List supported formats
  python main.py list-formats
        """
    )

    subparsers = parser.add_subparsers(dest='command', help='Command to execute')

    # Convert command
    convert_parser = subparsers.add_parser('convert', help='Convert a single file')
    convert_parser.add_argument('input', help='Input file path')
    convert_parser.add_argument('output', nargs='?', help='Output file path')
    convert_parser.add_argument('-f', '--format', help='Target format')
    convert_parser.add_argument('-q', '--quality', choices=['standard', 'perfect'],
                                default='perfect', help='Conversion quality mode')
    convert_parser.add_argument('--pattern', help='File pattern for batch mode')

    # Batch command
    batch_parser = subparsers.add_parser('batch', help='Convert multiple files')
    batch_parser.add_argument('directory', help='Directory containing files')
    batch_parser.add_argument('format', help='Target format')
    batch_parser.add_argument('--pattern', default='*', help='File pattern to match')
    batch_parser.add_argument('-q', '--quality', choices=['standard', 'perfect'],
                             default='perfect', help='Conversion quality mode')

    # List formats command
    subparsers.add_parser('list-formats', help='List supported formats')

    args = parser.parse_args()

    if not args.command:
        parser.print_help()
        return 0

    if args.command == 'convert':
        options = {'quality': args.quality}
        result = convert_file(args.input, args.output, args.format, **options)
        return 0 if result else 1

    elif args.command == 'batch':
        options = {'quality': args.quality}
        success_count = batch_convert(args.directory, args.format, args.pattern, **options)
        return 0 if success_count > 0 else 1

    elif args.command == 'list-formats':
        list_formats()
        return 0

    return 0


if __name__ == '__main__':
    sys.exit(main())
