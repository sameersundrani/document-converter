# Document Converter Pipeline

A reproducible, modular pipeline for converting documents (PDF, Word, PowerPoint, Excel) to searchable markdown and hosting them as a professional MkDocs website.

## Features

- **Multi-format Support**: Convert PDF, DOCX, PPTX, XLSX, HTML, and image files
- **Intelligent Conversion**: Powered by IBM's Docling 2.44.0 for accurate document understanding
- **Table Extraction**: Automatically extracts and exports tables to CSV and Markdown
- **OCR Support**: Optional OCR for scanned documents (EasyOCR, Tesseract)
- **Professional Website**: Material Design theme with search, dark mode, and mobile support
- **Fully Automated**: One command to convert documents and build website
- **Reproducible**: Works on any machine with Python 3.8+

## Quick Start

### 1. Setup

```bash
# Clone or download this repository
cd doc-converter-pipeline

# Run setup (creates venv, installs dependencies)
./setup.sh
# Choose installation type:
#   Option 1: Full (with OCR) - ~4GB, slower
#   Option 2: Minimal (no OCR) - ~500MB, faster (recommended)
```

**Requirements**: Python 3.10+ (Python 3.11 or 3.12 recommended)

**Note**: If you have Python 3.9, see [PYTHON_UPGRADE.md](PYTHON_UPGRADE.md) for upgrade instructions.

### 2. Add Documents

```bash
# Place your documents in the source_documents folder
cp /path/to/your/documents/*.pdf source_documents/
```

### 3. Run Pipeline

```bash
# Convert documents and build website
./run.sh
```

### 4. Preview

```bash
# Preview the website locally
mkdocs serve
# Open http://127.0.0.1:8000 in your browser
```

## Directory Structure

```
doc-converter-pipeline/
├── README.md                    # This file
├── requirements.txt             # Python dependencies
├── mkdocs.yml                   # MkDocs configuration
├── setup.sh                     # Setup script
├── run.sh                       # Main pipeline script
├── build.sh                     # Build site only
├── scripts/                     # Python scripts
│   ├── convert_documents.py     # Document converter
│   ├── organize_docs.py         # Organize for MkDocs
│   └── generate_index.py        # Generate document index
├── templates/                   # Configuration templates
│   └── mkdocs.yml               # MkDocs config template
├── docs_template/               # Documentation templates
│   └── docs/
│       ├── index.md             # Home page template
│       └── content/.pages       # Navigation config
├── config/                      # Deployment configs
│   └── netlify.toml             # Netlify deployment
├── source_documents/            # Put source documents here
├── docs/                        # MkDocs source
│   ├── index.md                 # Home page
│   ├── document_index.md        # Auto-generated index
│   ├── converted/               # Raw conversion output
│   └── content/                 # Organized markdown files
└── site/                        # Built website (generated)
```

## Usage

### Basic Usage

```bash
# Run complete pipeline (recommended)
./run.sh

# Or specify custom source directory
./run.sh /path/to/documents
```

### Individual Steps

```bash
# Activate virtual environment
source venv/bin/activate

# Step 1: Convert documents
python scripts/convert_documents.py source_documents/ -o docs/converted --recursive

# Step 2: Organize for MkDocs
python scripts/organize_docs.py --source docs/converted --dest docs/content

# Step 3: Generate index
python scripts/generate_index.py --docs-dir docs/content --output docs/document_index.md

# Step 4: Build site
mkdocs build

# Preview site
mkdocs serve
```

### Advanced Conversion Options

```bash
# Enable OCR for scanned documents
python scripts/convert_documents.py scanned.pdf --ocr

# Use different OCR engine
python scripts/convert_documents.py scanned.pdf --ocr --ocr-engine tesseract

# Convert specific files
python scripts/convert_documents.py file1.pdf file2.docx

# Convert with glob patterns
python scripts/convert_documents.py *.pdf *.docx
```

## Supported Formats

- **Documents**: PDF, DOCX, DOC, PPTX, PPT, XLSX, XLS
- **Web**: HTML, HTM, Markdown
- **Images**: PNG, JPG, JPEG, TIFF, BMP (with OCR)

## Configuration

### Customize Website Appearance

Edit `mkdocs.yml`:

```yaml
site_name: Your Site Name
theme:
  palette:
    - scheme: default
      primary: blue  # Change color
      accent: blue
```

### Customize Home Page

