#!/usr/bin/env python3
"""
Organize converted documents for MkDocs
Flattens the nested directory structure created by convert_documents.py
"""
import os
import shutil
from pathlib import Path
import argparse


def organize_documents(source_dir: Path, dest_dir: Path, verbose: bool = True):
    """
    Organize converted documents from nested to flat structure

    Args:
        source_dir: Source directory with nested document folders
        dest_dir: Destination directory for flat structure
        verbose: Print progress messages
    """
    # Create destination directory
    dest_dir.mkdir(exist_ok=True, parents=True)

    copied_count = 0

    # Move all .md files to a flatter structure
    for doc_folder in source_dir.iterdir():
        if doc_folder.is_dir():
            # Find the .md file
            md_files = list(doc_folder.glob("*.md"))
            if md_files:
                md_file = md_files[0]
                # Copy to destination with clean name
                dest_file = dest_dir / f"{doc_folder.name}.md"
                shutil.copy2(md_file, dest_file)

                if verbose:
                    print(f"✓ Copied {doc_folder.name}.md")

                copied_count += 1

                # Copy tables if they exist
                tables_dir = doc_folder / "tables"
                if tables_dir.exists():
                    dest_tables = dest_dir / f"{doc_folder.name}_tables"
                    shutil.copytree(tables_dir, dest_tables, dirs_exist_ok=True)

                    if verbose:
                        table_count = len(list(tables_dir.glob("*.csv")))
                        print(f"  → Copied {table_count} tables to {doc_folder.name}_tables/")

    if verbose:
        print(f"\n✅ Organized {copied_count} documents")

    return copied_count


def main():
    parser = argparse.ArgumentParser(
        description='Organize converted documents for MkDocs',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python organize_docs.py
  python organize_docs.py --source output --dest docs/content
  python organize_docs.py --quiet
        """
    )

    parser.add_argument('--source', '-s', default='docs/converted',
                       help='Source directory with nested documents (default: docs/converted)')
    parser.add_argument('--dest', '-d', default='docs/content',
                       help='Destination directory for flat structure (default: docs/content)')
    parser.add_argument('--quiet', '-q', action='store_true',
                       help='Suppress progress messages')

    args = parser.parse_args()

    source_path = Path(args.source)
    dest_path = Path(args.dest)

    # Validate source directory exists
    if not source_path.exists():
        print(f"❌ Error: Source directory not found: {source_path}")
        print(f"   Please ensure you've run convert_documents.py first")
        return 1

    # Organize documents
    try:
        organize_documents(source_path, dest_path, verbose=not args.quiet)
        return 0
    except Exception as e:
        print(f"❌ Error organizing documents: {e}")
        return 1


if __name__ == "__main__":
    exit(main())
