# Quick Start Guide

Get up and running in 5 minutes.

## Prerequisites

- Python 3.8+
- Terminal/Command Line
- Internet connection (for initial setup)

## 5-Minute Setup

### Step 1: Setup (2 minutes)

```bash
cd doc-converter-pipeline
./setup.sh
```

Wait for dependencies to install. This downloads ~2GB of packages.

### Step 2: Add Documents (1 minute)

```bash
# Copy your documents to source_documents folder
cp /path/to/your/*.pdf source_documents/
```

Supported: PDF, DOCX, PPTX, XLSX

### Step 3: Run Pipeline (2 minutes)

```bash
./run.sh
```

This will:
- Convert all documents to markdown
- Generate searchable index
- Build website

### Step 4: Preview

```bash
mkdocs serve
```

Open http://127.0.0.1:8000 in your browser.

## What You Get

✅ Searchable documentation website
✅ Mobile-friendly design
✅ Dark mode support
✅ Extracted tables (CSV + Markdown)
✅ Full-text search
✅ Professional Material Design theme

## Customization (Optional)

### Change Site Name

Edit `mkdocs.yml`:
```yaml
site_name: Your Site Name Here
```

### Change Colors

Edit `mkdocs.yml`:
```yaml
theme:
  palette:
    - scheme: default
      primary: blue  # Try: red, green, indigo, purple
```

### Update Home Page

Edit `docs/index.md` with your welcome message.

## Deployment

### Option 1: Netlify (Easiest)

1. Push to GitHub
2. Connect GitHub repo to Netlify
3. Done! Auto-deploys on git push

### Option 2: GitHub Pages

```bash
mkdocs gh-deploy
```

### Option 3: Manual

Copy `site/` folder to any web server.

## Common Commands

```bash
# Rebuild site after changes
./build.sh

# Preview changes
mkdocs serve

# Add more documents
cp new_docs/*.pdf source_documents/
./run.sh
```

## Troubleshooting

**Error: Virtual environment not found**
```bash
./setup.sh
```

**Error: No documents found**
- Check files are in `source_documents/`
- Verify file formats (PDF, DOCX, PPTX, XLSX)

**Conversion is slow**
- Normal for large files
- Add `--ocr` only if scanned documents

## Next Steps

📖 Read [USAGE.md](USAGE.md) for detailed documentation
🎨 Customize your site appearance
🚀 Deploy to production

## Support

- Docling Issues: https://github.com/DS4SD/docling/issues
- MkDocs Docs: https://www.mkdocs.org
- Material Theme: https://squidfunk.github.io/mkdocs-material/

---

**You're all set! Happy documenting!** 📚
