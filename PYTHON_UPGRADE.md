# Python 3.10+ Required

## ❌ Error: Your Python version is too old

**Docling 2.7+ requires Python 3.10 or higher.**

You currently have Python 3.9.7, which is not supported by the latest docling versions.

## ✅ How to Upgrade Python

### Option 1: Using Homebrew (macOS - Recommended)

```bash
# Install Python 3.11
brew install python@3.11

# Verify installation
python3.11 --version

# Create venv with Python 3.11
python3.11 -m venv venv
source venv/bin/activate

# Run setup
./setup.sh
```

### Option 2: Using pyenv (Mac/Linux - Most Flexible)

```bash
# Install pyenv
curl https://pyenv.run | bash

# Add to shell profile (~/.zshrc or ~/.bashrc):
export PATH="$HOME/.pyenv/bin:$PATH"
eval "$(pyenv init -)"

# Restart shell, then:
pyenv install 3.11.0
pyenv local 3.11.0

# Verify
python --version  # Should show 3.11.0

# Remove old venv and re-run setup
rm -rf venv/
./setup.sh
```

### Option 3: Download from python.org

1. Visit https://www.python.org/downloads/
2. Download Python 3.11 or 3.12
3. Install
4. Use `python3.11` command instead of `python3`

## Quick Fix

```bash
# Remove the old virtual environment
rm -rf venv/

# Create new venv with Python 3.11 (adjust command based on your installation)
python3.11 -m venv venv

# Activate
source venv/bin/activate

# Install dependencies
pip install -r requirements-minimal.txt

# Test
python scripts/convert_documents.py --version
```

## Why Python 3.10+?

- Docling 2.7+ uses modern Python features only available in 3.10+
- Better type hints and performance
- Security updates (Python 3.9 reaches end-of-life in October 2025)

## Still Having Issues?

See [TROUBLESHOOTING.md](TROUBLESHOOTING.md) for more help.
