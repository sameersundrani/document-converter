#!/usr/bin/env python3
"""
Document to Markdown Converter Pipeline for Docling 2.44.0
Converts PDF, DOCX, PPTX, XLSX, HTML, and more to Markdown
"""

import os
import sys
import json
from pathlib import Path
from typing import List, Optional, Dict
import logging

# Docling 2.44.0 correct imports
from docling.document_converter import DocumentConverter
from docling.datamodel.base_models import InputFormat
from docling.datamodel.pipeline_options import (
    PdfPipelineOptions,
    EasyOcrOptions,
    TesseractOcrOptions,
    TesseractCliOcrOptions,
)

# Optional: rich for better CLI output
try:
    from rich.console import Console
    from rich.progress import track
    from rich.table import Table
    console = Console()
    RICH_AVAILABLE = True
except ImportError:
    RICH_AVAILABLE = False
    print("Note: Install 'rich' for better CLI output: pip install rich")

# Set up logging
logging.basicConfig(level=logging.INFO, format='%(message)s')
logger = logging.getLogger(__name__)

class DoclingConverter:
    """
    Docling 2.44.0 Document Converter
    Supports PDF, DOCX, PPTX, XLSX, HTML, Images, and more
    """

    def __init__(self,
                 output_dir: str = "output",
                 enable_ocr: bool = False,
                 ocr_engine: str = "easyocr",
                 table_structure: bool = True,
                 artifacts_path: Optional[str] = None):
        """
        Initialize the converter with Docling 2.44.0

        Args:
            output_dir: Directory for output files
            enable_ocr: Enable OCR for scanned documents
            ocr_engine: OCR engine to use (easyocr, tesseract, tesseract_cli)
            table_structure: Enable advanced table structure recognition
            artifacts_path: Path to store/load model artifacts
        """
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(exist_ok=True, parents=True)

        # Statistics tracking
        self.stats = {"success": 0, "failed": 0, "skipped": 0}

        # Configure pipeline options
        self.pipeline_options = self._configure_pipeline(
            enable_ocr, ocr_engine, table_structure, artifacts_path
        )

        # Initialize converter
        self._init_converter()

    def _configure_pipeline(self, enable_ocr, ocr_engine, table_structure, artifacts_path):
        """Configure PDF pipeline options"""
        pipeline_options = PdfPipelineOptions()

        # Set artifacts path if provided (for offline model storage)
        if artifacts_path:
            pipeline_options.artifacts_path = artifacts_path

        # Configure OCR if enabled
        if enable_ocr:
            pipeline_options.do_ocr = True

            # Select OCR engine
            if ocr_engine == "easyocr":
                pipeline_options.ocr_options = EasyOcrOptions(
                    force_full_page_ocr=False,  # Only OCR when needed
                    use_gpu=False  # Set to True if you have GPU
                )
            elif ocr_engine == "tesseract":
                pipeline_options.ocr_options = TesseractOcrOptions(
                    force_full_page_ocr=False
                )
            elif ocr_engine == "tesseract_cli":
                pipeline_options.ocr_options = TesseractCliOcrOptions(
                    force_full_page_ocr=False
                )
        else:
            pipeline_options.do_ocr = False

        # Configure table structure recognition
        pipeline_options.do_table_structure = table_structure
        if table_structure:
            pipeline_options.table_structure_options.do_cell_matching = True

        return pipeline_options

    def _init_converter(self):
        """Initialize the DocumentConverter with format options"""
        try:
            # Create format options for PDF with our pipeline configuration
            from docling.document_converter import PdfFormatOption

            format_options = {
                InputFormat.PDF: PdfFormatOption(
                    pipeline_options=self.pipeline_options
                )
            }

            # Initialize converter with format options
            self.converter = DocumentConverter(
                format_options=format_options
            )

            self._log_success("✓ Docling 2.44.0 converter initialized successfully")

        except Exception as e:
            self._log_error(f"Failed to initialize converter: {e}")
            # Fallback to basic converter
            self.converter = DocumentConverter()
            self._log_info("Using basic DocumentConverter without custom options")

    def convert_file(self, file_path: Path) -> bool:
        """
        Convert a single file to markdown

        Args:
            file_path: Path to the file to convert

        Returns:
            bool: True if successful, False otherwise
        """
        try:
            # Check if file exists
            if not file_path.exists():
                self._log_warning(f"File not found: {file_path}")
                self.stats["skipped"] += 1
                return False

            self._log_info(f"📄 Converting: {file_path.name}")

            # Convert the document
            result = self.converter.convert(str(file_path))

            # Create output subdirectory for this document
            doc_output_dir = self.output_dir / file_path.stem
            doc_output_dir.mkdir(exist_ok=True, parents=True)

            # Export to markdown
            markdown_content = result.document.export_to_markdown()

            # Save markdown file with metadata
            md_path = doc_output_dir / f"{file_path.stem}.md"
            with open(md_path, "w", encoding="utf-8") as f:
                # Add front matter for mkdocs
                f.write("---\n")
                f.write(f"title: {file_path.stem.replace('-', ' ').replace('_', ' ').title()}\n")
                f.write(f"source: {file_path.name}\n")
                f.write(f"format: {file_path.suffix[1:].upper()}\n")
                f.write("---\n\n")
                f.write(markdown_content)

            self._log_success(f"  ✓ Markdown saved to: {md_path}")

            # Export to JSON for additional processing if needed
            json_path = doc_output_dir / f"{file_path.stem}.json"
            doc_dict = result.document.export_to_dict()
            with open(json_path, "w", encoding="utf-8") as f:
                json.dump(doc_dict, f, indent=2, ensure_ascii=False)
            self._log_info(f"  ✓ JSON saved to: {json_path}")

            # Export tables if present
            if hasattr(result.document, 'tables') and result.document.tables:
                self._export_tables(result.document.tables, doc_output_dir, file_path.stem)

            # Handle images/figures if present
            if hasattr(result.document, 'pictures') and result.document.pictures:
                self._log_info(f"  ℹ Document contains {len(result.document.pictures)} images")
                # Images are embedded in the markdown output

            self.stats["success"] += 1
            return True

        except Exception as e:
            self._log_error(f"Failed to convert {file_path.name}: {str(e)}")
            self.stats["failed"] += 1
            return False

    def _export_tables(self, tables, output_dir: Path, doc_name: str):
        """Export tables to CSV files"""
        try:
            import pandas as pd
            tables_dir = output_dir / "tables"
            tables_dir.mkdir(exist_ok=True)

            for idx, table in enumerate(tables):
                # Export table to DataFrame
                df = table.export_to_dataframe()

                # Save as CSV
                csv_path = tables_dir / f"{doc_name}_table_{idx+1}.csv"
                df.to_csv(csv_path, index=False)

                # Also save as markdown table
                md_table_path = tables_dir / f"{doc_name}_table_{idx+1}.md"
                with open(md_table_path, "w", encoding="utf-8") as f:
                    f.write(f"# Table {idx+1}\n\n")
                    f.write(df.to_markdown(index=False))

            self._log_info(f"  ✓ Exported {len(tables)} tables to {tables_dir}")

        except ImportError:
            self._log_warning("  ⚠ Install pandas to export tables: pip install pandas")
        except Exception as e:
            self._log_warning(f"  ⚠ Could not export tables: {e}")

    def convert_directory(self, directory: Path, recursive: bool = True, pattern: str = "*") -> None:
        """
        Convert all documents in a directory

        Args:
            directory: Directory path
            recursive: Process subdirectories
            pattern: File pattern to match
        """
        # Supported formats in Docling 2.44.0
        supported_extensions = [
            '.pdf', '.docx', '.doc', '.pptx', '.ppt',
            '.xlsx', '.xls', '.html', '.htm', '.md',
            '.png', '.jpg', '.jpeg', '.tiff', '.bmp'
        ]

        # Find all matching files
        if recursive:
            files = []
            for ext in supported_extensions:
                files.extend(directory.rglob(f"*{ext}"))
                files.extend(directory.rglob(f"*{ext.upper()}"))
        else:
            files = []
            for ext in supported_extensions:
                files.extend(directory.glob(f"*{ext}"))
                files.extend(directory.glob(f"*{ext.upper()}"))

        if not files:
            self._log_warning("No supported files found in directory")
            return

        self._log_info(f"\n📚 Found {len(files)} files to convert")

        # Convert files with progress tracking
        if RICH_AVAILABLE:
            for file_path in track(files, description="Converting files..."):
                self.convert_file(file_path)
        else:
            for i, file_path in enumerate(files, 1):
                print(f"[{i}/{len(files)}]", end=" ")
                self.convert_file(file_path)

        self.print_summary()

    def convert_batch(self, file_paths: List[str]) -> None:
        """
        Convert a batch of files

        Args:
            file_paths: List of file paths to convert
        """
        valid_files = []

        for path_str in file_paths:
            path = Path(path_str)
            if path.is_file():
                valid_files.append(path)
            elif path.is_dir():
                self.convert_directory(path)
            else:
                # Try glob pattern
                matches = list(Path().glob(path_str))
                valid_files.extend(matches)

        if valid_files:
            self._log_info(f"\n📚 Converting {len(valid_files)} files...")

            if RICH_AVAILABLE:
                for file_path in track(valid_files, description="Converting..."):
                    self.convert_file(file_path)
            else:
                for i, file_path in enumerate(valid_files, 1):
                    print(f"[{i}/{len(valid_files)}]", end=" ")
                    self.convert_file(file_path)

            self.print_summary()

    def print_summary(self):
        """Print conversion summary"""
        if RICH_AVAILABLE:
            table = Table(title="\n📊 Conversion Summary")
            table.add_column("Status", style="cyan")
            table.add_column("Count", justify="right")

            table.add_row("✓ Success", str(self.stats["success"]), style="green")
            table.add_row("✗ Failed", str(self.stats["failed"]), style="red")
            table.add_row("⚠ Skipped", str(self.stats["skipped"]), style="yellow")
            table.add_row("Total", str(sum(self.stats.values())), style="bold")

            console.print(table)
        else:
            print("\n" + "="*50)
            print("📊 Conversion Summary")
            print("="*50)
            print(f"✓ Success: {self.stats['success']}")
            print(f"✗ Failed:  {self.stats['failed']}")
            print(f"⚠ Skipped: {self.stats['skipped']}")
            print(f"Total:     {sum(self.stats.values())}")
            print("="*50)

    # Logging helper methods
    def _log_info(self, message):
        if RICH_AVAILABLE:
            console.print(message)
        else:
            print(message)

    def _log_success(self, message):
        if RICH_AVAILABLE:
            console.print(f"[green]{message}[/green]")
        else:
            print(message)

    def _log_warning(self, message):
        if RICH_AVAILABLE:
            console.print(f"[yellow]{message}[/yellow]")
        else:
            print(message)

    def _log_error(self, message):
        if RICH_AVAILABLE:
            console.print(f"[red]{message}[/red]")
        else:
            print(message)


