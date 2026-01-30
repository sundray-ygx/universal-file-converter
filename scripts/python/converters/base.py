"""
Base converter class for all file format converters.
"""
from abc import ABC, abstractmethod
from pathlib import Path
from typing import Optional, Dict, Any


class BaseConverter(ABC):
    """Base class for all file format converters."""

    def __init__(self, options: Optional[Dict[str, Any]] = None):
        """
        Initialize the converter with options.

        Args:
            options: Dictionary of conversion options
        """
        self.options = options or {}

    @abstractmethod
    def to_markdown(self, input_path: str, output_path: str) -> bool:
        """
        Convert input file to Markdown format.

        Args:
            input_path: Path to input file
            output_path: Path to output Markdown file

        Returns:
            True if conversion successful, False otherwise
        """
        pass

    @abstractmethod
    def to_html(self, input_path: str, output_path: str) -> bool:
        """
        Convert input file to HTML format.

        Args:
            input_path: Path to input file
            output_path: Path to output HTML file

        Returns:
            True if conversion successful, False otherwise
        """
        pass

    def validate_input(self, input_path: str) -> bool:
        """
        Validate that the input file exists and is readable.

        Args:
            input_path: Path to input file

        Returns:
            True if valid, False otherwise
        """
        path = Path(input_path)
        return path.exists() and path.is_file()

    def ensure_output_dir(self, output_path: str) -> None:
        """
        Ensure the output directory exists.

        Args:
            output_path: Path to output file
        """
        output_dir = Path(output_path).parent
        output_dir.mkdir(parents=True, exist_ok=True)
