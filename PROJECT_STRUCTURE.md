# Project Structure

Complete overview of the Document Converter Pipeline directory structure.

## Directory Tree

```
doc-converter-pipeline/
│
├── README.md                        # Main documentation
├── QUICKSTART.md                    # 5-minute quick start guide
├── USAGE.md                         # Detailed usage instructions
├── PROJECT_STRUCTURE.md             # This file
├── .gitignore                       # Git ignore rules
├── requirements.txt                 # Python dependencies
├── mkdocs.yml                       # MkDocs configuration (copied from templates/)
│
├── setup.sh                         # Initial setup script ⚙️
├── run.sh                           # Main pipeline execution script 🚀
├── build.sh                         # Rebuild site only script 🔨
│
├── scripts/                         # Python scripts 🐍
│   ├── convert_documents.py         # Document → Markdown converter
│   ├── organize_docs.py             # Flatten directory structure
│   └── generate_index.py            # Generate document index
│
├── templates/                       # Configuration templates 📋
│   └── mkdocs.yml                   # MkDocs config template
│
├── docs_template/                   # Documentation templates 📄
│   └── docs/
│       ├── index.md                 # Home page template
│       └── content/
│           └── .pages                # Navigation configuration
│
├── config/                          # Deployment configurations ⚙️
│   └── netlify.toml                 # Netlify deployment config
│
├── source_documents/                # 📂 INPUT: Place source documents here
│   └── README.txt                   # Instructions
│
├── docs/                            # 📂 MkDocs source directory
│   ├── index.md                     # Home page (copied from template)
│   ├── document_index.md            # Auto-generated document list
│   │
│   ├── converted/                   # 📂 Raw conversion output (nested)
│   │   ├── Document_1/
│   │   │   ├── Document_1.md        # Markdown with frontmatter
│   │   │   ├── Document_1.json      # Full Docling document model
│   │   │   └── tables/              # Extracted tables
│   │   │       ├── table_1.csv      # CSV export
│   │   │       └── table_1.md       # Markdown table
│   │   └── Document_2/
│   │       └── ...
│   │
│   ├── content/                     # 📂 Organized content (flat)
│   │   ├── .pages                   # Navigation config
│   │   ├── Document_1.md            # Flattened markdown
│   │   ├── Document_1_tables/       # Associated tables
│   │   ├── Document_2.md
│   │   └── ...
│   │
│   ├── javascripts/                 # Custom JavaScript (optional)
│   │   └── extra.js                 # Custom scripts
│   │
│   └── stylesheets/                 # Custom CSS (optional)
│       └── extra.css                # Custom styles
│
├── site/                            # 📂 OUTPUT: Built static website
│   ├── index.html                   # Generated HTML
│   ├── content/                     # Document pages
│   ├── search/                      # Search index
│   ├── assets/                      # CSS, JS, fonts
│   └── ...                          # Other generated files
│
└── venv/                            # 🐍 Python virtual environment (created by setup.sh)
    ├── bin/                         # Executables
    ├── lib/                         # Installed packages
    └── ...
```

## Directory Purposes

### Root Level

| File/Directory | Purpose | Git Tracked |
|----------------|---------|-------------|
| `README.md` | Main project documentation | ✅ Yes |
| `QUICKSTART.md` | Quick start guide | ✅ Yes |
| `USAGE.md` | Detailed usage guide | ✅ Yes |
| `requirements.txt` | Python dependencies | ✅ Yes |
| `mkdocs.yml` | MkDocs configuration | ✅ Yes |
| `.gitignore` | Git ignore rules | ✅ Yes |
| `setup.sh` | Setup automation | ✅ Yes |
| `run.sh` | Pipeline automation | ✅ Yes |
| `build.sh` | Build automation | ✅ Yes |

### Core Directories

#### `scripts/` - Python Scripts

| Script | Purpose | Input | Output |
|--------|---------|-------|--------|
| `convert_documents.py` | Convert documents to markdown | Source docs | `docs/converted/` |
| `organize_docs.py` | Flatten directory structure | `docs/converted/` | `docs/content/` |
| `generate_index.py` | Generate document index | `docs/content/` | `docs/document_index.md` |

#### `templates/` - Configuration Templates

Contains template files copied during setup:
- `mkdocs.yml` → Root directory

#### `docs_template/` - Documentation Templates

Contains documentation templates copied during setup:
- `docs/index.md` → Home page
- `docs/content/.pages` → Navigation config

#### `config/` - Deployment Configurations

- `netlify.toml` - Netlify deployment settings

### Working Directories

#### `source_documents/` - Input Directory

**Purpose**: Place your source documents here
**Contains**: PDF, DOCX, PPTX, XLSX files
**Git Tracked**: Directory structure only (not contents)

#### `docs/` - MkDocs Source

