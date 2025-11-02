#!/bin/bash
# Document Converter Pipeline - Interactive Setup
# Version 1.0

set -e  # Exit on error

echo "╔═══════════════════════════════════════════════════════════════╗"
echo "║                                                               ║"
echo "║          📚 Document Converter Pipeline Setup                ║"
echo "║                     Version 1.0                               ║"
echo "║                                                               ║"
echo "╚═══════════════════════════════════════════════════════════════╝"
echo ""

# ============================================================================
# STEP 1: Python Version Check
# ============================================================================

echo "Step 1/5: Checking Python version..."
PYTHON_VERSION=$(python3 --version 2>&1 | awk '{print $2}')
echo "Found: Python $PYTHON_VERSION"

PYTHON_MAJOR=$(echo $PYTHON_VERSION | cut -d. -f1)
PYTHON_MINOR=$(echo $PYTHON_VERSION | cut -d. -f2)

if [ $? -ne 0 ]; then
    echo "❌ Error: Python 3 is required but not found"
    exit 1
fi

# Check if Python version is at least 3.10
if [ "$PYTHON_MAJOR" -lt 3 ] || ([ "$PYTHON_MAJOR" -eq 3 ] && [ "$PYTHON_MINOR" -lt 10 ]); then
    echo "❌ Error: Python 3.10+ is REQUIRED (you have $PYTHON_VERSION)"
    echo ""

    # Try to find python3.11 or python3.10
    if command -v python3.11 &> /dev/null; then
        echo "✅ Found Python 3.11! Using that instead..."
        PYTHON_CMD="python3.11"
        PYTHON_VERSION=$(python3.11 --version 2>&1 | awk '{print $2}')
        echo "Using: Python $PYTHON_VERSION"
        echo ""
    elif command -v python3.10 &> /dev/null; then
        echo "✅ Found Python 3.10! Using that instead..."
        PYTHON_CMD="python3.10"
        PYTHON_VERSION=$(python3.10 --version 2>&1 | awk '{print $2}')
        echo "Using: Python $PYTHON_VERSION"
        echo ""
    else
        echo "Docling requires Python 3.10 or higher."
        echo ""
        echo "Please install Python 3.11:"
        echo "  • macOS: brew install python@3.11"
        echo "  • Ubuntu: sudo apt install python3.11"
        echo "  • Using pyenv: pyenv install 3.11.0 && pyenv local 3.11.0"
        echo ""
        exit 1
    fi
else
    PYTHON_CMD="python3"
fi

echo "✓ Python $PYTHON_VERSION is compatible"
echo ""

# ============================================================================
# STEP 2: Site Customization
# ============================================================================

echo "Step 2/5: Site Customization"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"

# Site Name
echo ""
echo "What would you like to name your documentation site?"
read -p "Site name (default: 'Document Library'): " SITE_NAME
SITE_NAME=${SITE_NAME:-"Document Library"}
echo "✓ Site name: $SITE_NAME"

# Site Description
echo ""
echo "Enter a brief description (optional):"
read -p "Description (default: 'Automatically converted documents'): " SITE_DESC
SITE_DESC=${SITE_DESC:-"Automatically converted documents"}
echo "✓ Description: $SITE_DESC"

# Color Theme
echo ""
echo "Choose a color theme for your site:"
echo "  1) Professional Blue (indigo)"
echo "  2) Corporate Red"
echo "  3) Modern Purple (deep purple)"
echo "  4) Fresh Green (teal)"
echo "  5) Elegant Gray (blue grey)"
echo "  6) Energetic Orange"
echo ""
read -p "Enter choice (1-6) [default: 1]: " COLOR_CHOICE
COLOR_CHOICE=${COLOR_CHOICE:-1}

case $COLOR_CHOICE in
    1)
        PRIMARY_COLOR="indigo"
        ACCENT_COLOR="light blue"
        THEME_NAME="Professional Blue"
        HEX_COLOR="#3f51b5"
        ;;
    2)
        PRIMARY_COLOR="red"
        ACCENT_COLOR="deep orange"
        THEME_NAME="Corporate Red"
        HEX_COLOR="#f44336"
        ;;
    3)
        PRIMARY_COLOR="deep purple"
        ACCENT_COLOR="purple"
        THEME_NAME="Modern Purple"
        HEX_COLOR="#673ab7"
        ;;
    4)
        PRIMARY_COLOR="teal"
        ACCENT_COLOR="cyan"
        THEME_NAME="Fresh Green"
        HEX_COLOR="#009688"
        ;;
    5)
        PRIMARY_COLOR="blue grey"
        ACCENT_COLOR="indigo"
        THEME_NAME="Elegant Gray"
        HEX_COLOR="#607d8b"
        ;;
    6)
        PRIMARY_COLOR="deep orange"
        ACCENT_COLOR="orange"
        THEME_NAME="Energetic Orange"
        HEX_COLOR="#ff5722"
        ;;
    *)
        PRIMARY_COLOR="indigo"
        ACCENT_COLOR="light blue"
        THEME_NAME="Professional Blue"
        HEX_COLOR="#3f51b5"
        ;;
