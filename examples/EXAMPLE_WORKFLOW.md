# Example Workflow

This guide shows you exactly what to expect when running the pipeline.

## Step-by-Step Walkthrough

### 1. Run Setup

```bash
./setup.sh
```

**You'll see:**
```
╔═══════════════════════════════════════════════════════════════╗
║                                                               ║
║          📚 Document Converter Pipeline Setup                ║
║                     Version 1.0                               ║
║                                                               ║
╚═══════════════════════════════════════════════════════════════╝

Step 1/5: Checking Python version...
Found: Python 3.11.0
✓ Python 3.11.0 is compatible

Step 2/5: Site Customization
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

What would you like to name your documentation site?
Site name (default: 'Document Library'):
```

**Enter:** `My Company Docs`

**Then:**
```
✓ Site name: My Company Docs

Enter a brief description (optional):
Description (default: 'Automatically converted documents'):
```

**Enter:** `Internal company documentation and policies`

**Then:**
```
✓ Description: Internal company documentation and policies

Choose a color theme for your site:
  1) Professional Blue (indigo)
  2) Corporate Red
  3) Modern Purple (deep purple)
  4) Fresh Green (teal)
  5) Elegant Gray (blue grey)
  6) Energetic Orange

Enter choice (1-6) [default: 1]:
```

**Enter:** `1` (or press Enter for default)

**Then:**
```
✓ Theme: Professional Blue

Step 3/5: Chatbot Configuration (Optional)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Would you like to integrate a Flowise chatbot?
(This requires a Flowise server and chatflow ID)
Enable chatbot? (y/n) [default: n]:
```

**Enter:** `n` (unless you have Flowise setup)

**Then:**
```
✓ Chatbot will be disabled

Step 4/5: Installation Type
━━━━━━━━━━━━━━━━━━━━━━━━━━

Choose installation type:
  1) Full installation (with OCR support) - ~4GB, slower install
  2) Minimal installation (no OCR) - ~500MB, faster install ⭐

Enter choice (1 or 2) [default: 2]:
```

**Enter:** `2` (recommended)

**Then:**
```
✓ Selected: Minimal installation (OCR disabled)

Step 5/5: Installing Dependencies
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Creating Python virtual environment...
Activating virtual environment...
Upgrading pip...
Installing Python dependencies from requirements-minimal.txt...
This should take 2-5 minutes...
[Installation progress...]
```

**After 2-5 minutes:**
```
╔═══════════════════════════════════════════════════════════════╗
║                                                               ║
║                  ✅ Setup Complete!                           ║
║                                                               ║
╚═══════════════════════════════════════════════════════════════╝

Configuration Summary:
━━━━━━━━━━━━━━━━━━━━━
  Site Name: My Company Docs
  Theme: Professional Blue
  Chatbot: Disabled
  Installation: Minimal

Next steps:
  1. Activate the virtual environment:
     source venv/bin/activate

  2. Place source documents in: source_documents/

  3. Run the pipeline:
     ./run.sh

  4. Preview the site:
     mkdocs serve
     Open http://127.0.0.1:8000
```

---

### 2. Add Documents

```bash
# Copy your documents
cp ~/Documents/policy*.pdf source_documents/
cp ~/Documents/procedures*.docx source_documents/

# Check what you have
ls source_documents/
```

**Output:**
```
policy-2024.pdf
policy-2023.pdf
procedures-hr.docx
procedures-it.docx
```

---

### 3. Run the Pipeline

```bash
# Activate venv (if not already)
source venv/bin/activate

# Run pipeline
./run.sh
```

