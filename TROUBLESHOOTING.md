# Troubleshooting Guide

Common issues and solutions for the Document Converter Pipeline.

## Table of Contents

1. [Installation Issues](#installation-issues)
2. [Python Version Issues](#python-version-issues)
3. [Conversion Issues](#conversion-issues)
4. [Build Issues](#build-issues)
5. [Performance Issues](#performance-issues)

---

## Installation Issues

### Issue: "Python 3.9+ is required"

**Problem**: Your Python version is too old.

**Solution**:
```bash
# Check your Python version
python3 --version

# If less than 3.9, upgrade Python
# On macOS with Homebrew:
brew install python@3.11

# On Ubuntu/Debian:
sudo apt update
sudo apt install python3.11

# Using pyenv (recommended):
curl https://pyenv.run | bash
pyenv install 3.11.0
pyenv local 3.11.0
```

### Issue: "Could not find a version that satisfies the requirement torch==2.8.0"

**Problem**: Exact version pinning failed due to Python version or availability.

**Solution**: We've updated `requirements.txt` to use version ranges. Try:
```bash
# Remove old venv
rm -rf venv/

# Re-run setup
./setup.sh
# Choose option 2 (Minimal) for faster install without OCR
```

### Issue: Installation hangs or takes too long

**Problem**: Full installation downloads large ML models (~4GB).

**Solution**: Use minimal installation:
```bash
# Remove old venv
rm -rf venv/

# Re-run setup and choose option 2
./setup.sh
# Select: 2) Minimal installation
```

Or install manually:
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements-minimal.txt
```

### Issue: "ERROR: No matching distribution"

**Problem**: Package not compatible with your Python version or platform.

**Solution**:
1. **Check Python version**: Must be 3.9+, preferably 3.10 or 3.11
   ```bash
   python3 --version
   ```

2. **Try minimal installation**:
   ```bash
   rm -rf venv/
   ./setup.sh  # Choose option 2
   ```

3. **Check platform compatibility**:
   ```bash
   # Some packages may not support your OS
   # Check if you're on a supported platform
   uname -a
   ```

---

## Python Version Issues

### Issue: Python 3.9 works but some features fail

**Problem**: Python 3.9 is the minimum but some dependencies prefer 3.10+.

**Recommendation**: Upgrade to Python 3.10 or 3.11:

#### Option 1: Using pyenv (Recommended)
```bash
# Install pyenv
curl https://pyenv.run | bash

# Add to shell profile (~/.bashrc or ~/.zshrc):
export PATH="$HOME/.pyenv/bin:$PATH"
eval "$(pyenv init -)"

# Restart shell, then:
pyenv install 3.11.0
pyenv local 3.11.0

# Verify
python --version  # Should show 3.11.0

# Re-run setup
rm -rf venv/
./setup.sh
```

#### Option 2: System Python
```bash
# macOS with Homebrew
brew install python@3.11
python3.11 -m venv venv
source venv/bin/activate

# Ubuntu/Debian
sudo apt install python3.11 python3.11-venv
python3.11 -m venv venv
source venv/bin/activate
```

### Issue: Multiple Python versions installed

**Problem**: `python3` points to wrong version.

**Solution**: Specify exact version:
```bash
# Find installed versions
ls /usr/bin/python3*
# or
which -a python3

# Use specific version
python3.11 -m venv venv
source venv/bin/activate
```

---

## Conversion Issues

### Issue: "File not found" or "No documents found"

**Solution**:
```bash
# Check source directory exists
ls -la source_documents/

# Check files are there
ls source_documents/

# Ensure correct file formats
# Supported: .pdf, .docx, .pptx, .xlsx
```

### Issue: Conversion fails for specific document

**Possible causes**:
1. **Password-protected file**
   - Remove password protection before conversion

2. **Corrupted file**
   - Try opening in native app (Word, Acrobat)
   - Re-save and try again

3. **Scanned PDF without OCR**
   - Enable OCR: `python scripts/convert_documents.py file.pdf --ocr`

4. **Unsupported format**
   - Check file extension is supported
   - Try converting to PDF first

### Issue: Tables not extracted correctly

**Solution**:
```bash
# Tables are saved separately in *_tables/ directories
ls docs/content/*_tables/

# Check CSV exports
cat docs/content/Document_Name_tables/table_1.csv

# If still not right, check source document formatting
```

### Issue: Images missing or not rendering

**Explanation**: Images are embedded in markdown as base64 or references.

**Solutions**:
1. Check if images are in source document
2. Try higher resolution source
3. For scanned documents, enable OCR

---

## Build Issues

### Issue: "Virtual environment not found"

**Solution**:
```bash
# Run setup first
./setup.sh
```

### Issue: "No markdown files found"

**Solution**:
```bash
# Ensure you've run conversion first
./run.sh

# Or run steps individually:
python scripts/convert_documents.py source_documents/ -o docs/converted
python scripts/organize_docs.py
python scripts/generate_index.py
```

### Issue: MkDocs build fails with syntax error

**Solution**:
```bash
# Check mkdocs.yml syntax
cat mkdocs.yml

# Validate YAML
python -c "import yaml; yaml.safe_load(open('mkdocs.yml'))"

# Rebuild with clean
mkdocs build --clean
```

### Issue: Search not working

**Solution**:
```bash
# Clean rebuild
rm -rf site/
mkdocs build --clean

# Check search plugin in mkdocs.yml
grep -A 2 "plugins:" mkdocs.yml
```

---

## Performance Issues

### Issue: Conversion is very slow

**Solutions**:
1. **Disable OCR if not needed**
   - Only use `--ocr` for scanned documents

2. **Close other applications**
   - Free up RAM and CPU

3. **Process in batches**
   ```bash
   # Convert small batches
   python scripts/convert_documents.py batch1/*.pdf
   python scripts/convert_documents.py batch2/*.pdf
   ```

4. **Use faster hardware**
   - SSD vs HDD makes big difference
   - More RAM helps (8GB recommended)

### Issue: Out of memory during conversion

**Solutions**:
1. **Use minimal installation**
   ```bash
   pip install -r requirements-minimal.txt
   ```

2. **Convert files one at a time**
   ```bash
   for file in source_documents/*.pdf; do
       python scripts/convert_documents.py "$file" -o docs/converted
   done
   ```

3. **Increase swap space** (Linux)
   ```bash
   sudo fallocate -l 4G /swapfile
   sudo chmod 600 /swapfile
   sudo mkswap /swapfile
   sudo swapon /swapfile
   ```

### Issue: Website is slow to load

**Solutions**:
1. **Optimize images** - Reduce image sizes in source documents
2. **Split large documents** - Break into smaller files
3. **Use CDN** - Deploy to Netlify/Cloudflare
4. **Enable compression** - Configure web server

---

## Platform-Specific Issues

### macOS

**Issue**: "xcrun: error: invalid active developer path"
```bash
# Install Xcode command line tools
xcode-select --install
```

**Issue**: SSL certificate errors
```bash
# Update certificates
/Applications/Python\ 3.x/Install\ Certificates.command
```

### Linux

**Issue**: "python3-venv not found"
```bash
# Ubuntu/Debian
sudo apt install python3-venv

# RHEL/CentOS
sudo yum install python3-venv
```

**Issue**: Missing system dependencies
```bash
# Ubuntu/Debian
sudo apt install build-essential python3-dev

# For OCR (if using full installation)
sudo apt install libsm6 libxext6 libxrender-dev
```

### Windows (WSL)

**Issue**: Permission errors
```bash
# Ensure scripts are executable
chmod +x *.sh scripts/*.py
```

**Issue**: Line ending issues
```bash
# Convert line endings
dos2unix *.sh
# or
sed -i 's/\r$//' *.sh
```

---

## Recovery Procedures

### Complete Reset

```bash
# Remove all generated files
rm -rf venv/
rm -rf docs/converted/
rm -rf docs/content/*.md
rm -rf site/
rm mkdocs.yml

# Re-run setup
./setup.sh

# Start fresh
./run.sh
```

### Preserve Converted Content

```bash
# Backup content
cp -r docs/content/ docs/content.backup/

# Remove build artifacts
rm -rf site/
rm -rf venv/

# Re-setup
./setup.sh

# Restore content
cp -r docs/content.backup/* docs/content/

# Rebuild
./build.sh
```

---

## Getting Help

### Check Logs

```bash
# Enable verbose output
python scripts/convert_documents.py file.pdf -o output 2>&1 | tee conversion.log

# MkDocs verbose
mkdocs build --verbose
```

### Verify Installation

```bash
# Check Python packages
source venv/bin/activate
pip list

# Check MkDocs
mkdocs --version

# Check docling
python -c "import docling; print(docling.__version__)"
```

### Report Issues

When reporting issues, include:
1. Python version: `python3 --version`
2. OS version: `uname -a` (macOS/Linux) or `ver` (Windows)
3. Error message (full output)
4. Installation type (full or minimal)
5. Steps to reproduce

### Useful Resources

- **Docling Docs**: https://github.com/DS4SD/docling
- **MkDocs Docs**: https://www.mkdocs.org/
- **Material Theme**: https://squidfunk.github.io/mkdocs-material/
- **Python Virtual Environments**: https://docs.python.org/3/tutorial/venv.html

---

## Quick Fixes Checklist

- [ ] Tried removing `venv/` and re-running `./setup.sh`?
- [ ] Checked Python version is 3.9+?
- [ ] Tried minimal installation (option 2)?
- [ ] Verified source documents exist and are accessible?
- [ ] Checked file formats are supported?
- [ ] Tried with a single test file first?
- [ ] Activated virtual environment: `source venv/bin/activate`?
- [ ] Checked disk space: `df -h`?
- [ ] Read error messages carefully?
- [ ] Searched this troubleshooting guide?

---

**Still stuck? Double-check the error message and try the relevant solution above.**