Edit `docs/index.md` to change the welcome message and navigation.

### Add Custom CSS/JavaScript

1. Create files in `docs/stylesheets/` and `docs/javascripts/`
2. Reference them in `mkdocs.yml`:

```yaml
extra_css:
  - stylesheets/extra.css
extra_javascript:
  - javascripts/extra.js
```

## Deployment

### Deploy to Netlify

1. Push your repository to GitHub
2. Connect to Netlify
3. Netlify will automatically use `config/netlify.toml`
4. Build command: `mkdocs build`
5. Publish directory: `site`

Or deploy from command line:

```bash
# Install Netlify CLI
npm install -g netlify-cli

# Deploy
netlify deploy --prod
```

### Deploy to GitHub Pages

```bash
# Build and deploy to GitHub Pages
mkdocs gh-deploy
```

### Deploy to Other Platforms

The `site/` directory contains a static website that can be hosted anywhere:
- AWS S3 + CloudFront
- Vercel
- Google Cloud Storage
- Any static hosting service

## Dependencies

### Core Dependencies
- **docling** (2.44.0) - Document conversion
- **mkdocs** (1.6.1) - Static site generator
- **mkdocs-material** (9.6.17) - Material theme
- **pandas** (2.3.1) - Table processing

### Optional Dependencies
- **easyocr** (1.7.2) - OCR support
- **torch** (2.8.0) - ML models
- **transformers** (4.55.2) - Document understanding

See `requirements.txt` for complete list.

### Minimal Installation (without OCR)

To reduce installation size, comment out OCR dependencies in `requirements.txt`:
```
# easyocr==1.7.2
# torch==2.8.0
# transformers==4.55.2
# opencv-python-headless==4.12.0.88
```

Then run `pip install -r requirements.txt`

## Troubleshooting

### Python Version Issues

**Problem**: "Python 3.9+ is required" or "Could not find a version"

**Solution**:
1. Check Python version: `python3 --version` (must be 3.9+)
2. Upgrade if needed (see [TROUBLESHOOTING.md](TROUBLESHOOTING.md))
3. Try minimal installation (option 2 during setup)

### Installation Issues

**Problem**: Installation hangs or fails

**Solution**:
```bash
# Remove old venv and try minimal installation
rm -rf venv/
./setup.sh  # Choose option 2 (Minimal)
```

### Common Issues

- **Virtual environment not found**: Run `./setup.sh`
- **No documents found**: Check `source_documents/` has files
- **Conversion fails**: Check document not password-protected
- **Build fails**: Ensure markdown files in `docs/content/`
- **Out of memory**: Use minimal installation

**For detailed troubleshooting**, see [TROUBLESHOOTING.md](TROUBLESHOOTING.md)

## Technical Details

### Conversion Process

1. **Document Analysis**: Docling analyzes document structure
2. **Content Extraction**: Text, tables, images extracted
3. **Markdown Generation**: Content converted to markdown with frontmatter
4. **Table Export**: Tables saved as CSV and markdown
5. **Metadata**: JSON export for programmatic access

### Output Format

Each document generates:
```
docs/converted/
└── Document_Name/
    ├── Document_Name.md      # Markdown with frontmatter
    ├── Document_Name.json    # Full document model
    └── tables/               # Extracted tables (if any)
        ├── table_1.csv
        ├── table_1.md
        ├── table_2.csv
        └── table_2.md
```

### Frontmatter Format

```yaml
---
title: Document Title
source: original_filename.pdf
format: PDF
---
```

## Contributing

To use this pipeline for your own projects:

1. Fork or copy this repository
2. Run `./setup.sh` to initialize
3. Customize `mkdocs.yml` and templates
4. Add your documents and run `./run.sh`

## License

This pipeline uses open-source components:
- Docling: Apache 2.0
- MkDocs: BSD
- Material for MkDocs: MIT

## Support

For issues with:
- **Document conversion**: Check [Docling documentation](https://github.com/DS4SD/docling)
- **Website building**: Check [MkDocs documentation](https://www.mkdocs.org/)
- **Theme customization**: Check [Material for MkDocs](https://squidfunk.github.io/mkdocs-material/)

## Credits

Built with:
- [Docling](https://github.com/DS4SD/docling) by IBM Research
- [MkDocs](https://www.mkdocs.org/)
- [Material for MkDocs](https://squidfunk.github.io/mkdocs-material/)
