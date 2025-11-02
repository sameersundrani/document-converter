# Document Converter Pipeline v1.0

**Production-ready pipeline for converting documents to searchable MkDocs websites**

📦 **GitHub Repository**: https://github.com/sameersundrani/document-converter

---

## 🎯 Quick Start (5 Minutes)

```bash
# 0. Clone the repository (first time only)
git clone https://github.com/sameersundrani/document-converter.git
cd document-converter

# 1. Run interactive setup
./setup.sh

# The setup will ask you:
#   - Site name (e.g., "My Documentation")
#   - Color theme (6 professional options)
#   - Chatbot integration (optional)
#   - Installation type (minimal recommended)

# 2. Add your documents
cp /path/to/your/*.pdf source_documents/

# 3. Run the pipeline
./run.sh

# 4. Preview
mkdocs serve
# Open http://127.0.0.1:8000
```

**That's it!** Your documents are now a searchable website.

---

## ✨ New Features in v1.0

### 1. **Interactive Setup**
- Custom site naming
- 6 professional color themes
- Optional Flowise chatbot integration
- Guided installation process

### 2. **Chatbot Integration**
- Optional Flowise chatbot for document Q&A
- Customizable branding and colors
- Netlify-ready deployment configuration

### 3. **Smart Python Detection**
- Automatically finds Python 3.10+ on your system
- Falls back to `python3.11` if default is too old
- Clear upgrade instructions if needed

### 4. **Polished User Experience**
- Beautiful setup interface
- Progress indicators
- Configuration summary
- Helpful error messages

---

## 📋 Requirements

- **Python 3.10+** (3.11 or 3.12 recommended)
- **4GB+ RAM** (for full installation with OCR)
- **500MB+ disk space** (minimal installation)

**Don't have Python 3.10+?** See [PYTHON_UPGRADE.md](PYTHON_UPGRADE.md)

---

## 🎨 Customization Features

### Site Name & Description
During setup, you'll be asked:
- Site name (shown in browser tab and header)
- Site description (for SEO)

### Color Themes
Choose from 6 professional themes:
1. **Professional Blue** (indigo) - Default, clean, corporate
2. **Corporate Red** - Bold, attention-grabbing
3. **Modern Purple** - Creative, distinctive
4. **Fresh Green** (teal) - Calm, natural
5. **Elegant Gray** - Minimal, sophisticated
6. **Energetic Orange** - Warm, friendly

### Flowise Chatbot (Optional)
If you have a Flowise server:
- Enable intelligent document search
- Customize branding and colors
- Automatically matches your site theme

---

## 📁 What's Included

```
document-converter-v1.0/
├── setup.sh                 # ⭐ Interactive setup script
├── run.sh                   # Run complete pipeline
├── build.sh                 # Rebuild site only
├── scripts/                 # Conversion scripts
│   ├── convert_documents.py
│   ├── organize_docs.py
│   └── generate_index.py
├── requirements.txt         # Full installation (with OCR)
├── requirements-minimal.txt # Minimal (recommended)
├── config/
│   └── netlify.toml         # Netlify deployment
├── docs_template/           # Template files
├── examples/                # Example files
└── Documentation/           # 7 comprehensive guides
    ├── README.md
    ├── QUICKSTART.md
    ├── USAGE.md
    ├── TROUBLESHOOTING.md
    ├── PYTHON_UPGRADE.md
    ├── PROJECT_STRUCTURE.md
    └── CHECKLIST.md
```

---

## 🚀 Deployment

### Option 1: Netlify (Recommended)

1. **Push to GitHub:**
   ```bash
   git init
   git add .
   git commit -m "Initial commit"
   git push origin main
   ```

2. **Connect to Netlify:**
   - Go to Netlify
   - Connect your GitHub repository
   - Build command: `mkdocs build`
   - Publish directory: `site`
   - If using chatbot, copy `config/netlify.toml` to root

3. **Done!** Auto-deploys on git push

### Option 2: GitHub Pages

```bash
mkdocs gh-deploy
```

### Option 3: Manual

Upload the `site/` folder to any web server.

---

## 🤖 Chatbot Integration

### Setting Up Flowise

