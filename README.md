# PDF to Word Converter

A Python tool that recursively converts all PDF files in a source folder to Microsoft Word format, preserving the exact folder structure and filenames.

## Overview

This repository provides a simple command-line tool to batch convert PDF documents to Microsoft Word (.docx) format. It maintains:

- **Same folder structure**: All subdirectories are preserved
- **Same filenames**: Only the extension changes from `.pdf` to `.docx`
- **High fidelity**: Uses advanced conversion to preserve formatting, tables, and layout

## Quick Start

### 1. Installation

```bash
# Clone or navigate to this repository
cd pdf-to-word

# Install dependencies
pip install -r requirements.txt
```

### 2. Prepare Your PDFs

Place all PDF files you want to convert in the `pdfs/` folder. You can use nested subdirectories—the structure will be preserved.

```
pdfs/
├── document1.pdf
├── folder1/
│   ├── document2.pdf
│   └── document3.pdf
└── folder2/
    └── document4.pdf
```

### 3. Run the Converter

```bash
python convert.py
```

Converted Word documents will appear in the `words/` folder with the same structure:

```
words/
├── document1.docx
├── folder1/
│   ├── document2.docx
│   └── document3.docx
└── folder2/
    └── document4.docx
```

## How It Works

The converter uses the following process:

1. **Discovery**: Recursively scans the `pdfs/` folder for all `.pdf` files
2. **Path Mapping**: For each PDF, calculates the corresponding output path in `words/` maintaining relative structure
3. **Conversion**: Uses the `pdf2docx` library to convert PDF content to Word format
4. **Output**: Creates directories as needed and saves the `.docx` file

## Features

- **Recursive Processing**: Handles unlimited nesting levels of subdirectories
- **Batch Conversion**: Processes all PDFs in a single command
- **Progress Reporting**: Shows real-time progress with success/failure indicators
- **Error Handling**: Continues processing if individual files fail, with summary report
- **Duplicate Safe**: Won't overwrite existing files unless necessary

## Libraries Used

### pdf2docx

The core conversion engine. This library extracts text, images, tables, and formatting from PDFs and reconstructs them in Word documents.

- **PyPI**: https://pypi.org/project/pdf2docx/
- **GitHub**: https://github.com/dothinking/pdf2docx
- **Documentation**: https://pdf2docx.readthedocs.io/

**Why this library?**
- Pure Python implementation (no external dependencies like LibreOffice)
- Preserves text formatting, fonts, and colors
- Handles tables with cell background colors and borders
- Extracts and embeds images
- Supports paragraph alignment and spacing

### Standard Library Dependencies

- **pathlib**: Modern path manipulation (replaces older `os.path`)
- **os**: Operating system interface for file operations

## Project Structure

```
pdf-to-word/
├── convert.py          # Main conversion script
├── requirements.txt    # Python dependencies
├── README.md          # This file
├── pdfs/              # Source PDF files (you create this)
└── words/             # Output Word files (created automatically)
```

## Requirements

- Python 3.7 or higher
- pip (Python package manager)
- Approximately 50MB disk space for dependencies

## Supported PDF Features

The converter attempts to preserve:

| Feature | Support Level |
|---------|--------------|
| Text content | ✓ Full |
| Fonts and styling | ✓ High |
| Paragraph alignment | ✓ Full |
| Tables | ✓ High (including cell colors) |
| Images | ✓ Full |
| Page layout | ~ Partial |
| Headers/Footers | ~ Basic |
| Complex layouts | ~ Best effort |

**Note**: PDF is a presentation format, Word is an editing format. Some complex PDF layouts may not convert perfectly.

## Troubleshooting

### Installation Issues

If you encounter errors installing `pdf2docx`, you may need system dependencies:

**Windows:**
Usually works without additional dependencies.

**macOS:**
```bash
brew install freetype
```

**Linux (Ubuntu/Debian):**
```bash
sudo apt-get install python3-dev libxml2-dev libxslt1-dev
```

### Conversion Quality

If the output doesn't match expectations:

1. **Check the PDF**: Scanned PDFs (images) cannot be converted to editable text without OCR
2. **Complex layouts**: Multi-column PDFs may need manual adjustment after conversion
3. **Fonts**: Missing fonts will be substituted with available alternatives

### Memory Issues

Large PDF files may consume significant memory. If you encounter memory errors:

- Convert files individually
- Split large PDFs before conversion
- Increase available system memory

## Command Line Usage

Basic usage:
```bash
python convert.py
```

The script will:
1. Look for PDFs in `./pdfs/`
2. Create `./words/` if it doesn't exist
3. Convert all files and report progress

Exit codes:
- `0`: All conversions successful (or no PDFs found)
- `1`: One or more conversions failed, or pdfs folder missing

## Development

### Running Tests

To verify your installation works:

```bash
python -c "from pdf2docx import Converter; print('pdf2docx installed successfully')"
```

### Customization

To modify output location, edit `convert.py`:

```python
# Change these lines in main()
pdfs_dir = script_dir / "my_pdfs"      # Source folder
words_dir = script_dir / "my_words"    # Output folder
```

## License

This project uses the following open-source libraries:

- **pdf2docx**: MIT License (https://github.com/dothinking/pdf2docx/blob/master/LICENSE)

Your original content (PDFs and generated Word files) remains your property.

## Contributing

This is a personal utility script. For feature requests or issues with the conversion quality, please refer to the upstream [pdf2docx project](https://github.com/dothinking/pdf2docx).

## Resources

- [PDF to Word Conversion Guide](https://pdf2docx.readthedocs.io/en/latest/quickstart.html)
- [Python Pathlib Documentation](https://docs.python.org/3/library/pathlib.html)
- [Microsoft Word File Format (DOCX)](https://en.wikipedia.org/wiki/Office_Open_XML)