def main():
    """Main entry point"""
    import argparse

    parser = argparse.ArgumentParser(
        description='Docling 2.44.0 Document to Markdown Converter',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python convert_documents.py document.pdf
  python convert_documents.py *.pdf *.docx
  python convert_documents.py /path/to/folder --recursive
  python convert_documents.py file.pdf --ocr --ocr-engine tesseract
  python convert_documents.py scanned.pdf --ocr

Supported formats:
  Documents: PDF, DOCX, DOC, PPTX, PPT, XLSX, XLS
  Web: HTML, HTM, Markdown
  Images: PNG, JPG, JPEG, TIFF, BMP
        """
    )

    parser.add_argument('files', nargs='*', help='Files or directories to convert')
    parser.add_argument('--output', '-o', default='output', help='Output directory (default: output)')
    parser.add_argument('--recursive', '-r', action='store_true', help='Process directories recursively')
    parser.add_argument('--ocr', action='store_true', help='Enable OCR for scanned documents')
    parser.add_argument('--ocr-engine', choices=['easyocr', 'tesseract', 'tesseract_cli'],
                       default='easyocr', help='OCR engine to use (default: easyocr)')
    parser.add_argument('--no-tables', action='store_true', help='Disable table structure recognition')
    parser.add_argument('--artifacts-path', help='Path to store/load model artifacts for offline use')
    parser.add_argument('--version', action='store_true', help='Show version information')

    args = parser.parse_args()

    if args.version:
        print("Docling Document Converter")
        print("Compatible with Docling 2.44.0")
        try:
            import docling
            print(f"Docling version: {docling.__version__ if hasattr(docling, '__version__') else 'Unknown'}")
        except:
            pass
        return

    if not args.files:
        parser.print_help()
        return

    # Print header
    if RICH_AVAILABLE:
        console.print("[bold cyan]🚀 Docling 2.44.0 Document Converter[/bold cyan]\n")
    else:
        print("🚀 Docling 2.44.0 Document Converter\n")

    # Initialize converter
    converter = DoclingConverter(
        output_dir=args.output,
        enable_ocr=args.ocr,
        ocr_engine=args.ocr_engine,
        table_structure=not args.no_tables,
        artifacts_path=args.artifacts_path
    )

    # Convert files
    converter.convert_batch(args.files)


if __name__ == "__main__":
    main()