**Purpose**: MkDocs source directory
**Contains**:
- `index.md` - Home page
- `document_index.md` - Auto-generated index
- `converted/` - Raw conversion output
- `content/` - Organized markdown files

**Git Tracked**:
- ✅ `index.md`
- ✅ `content/` (optional - your choice)
- ❌ `converted/` (excluded by default)

#### `site/` - Build Output

**Purpose**: Generated static website
**Contains**: HTML, CSS, JavaScript
**Git Tracked**: ❌ No (generated output)
**Deployment**: Upload to web server or use Netlify/GitHub Pages

#### `venv/` - Virtual Environment

**Purpose**: Isolated Python environment
**Contains**: Python packages and dependencies
**Git Tracked**: ❌ No (can be recreated with setup.sh)
**Size**: ~2-4 GB (with full dependencies)

## File Flow

### Conversion Pipeline

```
source_documents/
    document.pdf
        ↓
        ↓ [convert_documents.py]
        ↓
docs/converted/
    document/
        document.md
        document.json
        tables/
            table_1.csv
            table_1.md
        ↓
        ↓ [organize_docs.py]
        ↓
docs/content/
    document.md
    document_tables/
        table_1.csv
        table_1.md
        ↓
        ↓ [generate_index.py]
        ↓
docs/document_index.md
        ↓
        ↓ [mkdocs build]
        ↓
site/
    index.html
    content/
        document/
            index.html
```

## Configuration Files

### `mkdocs.yml` - MkDocs Configuration

**Location**: Root directory
**Purpose**: Configure MkDocs site
**Customizable**: Yes - edit freely

Key sections:
- `site_name` - Website title
- `theme` - Appearance settings
- `nav` - Navigation structure
- `markdown_extensions` - Markdown features

### `.gitignore` - Git Ignore Rules

**Location**: Root directory
**Purpose**: Exclude files from version control

Excluded:
- `venv/` - Virtual environment
- `site/` - Generated output
- `__pycache__/` - Python cache
- `.DS_Store` - macOS files

Optional excludes (commented out):
- `docs/converted/` - Raw conversion output
- `docs/content/` - Organized content

### `netlify.toml` - Deployment Config

**Location**: `config/netlify.toml`
**Purpose**: Netlify deployment settings

Copy to repository root for Netlify deployment.

## Size Estimates

| Directory | Typical Size | Notes |
|-----------|--------------|-------|
| `venv/` | 2-4 GB | Full installation with OCR |
| `venv/` (minimal) | 500 MB | Without OCR dependencies |
| `source_documents/` | Varies | Your input documents |
| `docs/converted/` | ~2x source | Markdown + JSON + tables |
| `docs/content/` | ~1.5x source | Markdown + tables |
| `site/` | ~1.5x content | Static HTML |

## Cleanup

### Remove Generated Files

```bash
# Remove all generated content
rm -rf docs/converted/
rm -rf docs/content/*
rm -rf site/

# Keep structure, remove files
find docs/converted -type f -delete
find docs/content -type f -not -name '.pages' -delete
```

### Fresh Start

```bash
# Complete cleanup
rm -rf venv/
rm -rf docs/converted/
rm -rf docs/content/*
rm -rf site/
rm mkdocs.yml

# Re-setup
./setup.sh
```

## Best Practices

### What to Track in Git

✅ **Do track**:
- Source code (`scripts/`)
- Templates (`templates/`, `docs_template/`)
- Configuration (`mkdocs.yml`, `requirements.txt`)
- Documentation (`README.md`, `USAGE.md`)
- Home page (`docs/index.md`)

❌ **Don't track**:
- Virtual environment (`venv/`)
- Generated site (`site/`)
- Temporary files (`__pycache__/`)

⚠️ **Optional** (your choice):
- Source documents (`source_documents/`)
- Converted content (`docs/content/`)
- Raw conversion (`docs/converted/`)

### Backup Strategy

**Important files**:
1. `source_documents/` - Your original documents
2. `docs/content/` - Organized markdown (if customized)
3. `mkdocs.yml` - Site configuration
4. `docs/index.md` - Home page

**Regenerable**:
- `docs/converted/` - Can be regenerated from source
- `site/` - Can be rebuilt with `mkdocs build`
- `venv/` - Can be recreated with `./setup.sh`

## Troubleshooting Paths

### Common Issues

**Issue**: Scripts not found
```bash
# Solution: Ensure you're in project root
pwd  # Should show .../doc-converter-pipeline
ls scripts/  # Should show Python scripts
```

**Issue**: Module not found
```bash
# Solution: Activate virtual environment
source venv/bin/activate
```

**Issue**: Paths not working
```bash
# Solution: Use absolute paths or run from project root
cd /path/to/doc-converter-pipeline
./run.sh
```

---

**Last Updated**: When you clone/download this project