esac

echo "✓ Theme: $THEME_NAME"
echo ""

# ============================================================================
# STEP 3: Flowise Chatbot Configuration (Optional)
# ============================================================================

echo "Step 3/5: Chatbot Configuration (Optional)"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""
echo "Would you like to integrate a Flowise chatbot?"
echo "(This requires a Flowise server and chatflow ID)"
read -p "Enable chatbot? (y/n) [default: n]: " ENABLE_CHATBOT
ENABLE_CHATBOT=${ENABLE_CHATBOT:-n}

if [[ $ENABLE_CHATBOT =~ ^[Yy]$ ]]; then
    echo ""
    read -p "Enter your Flowise Chatflow ID: " CHATFLOW_ID
    read -p "Enter your Flowise API host (e.g., http://your-server.com:3000): " API_HOST
    CHATBOT_ENABLED="true"
    echo "✓ Chatbot will be enabled"
else
    CHATFLOW_ID=""
    API_HOST=""
    CHATBOT_ENABLED="false"
    echo "✓ Chatbot will be disabled"
fi
echo ""

# ============================================================================
# STEP 4: Installation Type
# ============================================================================

echo "Step 4/5: Installation Type"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""
echo "Choose installation type:"
echo "  1) Full installation (with OCR support) - ~4GB, slower install"
echo "  2) Minimal installation (no OCR) - ~500MB, faster install ⭐"
echo ""
read -p "Enter choice (1 or 2) [default: 2]: " INSTALL_TYPE
INSTALL_TYPE=${INSTALL_TYPE:-2}

if [ "$INSTALL_TYPE" = "1" ]; then
    REQUIREMENTS_FILE="requirements.txt"
    echo "✓ Selected: Full installation with OCR support"
else
    REQUIREMENTS_FILE="requirements-minimal.txt"
    echo "✓ Selected: Minimal installation (OCR disabled)"
fi
echo ""

# ============================================================================
# STEP 5: Create Virtual Environment and Install
# ============================================================================

echo "Step 5/5: Installing Dependencies"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""

# Create virtual environment
echo "Creating Python virtual environment..."
$PYTHON_CMD -m venv venv

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate

# Upgrade pip
echo ""
echo "Upgrading pip..."
pip install --upgrade pip -q

# Install dependencies
echo ""
echo "Installing Python dependencies from $REQUIREMENTS_FILE..."
if [ "$INSTALL_TYPE" = "1" ]; then
    echo "This may take 10-15 minutes (downloading large ML models)..."
else
    echo "This should take 2-5 minutes..."
fi
pip install -r $REQUIREMENTS_FILE

# ============================================================================
# Create Project Structure
# ============================================================================

echo ""
echo "Setting up project structure..."

mkdir -p source_documents
mkdir -p docs/converted
mkdir -p docs/content
mkdir -p docs/javascripts
mkdir -p docs/stylesheets

# Copy template files
if [ ! -f docs/index.md ]; then
    cp docs_template/docs/index.md docs/index.md
fi

if [ ! -f docs/content/.pages ]; then
    cp docs_template/docs/content/.pages docs/content/.pages
fi

# ============================================================================
# Generate mkdocs.yml with customizations
# ============================================================================

echo "Generating MkDocs configuration..."

cat > mkdocs.yml <<EOF
site_name: $SITE_NAME
site_description: $SITE_DESC

theme:
  name: material
  features:
    - navigation.tabs
    - navigation.sections
    - navigation.expand
    - navigation.indexes
    - navigation.top
    - search.suggest
    - search.highlight
    - content.code.copy
  palette:
    # Light mode
    - scheme: default
      primary: $PRIMARY_COLOR
      accent: $ACCENT_COLOR
      toggle:
        icon: material/brightness-7
        name: Switch to dark mode
    # Dark mode
    - scheme: slate
      primary: $PRIMARY_COLOR
      accent: $ACCENT_COLOR
      toggle:
        icon: material/brightness-4
        name: Switch to light mode

