#!/usr/bin/env python3
"""
Generate a searchable index of all converted documents
Creates a document_index.md file with links to all documents
"""
from pathlib import Path
import argparse
import yaml


def extract_title_from_frontmatter(md_file: Path) -> str:
    """
    Extract title from YAML frontmatter in markdown file

    Args:
        md_file: Path to markdown file

    Returns:
        str: Document title
    """
    try:
        with open(md_file, 'r', encoding='utf-8') as f:
            lines = f.readlines()

            # Default title from filename
            title = md_file.stem.replace('_', ' ').replace('-', ' ').title()

            # Try to extract title from frontmatter
            if lines and lines[0].strip() == '---':
                for line in lines[1:]:
                    if line.strip() == '---':
                        break
                    if line.startswith('title:'):
                        title = line.replace('title:', '').strip()
                        # Remove quotes if present
                        title = title.strip('"\'')
                        break

            return title
    except Exception as e:
        # Fallback to filename
        return md_file.stem.replace('_', ' ').replace('-', ' ').title()


def generate_index(docs_dir: Path, output_file: Path, content_subdir: str = "content", verbose: bool = True):
    """
    Generate document index

    Args:
        docs_dir: Directory containing markdown files
        output_file: Output path for document_index.md
        content_subdir: Subdirectory name for document links
        verbose: Print progress messages
    """
    # Find all markdown files
    md_files = sorted(docs_dir.glob("*.md"))

    if not md_files:
        if verbose:
            print(f"⚠ Warning: No markdown files found in {docs_dir}")
        return 0

    # Create an index with all documents
    index_content = ["# 📚 Document Index\n\n"]
    index_content.append(f"Total documents: {len(md_files)}\n\n")
    index_content.append("## Documents by Name\n\n")

    for md_file in md_files:
        title = extract_title_from_frontmatter(md_file)

        # Add to index with link
        index_content.append(f"- [{title}]({content_subdir}/{md_file.name})\n")

        if verbose:
            print(f"✓ Indexed: {title}")

    # Write the index
    output_file.parent.mkdir(exist_ok=True, parents=True)
    with open(output_file, "w", encoding='utf-8') as f:
        f.writelines(index_content)

    if verbose:
        print(f"\n✅ Generated document index at {output_file}")
        print(f"   Total documents: {len(md_files)}")

    return len(md_files)


def main():
    parser = argparse.ArgumentParser(
        description='Generate searchable document index for MkDocs',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python generate_index.py
  python generate_index.py --docs-dir docs/content --output docs/document_index.md
  python generate_index.py --quiet
        """
    )

    parser.add_argument('--docs-dir', '-d', default='docs/content',
                       help='Directory containing markdown documents (default: docs/content)')
    parser.add_argument('--output', '-o', default='docs/document_index.md',
                       help='Output file path (default: docs/document_index.md)')
    parser.add_argument('--content-subdir', default='content',
                       help='Subdirectory name in links (default: content)')
    parser.add_argument('--quiet', '-q', action='store_true',
                       help='Suppress progress messages')

    args = parser.parse_args()

    docs_path = Path(args.docs_dir)
    output_path = Path(args.output)

    # Validate docs directory exists
    if not docs_path.exists():
        print(f"❌ Error: Docs directory not found: {docs_path}")
        print(f"   Please ensure you've run organize_docs.py first")
        return 1

    # Generate index
    try:
        count = generate_index(docs_path, output_path, args.content_subdir, verbose=not args.quiet)
        return 0 if count > 0 else 1
    except Exception as e:
        print(f"❌ Error generating index: {e}")
        return 1


if __name__ == "__main__":
    exit(main())