1. **Have a Flowise server running**
2. **Create a chatflow** for document Q&A
3. **During setup, enter:**
   - Chatflow ID (from Flowise)
   - API Host URL (your Flowise server)

The chatbot will:
- Match your site's color theme
- Appear in bottom-right corner
- Search through your documents
- Provide intelligent answers

### Netlify Configuration

If using chatbot with Netlify:
```bash
# Copy netlify config to root
cp config/netlify.toml .
```

This sets up the API proxy for your Flowise server.

---

## 📖 Documentation

- **[QUICKSTART.md](QUICKSTART.md)** - 5-minute guide
- **[USAGE.md](USAGE.md)** - Detailed usage instructions
- **[TROUBLESHOOTING.md](TROUBLESHOOTING.md)** - Common issues & solutions
- **[PYTHON_UPGRADE.md](PYTHON_UPGRADE.md)** - Upgrade Python guide
- **[PROJECT_STRUCTURE.md](PROJECT_STRUCTURE.md)** - Directory reference
- **[CHECKLIST.md](CHECKLIST.md)** - Setup verification

---

## 🎓 Example Workflow

### For Corporate Documentation

```bash
./setup.sh
# Site name: "Acme Corp Documentation"
# Theme: Professional Blue
# Chatbot: No

cp ~/company_docs/*.pdf source_documents/
./run.sh
mkdocs gh-deploy
```

### For Medical Documentation (with Chatbot)

```bash
./setup.sh
# Site name: "Hospital Medicine Guidelines"
# Theme: Corporate Red
# Chatbot: Yes
# Chatflow ID: abc-123-xyz
# API Host: http://your-flowise.com:3000

cp ~/medical_docs/*.pdf source_documents/
./run.sh
mkdocs serve  # Test locally
# Then deploy to Netlify
```

### For Research Papers

```bash
./setup.sh
# Site name: "Research Paper Library"
# Theme: Modern Purple
# Chatbot: No
# Installation: Minimal

cp ~/papers/*.pdf source_documents/
./run.sh
```

---

## 🛠️ Supported Formats

- **Documents**: PDF, DOCX, DOC, PPTX, PPT, XLSX, XLS
- **Web**: HTML, HTM, Markdown
- **Images**: PNG, JPG, JPEG, TIFF, BMP (with OCR)

---

## 💡 Tips

1. **File Names Matter** - Used for navigation
2. **Test Locally First** - Always run `mkdocs serve` before deploying
3. **Use Minimal Installation** - Unless you need OCR for scanned documents
4. **Backup Your Config** - Save your custom `mkdocs.yml`
5. **Update Regularly** - Keep dependencies current

---

## 🆘 Need Help?

1. **Check** [TROUBLESHOOTING.md](TROUBLESHOOTING.md)
2. **Review** error messages carefully
3. **Verify** Python 3.10+ is installed
4. **Try** minimal installation first
5. **Test** with a single document

---

## 📊 Performance

| Document Type | Typical Time | With OCR |
|---------------|--------------|----------|
| Small PDF (10 pages) | 5-10 sec | 15-30 sec |
| Large PDF (100 pages) | 30-60 sec | 2-5 min |
| DOCX | 5-15 sec | N/A |
| Batch (100 files) | 10-30 min | 30-90 min |

---

## 🎉 What's New in v1.0

- ✅ Interactive setup wizard
- ✅ Custom site naming
- ✅ 6 professional color themes
- ✅ Flowise chatbot integration
- ✅ Smart Python version detection
- ✅ Improved error handling
- ✅ Better documentation
- ✅ Netlify deployment ready

---

## 📝 License

This pipeline uses open-source components:
- Docling: Apache 2.0
- MkDocs: BSD
- Material for MkDocs: MIT

---

## 🙏 Credits

Built with:
- [Docling](https://github.com/DS4SD/docling) by IBM Research
- [MkDocs](https://www.mkdocs.org/)
- [Material for MkDocs](https://squidfunk.github.io/mkdocs-material/)
- [Flowise](https://flowiseai.com/) for chatbot integration

---

**Ready to get started?** Run `./setup.sh` now! 🚀