plugins:
  - search:
      separator: '[\s\-\.]'
  - awesome-pages:
      collapse_single_pages: false
      strict: false

nav:
  - Home: index.md
  - All Documents: document_index.md

markdown_extensions:
  - tables
  - toc:
      permalink: true
      toc_depth: 3
  - admonition
  - codehilite
  - pymdownx.superfences
  - pymdownx.tabbed
  - pymdownx.details
  - attr_list
  - md_in_html
EOF

# Add custom JS/CSS if chatbot is enabled
if [ "$CHATBOT_ENABLED" = "true" ]; then
    cat >> mkdocs.yml <<EOF

extra_css:
  - stylesheets/extra.css
extra_javascript:
  - javascripts/extra.js
EOF
fi

# ============================================================================
# Generate Flowise Integration Files
# ============================================================================

if [ "$CHATBOT_ENABLED" = "true" ]; then
    echo "Generating Flowise chatbot integration..."

    # Generate JavaScript
    cat > docs/javascripts/extra.js <<JSEOF
// Flowise Chatbot Integration
window.addEventListener('load', function() {
    const script = document.createElement('script');
    script.type = 'module';
    script.innerHTML = \`
        import Chatbot from "https://cdn.jsdelivr.net/npm/flowise-embed/dist/web.js"
        Chatbot.init({
            chatflowid: "$CHATFLOW_ID",
            apiHost: "$API_HOST",
            theme: {
                button: {
                    backgroundColor: '$HEX_COLOR',
                    right: 20,
                    bottom: 20,
                    size: 'large',
                },
                chatWindow: {
                    showTitle: true,
                    title: 'Documentation Assistant',
                    showAgentMessages: true,
                    backgroundColor: "#ffffff",
                    height: 600,
                    width: 400,
                    fontSize: 16,
                    welcomeMessage: 'Hello! I can help you find information in the documentation. What would you like to know?',
                    botMessage: {
                        backgroundColor: "#f7f8ff",
                        textColor: "#303235",
                        showAvatar: true,
                    },
                    userMessage: {
                        backgroundColor: '$HEX_COLOR',
                        textColor: "#ffffff",
                        showAvatar: true,
                    },
                    textInput: {
                        placeholder: 'Ask about the documentation...',
                        backgroundColor: '#ffffff',
                        textColor: '#303235',
                        sendButtonColor: '$HEX_COLOR',
                    }
                }
            }
        })
    \`;
    document.head.appendChild(script);
});
JSEOF

    # Generate CSS
    cat > docs/stylesheets/extra.css <<CSSEOF
/* Flowise Chatbot Styling */
flowise-fullchatbot {
    position: fixed;
    bottom: 20px;
    right: 20px;
    z-index: 10000 !important;
}

/* Ensure it's not hidden behind other elements */
.md-content {
    padding-bottom: 100px;
}

/* Hide on print */
@media print {
    flowise-fullchatbot {
        display: none !important;
    }
}
CSSEOF
fi

# Make scripts executable
chmod +x scripts/*.py
chmod +x *.sh

# ============================================================================
# Summary
# ============================================================================

echo ""
echo "╔═══════════════════════════════════════════════════════════════╗"
echo "║                                                               ║"
echo "║                  ✅ Setup Complete!                           ║"
echo "║                                                               ║"
echo "╚═══════════════════════════════════════════════════════════════╝"
echo ""
echo "Configuration Summary:"
echo "━━━━━━━━━━━━━━━━━━━━━"
echo "  Site Name: $SITE_NAME"
echo "  Theme: $THEME_NAME"
echo "  Chatbot: $([ "$CHATBOT_ENABLED" = "true" ] && echo "Enabled" || echo "Disabled")"
echo "  Installation: $([ "$INSTALL_TYPE" = "1" ] && echo "Full (with OCR)" || echo "Minimal")"
echo ""
echo "Next steps:"
echo "  1. Activate the virtual environment:"
echo "     source venv/bin/activate"
echo ""
echo "  2. Place source documents in: source_documents/"
echo ""
echo "  3. Run the pipeline:"
echo "     ./run.sh"
echo ""
echo "  4. Preview the site:"
echo "     mkdocs serve"
echo "     Open http://127.0.0.1:8000"
echo ""
echo "For help, see README.md or examples/EXAMPLE_WORKFLOW.md"
echo ""
