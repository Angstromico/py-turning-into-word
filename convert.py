#!/usr/bin/env python3
"""
PDF to Word Converter
Recursively converts all PDFs in the 'pdfs' folder to Word documents,
maintaining the exact same folder structure and filenames.
"""

import os
import sys
from pathlib import Path
from pdf2docx import Converter


def convert_pdf_to_word(pdf_path: Path, output_path: Path) -> bool:
    """
    Convert a single PDF file to Word format.

    Args:
        pdf_path: Path to the source PDF file
        output_path: Path where the Word document will be saved

    Returns:
        True if conversion succeeded, False otherwise
    """
    try:
        output_path.parent.mkdir(parents=True, exist_ok=True)

        cv = Converter(str(pdf_path))
        cv.convert(str(output_path), start=0, end=None)
        cv.close()

        print(f"  ✓ Converted: {pdf_path.name}")
        return True

    except Exception as e:
        print(f"  ✗ Failed to convert {pdf_path.name}: {e}")
        return False


def find_pdf_files(root_dir: Path) -> list[Path]:
    """
    Recursively find all PDF files in the given directory.

    Args:
        root_dir: Root directory to search

    Returns:
        List of paths to PDF files
    """
    return list(root_dir.rglob("*.pdf"))


def main():
    """Main entry point for the converter."""
    script_dir = Path(__file__).parent.resolve()
    pdfs_dir = script_dir / "pdfs"
    words_dir = script_dir / "words"

    if not pdfs_dir.exists():
        print(f"Error: 'pdfs' folder not found at {pdfs_dir}")
        print("Please create a 'pdfs' folder and add your PDF files there.")
        sys.exit(1)

    pdf_files = find_pdf_files(pdfs_dir)

    if not pdf_files:
        print("No PDF files found in the 'pdfs' folder.")
        sys.exit(0)

    print(f"Found {len(pdf_files)} PDF file(s) to convert...")
    print(f"Output will be saved to: {words_dir}\n")

    success_count = 0
    fail_count = 0

    for pdf_path in pdf_files:
        relative_path = pdf_path.relative_to(pdfs_dir)
        output_path = words_dir / relative_path.with_suffix(".docx")

        print(f"[{success_count + fail_count + 1}/{len(pdf_files)}] {relative_path}")

        if convert_pdf_to_word(pdf_path, output_path):
            success_count += 1
        else:
            fail_count += 1

    print(f"\n{'=' * 50}")
    print(f"Conversion complete!")
    print(f"  Successful: {success_count}")
    print(f"  Failed: {fail_count}")
    print(f"  Total: {len(pdf_files)}")
    print(f"{'=' * 50}")

    if fail_count > 0:
        sys.exit(1)


if __name__ == "__main__":
    main()
