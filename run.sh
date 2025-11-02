#!/bin/bash
# Main pipeline script - runs the complete document conversion workflow

set -e  # Exit on error

echo "📚 Document Converter Pipeline"
echo "==============================="
echo ""

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "❌ Virtual environment not found. Please run ./setup.sh first"
    exit 1
fi

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate

# Configuration
SOURCE_DIR="${1:-source_documents}"
CONVERTED_DIR="docs/converted"
CONTENT_DIR="docs/content"

echo ""
echo "Configuration:"
echo "  Source documents: $SOURCE_DIR"
echo "  Converted output: $CONVERTED_DIR"
echo "  MkDocs content:   $CONTENT_DIR"
echo ""

# Check if source directory exists and has files
if [ ! -d "$SOURCE_DIR" ]; then
    echo "❌ Source directory not found: $SOURCE_DIR"
    echo "   Please create it and add documents, or specify a different directory:"
    echo "   ./run.sh /path/to/your/documents"
    exit 1
fi

# Count files in source directory
file_count=$(find "$SOURCE_DIR" -type f \( -iname "*.pdf" -o -iname "*.docx" -o -iname "*.pptx" -o -iname "*.xlsx" \) 2>/dev/null | wc -l | tr -d ' ')

if [ "$file_count" -eq 0 ]; then
    echo "⚠️  Warning: No documents found in $SOURCE_DIR"
    echo "   Supported formats: PDF, DOCX, PPTX, XLSX"
    exit 1
fi

echo "Found $file_count document(s) to convert"
echo ""

# Step 1: Convert documents
echo "Step 1/4: Converting documents to markdown..."
echo "=============================================="
python scripts/convert_documents.py "$SOURCE_DIR" --output "$CONVERTED_DIR" --recursive

if [ $? -ne 0 ]; then
    echo "❌ Document conversion failed"
    exit 1
fi

echo ""
echo "✅ Conversion complete"
echo ""

# Step 2: Organize documents
echo "Step 2/4: Organizing documents for MkDocs..."
echo "=============================================="
python scripts/organize_docs.py --source "$CONVERTED_DIR" --dest "$CONTENT_DIR"

if [ $? -ne 0 ]; then
    echo "❌ Document organization failed"
    exit 1
fi

echo ""

# Step 3: Generate index
echo "Step 3/4: Generating document index..."
echo "======================================="
python scripts/generate_index.py --docs-dir "$CONTENT_DIR" --output docs/document_index.md

if [ $? -ne 0 ]; then
    echo "❌ Index generation failed"
    exit 1
fi

echo ""

# Step 4: Build MkDocs site
echo "Step 4/4: Building MkDocs site..."
echo "=================================="
mkdocs build

if [ $? -ne 0 ]; then
    echo "❌ MkDocs build failed"
    exit 1
fi

echo ""
echo "✅ Pipeline complete!"
echo ""
echo "Your documentation site is ready:"
echo "  • Output directory: site/"
echo "  • Preview locally:  mkdocs serve"
echo "  • Deploy to Netlify: Push to git repository with netlify.toml"
echo ""

# Ask if user wants to preview
read -p "Would you like to preview the site now? (y/n) " -n 1 -r
echo
if [[ $REPLY =~ ^[Yy]$ ]]; then
    echo ""
    echo "Starting local preview server..."
    echo "Press Ctrl+C to stop"
    echo ""
    mkdocs serve
fi
