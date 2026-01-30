#!/bin/bash
# Universal File Converter - Installation Script

set -e

echo "======================================"
echo "Universal File Converter Installer"
echo "======================================"
echo ""

# Check Python version
echo "Checking Python version..."
if ! command -v python3 &> /dev/null; then
    echo "Error: Python 3 is not installed"
    echo "Please install Python 3.8 or higher"
    exit 1
fi

PYTHON_VERSION=$(python3 --version | awk '{print $2}')
echo "Found Python $PYTHON_VERSION"

# Check if version is >= 3.8
PYTHON_MAJOR=$(echo $PYTHON_VERSION | cut -d. -f1)
PYTHON_MINOR=$(echo $PYTHON_VERSION | cut -d. -f2)

if [ "$PYTHON_MAJOR" -lt 3 ] || ([ "$PYTHON_MAJOR" -eq 3 ] && [ "$PYTHON_MINOR" -lt 8 ]); then
    echo "Error: Python 3.8 or higher is required"
    echo "Current version: $PYTHON_VERSION"
    exit 1
fi

echo "Python version check passed"
echo ""

# Check if pip is available
echo "Checking pip..."
if ! command -v pip3 &> /dev/null; then
    echo "Error: pip3 is not installed"
    echo "Please install pip3"
    exit 1
fi

echo "pip3 found"
echo ""

# Install dependencies
echo "Installing Python dependencies..."
pip3 install -r requirements.txt

echo ""
echo "======================================"
echo "Installation completed successfully!"
echo "======================================"
echo ""
echo "To use this plugin with Claude Code:"
echo ""
echo "1. Local installation (for testing):"
echo "   claude --plugin-dir ./universal-file-converter"
echo ""
echo "2. Copy to plugin directory:"
echo "   mkdir -p ~/.claude/plugins"
echo "   cp -r ./universal-file-converter ~/.claude/plugins/"
echo ""
echo "3. Or install via Git (recommended for distribution):"
echo "   claude plugin install <repository-url>"
echo ""
echo "For more information, see README.md"