**You'll see:**
```
📚 Document Converter Pipeline
===============================

Activating virtual environment...

Configuration:
  Source documents: source_documents
  Converted output: docs/converted
  MkDocs content:   docs/content

Found 4 document(s) to convert

Step 1/4: Converting documents to markdown...
==============================================
🚀 Docling 2.60.0 Document Converter

✓ Docling converter initialized successfully

📚 Converting 4 files...
📄 Converting: policy-2024.pdf
  ✓ Markdown saved to: docs/converted/policy-2024/policy-2024.md
  ✓ JSON saved to: docs/converted/policy-2024/policy-2024.json
📄 Converting: policy-2023.pdf
  ✓ Markdown saved to: docs/converted/policy-2023/policy-2023.md
  ✓ JSON saved to: docs/converted/policy-2023/policy-2023.json
📄 Converting: procedures-hr.docx
  ✓ Markdown saved to: docs/converted/procedures-hr/procedures-hr.md
  ✓ JSON saved to: docs/converted/procedures-hr/procedures-hr.json
  ✓ Exported 2 tables to docs/converted/procedures-hr/tables
📄 Converting: procedures-it.docx
  ✓ Markdown saved to: docs/converted/procedures-it/procedures-it.md
  ✓ JSON saved to: docs/converted/procedures-it/procedures-it.json

📊 Conversion Summary
══════════════════════
✓ Success: 4
✗ Failed:  0
⚠ Skipped: 0
Total:     4

✅ Conversion complete

Step 2/4: Organizing documents for MkDocs...
==============================================
✓ Copied policy-2024.md
✓ Copied policy-2023.md
✓ Copied procedures-hr.md
  → Copied 2 tables to procedures-hr_tables/
✓ Copied procedures-it.md

✅ Organized 4 documents

Step 3/4: Generating document index...
=======================================
✓ Indexed: Policy 2024
✓ Indexed: Policy 2023
✓ Indexed: Procedures Hr
✓ Indexed: Procedures It

✅ Generated document index at docs/document_index.md
   Total documents: 4

Step 4/4: Building MkDocs site...
==================================
INFO     -  Cleaning site directory
INFO     -  Building documentation to directory: site
INFO     -  Documentation built in 0.42 seconds

✅ Pipeline complete!

Your documentation site is ready:
  • Output directory: site/
  • Preview locally:  mkdocs serve
  • Deploy to Netlify: Push to git repository with netlify.toml

Would you like to preview the site now? (y/n)
```

**Enter:** `y`

**Then:**
```
Starting local preview server...
Press Ctrl+C to stop

INFO     -  Building documentation...
INFO     -  Cleaning site directory
INFO     -  Documentation built in 0.38 seconds
INFO     -  [10:45:32] Watching paths for changes: 'docs', 'mkdocs.yml'
INFO     -  [10:45:32] Serving on http://127.0.0.1:8000/
```

---

### 4. Preview Your Site

Open http://127.0.0.1:8000 in your browser.

**You'll see:**
- Beautiful Material Design interface
- Your custom site name: "My Company Docs"
- Professional Blue color theme
- Home page with welcome message
- Navigation to "All Documents"
- Search bar (try searching for keywords)
- Dark mode toggle

**Click "All Documents":**
- List of all 4 converted documents
- Click any document to view
- Tables are accessible (if any were extracted)

---

### 5. Deploy

**For Netlify:**
```bash
# Initialize git (if not already)
git init
git add .
git commit -m "Initial documentation site"

# Push to GitHub
git remote add origin https://github.com/yourusername/your-repo.git
git push -u origin main

# Then connect repo to Netlify via their web UI
```

**For GitHub Pages:**
```bash
mkdocs gh-deploy
```

---

## Common Scenarios

### Scenario 1: Adding More Documents Later

```bash
# Add new documents
cp ~/new_policy.pdf source_documents/

# Rerun pipeline
./run.sh

# Site automatically updates
```

### Scenario 2: Changing Colors

```bash
# Edit mkdocs.yml
nano mkdocs.yml

# Change primary: indigo to primary: red
# Save and rebuild
./build.sh
mkdocs serve
```

### Scenario 3: Updating Site Name

```bash
# Edit mkdocs.yml
nano mkdocs.yml

# Change site_name: "My Company Docs" to whatever you want
# Save and rebuild
./build.sh
```

---

## What Gets Created

After running the pipeline:

```
your-project/
├── source_documents/        # Your original files
│   ├── policy-2024.pdf
│   ├── policy-2023.pdf
│   ├── procedures-hr.docx
│   └── procedures-it.docx
├── docs/
│   ├── index.md             # Home page
│   ├── document_index.md    # Generated index
│   ├── converted/           # Raw conversion
│   │   ├── policy-2024/
│   │   │   ├── policy-2024.md
│   │   │   └── policy-2024.json
│   │   └── ...
│   └── content/             # Organized for MkDocs
│       ├── policy-2024.md
│       ├── policy-2023.md
│       ├── procedures-hr.md
│       ├── procedures-hr_tables/
│       │   ├── table_1.csv
│       │   └── table_1.md
│       └── procedures-it.md
├── site/                    # Built website (deploy this)
│   ├── index.html
│   ├── content/
│   ├── search/
│   └── assets/
├── mkdocs.yml              # Your custom configuration
└── venv/                   # Python environment
```

---

## Tips for Success

1. **Test with one document first** - Make sure it converts properly
2. **Check the preview** - Always use `mkdocs serve` before deploying
3. **Use descriptive filenames** - They become navigation items
4. **Keep originals** - Always keep your source documents
5. **Commit changes** - Use git to track your configuration

---

**That's it!** You now have a complete documentation website.
