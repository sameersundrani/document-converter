#!/bin/bash
# Build script - only builds the MkDocs site from existing content
# Use this when you've already converted documents and just want to rebuild the site

set -e  # Exit on error

echo "🔨 Building MkDocs site..."
echo "=========================="
echo ""

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "❌ Virtual environment not found. Please run ./setup.sh first"
    exit 1
fi

# Activate virtual environment
source venv/bin/activate

# Check if docs directory exists
if [ ! -d "docs/content" ]; then
    echo "❌ Content directory not found: docs/content"
    echo "   Please run ./run.sh first to convert and organize documents"
    exit 1
fi

# Count markdown files
md_count=$(find docs/content -name "*.md" -type f 2>/dev/null | wc -l | tr -d ' ')

if [ "$md_count" -eq 0 ]; then
    echo "⚠️  Warning: No markdown files found in docs/content"
    echo "   Please run ./run.sh first to convert documents"
    exit 1
fi

echo "Building site with $md_count document(s)..."
echo ""

# Build the site
mkdocs build --clean

if [ $? -eq 0 ]; then
    echo ""
    echo "✅ Build complete!"
    echo ""
    echo "  Output: site/"
    echo "  Preview: mkdocs serve"
    echo ""
else
    echo ""
    echo "❌ Build failed"
    exit 1
fi
