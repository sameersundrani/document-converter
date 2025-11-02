# Usage Guide

Detailed guide for using the Document Converter Pipeline.

## Table of Contents

1. [First Time Setup](#first-time-setup)
2. [Basic Workflow](#basic-workflow)
3. [Advanced Usage](#advanced-usage)
4. [Customization](#customization)
5. [Examples](#examples)
6. [Tips & Best Practices](#tips--best-practices)

---

## First Time Setup

### Prerequisites

- Python 3.8 or higher
- 4GB+ RAM (8GB+ recommended if using OCR)
- macOS, Linux, or Windows (with WSL)

### Installation

```bash
# Navigate to the project directory
cd doc-converter-pipeline

# Run setup script
./setup.sh

# This will:
# - Create Python virtual environment
# - Install all dependencies
# - Set up directory structure
# - Copy template files
```

**Setup Time**: 5-15 minutes depending on internet speed (downloads ~2GB for full installation)

---

## Basic Workflow

### Standard Process

```bash
# 1. Activate virtual environment
source venv/bin/activate

# 2. Add documents to source folder
# Place your PDF, DOCX, PPTX, XLSX files in source_documents/

# 3. Run the complete pipeline
./run.sh

# 4. Preview the website
mkdocs serve
# Open http://127.0.0.1:8000 in your browser
```

### What Happens During `./run.sh`

1. **Document Conversion** (Step 1/4)
   - Converts all documents in `source_documents/` to markdown
   - Extracts tables to CSV and markdown
   - Saves output to `docs/converted/`

2. **Organization** (Step 2/4)
   - Flattens nested directory structure
   - Copies files to `docs/content/`
   - Organizes tables

3. **Index Generation** (Step 3/4)
   - Scans all converted documents
   - Creates searchable index at `docs/document_index.md`

4. **Website Build** (Step 4/4)
   - Builds static website with MkDocs
   - Outputs to `site/` directory

---

## Advanced Usage

### Converting Specific Documents

```bash
# Single file
python scripts/convert_documents.py document.pdf

# Multiple files
python scripts/convert_documents.py file1.pdf file2.docx file3.pptx

# Using wildcards
python scripts/convert_documents.py *.pdf

# Specific directory
python scripts/convert_documents.py /path/to/documents --recursive
```

### OCR for Scanned Documents

```bash
# Enable OCR with default engine (EasyOCR)
python scripts/convert_documents.py scanned.pdf --ocr

# Use Tesseract instead
python scripts/convert_documents.py scanned.pdf --ocr --ocr-engine tesseract

# Use Tesseract CLI
python scripts/convert_documents.py scanned.pdf --ocr --ocr-engine tesseract_cli
```

**Note**: OCR is slower and requires more memory. Use only when needed.

### Custom Output Directories

```bash
# Convert to custom output directory
python scripts/convert_documents.py source_documents/ -o my_output

# Organize from custom locations
python scripts/organize_docs.py --source my_output --dest docs/content

# Generate index for custom location
python scripts/generate_index.py --docs-dir docs/content --output docs/document_index.md
```

### Incremental Updates

If you add new documents after initial conversion:

```bash
# Convert only new documents
python scripts/convert_documents.py new_document.pdf -o docs/converted

# Re-organize (will add new files)
python scripts/organize_docs.py

# Regenerate index (will include new files)
python scripts/generate_index.py

# Rebuild site
mkdocs build
```

---

## Customization

### Website Branding

Edit `mkdocs.yml`:

```yaml
site_name: My Company Documentation
site_description: Internal knowledge base

theme:
  palette:
    - scheme: default
      primary: blue      # Corporate color
      accent: amber
```

Available colors: red, pink, purple, deep purple, indigo, blue, light blue, cyan, teal, green, light green, lime, yellow, amber, orange, deep orange

### Custom Home Page

Edit `docs/index.md`:

```markdown
# Welcome to Our Documentation

Add your custom welcome message here.

## Quick Links

- [Important Policy](content/Policy.md)
- [Procedures](content/Procedures.md)

## Contact

For questions, email: docs@company.com
```

### Navigation Structure

Edit `mkdocs.yml` nav section:

```yaml
nav:
  - Home: index.md
  - All Documents: document_index.md
  - Important:
    - Policy: content/Policy.md
    - Guidelines: content/Guidelines.md
  - Reference:
    - Forms: content/Forms.md
```

### Custom Styling

Create `docs/stylesheets/extra.css`:

```css
/* Custom styles */
.md-header {
    background-color: #1a237e !important;
}

/* Add company logo */
.md-logo img {
    content: url('../images/logo.png');
}
```

Reference in `mkdocs.yml`:

```yaml
extra_css:
  - stylesheets/extra.css
```

---

## Examples

### Example 1: Company Policy Documents

```bash
# Setup
./setup.sh

# Add policy documents
cp ~/policies/*.pdf source_documents/

# Customize site
nano mkdocs.yml  # Change site_name to "Company Policies"
nano docs/index.md  # Add welcome message

# Run pipeline
./run.sh

# Deploy
mkdocs gh-deploy  # Deploy to GitHub Pages
```

### Example 2: Research Papers

```bash
# Setup with minimal dependencies (no OCR)
# Edit requirements.txt and comment out OCR dependencies
./setup.sh

# Add papers
cp ~/research/*.pdf source_documents/

# Convert
./run.sh

# Customize theme for academic look
# Edit mkdocs.yml: primary: indigo, accent: blue
mkdocs build
```

### Example 3: Technical Manuals

```bash
# Setup with OCR (for scanned manuals)
./setup.sh

# Convert with OCR
python scripts/convert_documents.py manuals/ -o docs/converted --ocr --recursive

# Organize and build
python scripts/organize_docs.py
python scripts/generate_index.py
mkdocs build
```

### Example 4: Regular Updates

```bash
# First time
./run.sh

# Weekly: Add new documents and rebuild
cp ~/new_docs/*.pdf source_documents/
./run.sh

# Or just rebuild if you edited docs
./build.sh
```

---

## Tips & Best Practices

### Performance

1. **Disable OCR if not needed** - Scanned documents only
2. **Use SSD** - Faster file operations
3. **Close other applications** - More RAM for conversion
4. **Batch process** - Convert all documents at once

### Quality

1. **Source Quality** - Better source = better output
2. **Password Protection** - Remove before conversion
3. **Table-heavy Documents** - Check CSV exports
4. **Large Images** - May slow down conversion

### Organization

1. **Descriptive Filenames** - Used in navigation
2. **Consistent Naming** - Easier to find documents
3. **Group by Topic** - Create subdirectories
4. **Regular Backups** - Backup `docs/` directory

### Deployment

1. **Test Locally First** - Use `mkdocs serve`
2. **Check Links** - All links working?
3. **Mobile Test** - Check on phone/tablet
4. **Search Test** - Verify search works

### Version Control

Add to `.gitignore`:
```
venv/
site/
docs/converted/
__pycache__/
*.pyc
```

Keep in git:
```
scripts/
templates/
docs_template/
requirements.txt
mkdocs.yml
docs/content/
docs/index.md
```

### Troubleshooting

**Problem**: Conversion is slow
- **Solution**: Disable OCR if not needed, close other apps

**Problem**: Tables look wrong
- **Solution**: Check CSV exports in `content/*_tables/`

**Problem**: Search not working
- **Solution**: Rebuild with `mkdocs build --clean`

**Problem**: Images not showing
- **Solution**: Images are embedded in markdown, check source quality

**Problem**: Out of memory
- **Solution**: Install without OCR dependencies, or upgrade RAM

### Performance Benchmarks

On a typical laptop (8GB RAM, SSD):
- Small PDF (10 pages): ~5-10 seconds
- Large PDF (100 pages): ~30-60 seconds
- DOCX file: ~5-15 seconds
- With OCR: 2-5x slower
- Batch (100 files): ~10-30 minutes

---

## Command Reference

### Scripts

```bash
# Setup
./setup.sh                          # Initial setup

# Pipeline
./run.sh                            # Full pipeline
./run.sh /custom/path              # Custom source dir
./build.sh                         # Rebuild site only

# Individual steps
python scripts/convert_documents.py [options] files...
python scripts/organize_docs.py [options]
python scripts/generate_index.py [options]
```

### MkDocs Commands

```bash
mkdocs build              # Build site
mkdocs build --clean      # Clean build
mkdocs serve              # Preview (http://127.0.0.1:8000)
mkdocs serve -a 0.0.0.0:8000  # Allow network access
mkdocs gh-deploy          # Deploy to GitHub Pages
```

### Virtual Environment

```bash
source venv/bin/activate  # Activate (Mac/Linux)
venv\Scripts\activate     # Activate (Windows)
deactivate                # Deactivate
```

---

## Next Steps

1. ✅ Setup complete
2. ✅ Documents converted
3. ✅ Website built
4. 🎯 **Deploy your site**
   - [GitHub Pages](#deployment)
   - [Netlify](../config/netlify.toml)
   - Other platforms

5. 🎯 **Customize**
   - Branding
   - Navigation
   - Styling

6. 🎯 **Maintain**
   - Add new documents
   - Update existing
   - Regular rebuilds

---

**Happy documenting!** 📚
