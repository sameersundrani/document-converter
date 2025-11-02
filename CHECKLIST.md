# Document Converter Pipeline - Setup Checklist

Use this checklist to verify your pipeline is ready to use.

## ✅ Pre-Setup Verification

- [ ] Python 3.8+ installed (`python3 --version`)
- [ ] Terminal/Command line access
- [ ] Internet connection available
- [ ] 5GB+ free disk space
- [ ] Downloaded/cloned this repository

## ✅ Setup Phase

Run `./setup.sh` and verify:

- [ ] Virtual environment created (`venv/` directory exists)
- [ ] Dependencies installed (no error messages)
- [ ] Scripts made executable
- [ ] `mkdocs.yml` created in root
- [ ] `docs/index.md` created
- [ ] Directory structure created:
  - [ ] `source_documents/` exists
  - [ ] `docs/converted/` exists
  - [ ] `docs/content/` exists

## ✅ Configuration Verification

Check these files exist:

- [ ] `requirements.txt` - Python dependencies
- [ ] `mkdocs.yml` - MkDocs configuration
- [ ] `scripts/convert_documents.py` - Conversion script
- [ ] `scripts/organize_docs.py` - Organization script
- [ ] `scripts/generate_index.py` - Index generator
- [ ] `setup.sh` - Setup script
- [ ] `run.sh` - Pipeline script
- [ ] `build.sh` - Build script

## ✅ Scripts Executable

Verify scripts are executable:

```bash
ls -l *.sh scripts/*.py
```

Should show `-rwxr-xr-x` (executable permission)

If not, run:
```bash
chmod +x *.sh scripts/*.py
```

## ✅ Test Run (Optional)

### Quick Test with Sample Document

1. **Create a test document**:
   ```bash
   # Create a simple test file
   echo "# Test Document\n\nThis is a test." > source_documents/test.md
   ```

2. **Run pipeline**:
   ```bash
   ./run.sh
   ```

3. **Verify outputs**:
   - [ ] `docs/converted/test/test.md` created
   - [ ] `docs/content/test.md` created
   - [ ] `docs/document_index.md` created
   - [ ] `site/` directory created

4. **Preview**:
   ```bash
   mkdocs serve
   ```
   - [ ] Opens at http://127.0.0.1:8000
   - [ ] Home page loads
   - [ ] Document index shows test document
   - [ ] Search works

5. **Cleanup test**:
   ```bash
   rm -rf source_documents/test.md
   rm -rf docs/converted/test/
   rm -rf docs/content/test.md
   ```

## ✅ Documentation Review

Verify you've read:

- [ ] `README.md` - Overview and features
- [ ] `QUICKSTART.md` - Quick start guide
- [ ] `USAGE.md` - Detailed usage
- [ ] `PROJECT_STRUCTURE.md` - Directory structure

## ✅ Ready for Production

Before adding real documents:

- [ ] Customized `mkdocs.yml`:
  - [ ] Changed `site_name`
  - [ ] Updated `site_description`
  - [ ] Customized colors (optional)

- [ ] Customized `docs/index.md`:
  - [ ] Updated welcome message
  - [ ] Added relevant links

- [ ] Prepared source documents:
  - [ ] Documents in `source_documents/`
  - [ ] Files are not password-protected
  - [ ] Supported formats (PDF, DOCX, PPTX, XLSX)

## ✅ Deployment Preparation

Choose your deployment method:

### For Netlify:
- [ ] GitHub repository created
- [ ] Code pushed to GitHub
- [ ] Netlify account created
- [ ] Repository connected to Netlify
- [ ] `netlify.toml` in repository root

### For GitHub Pages:
- [ ] GitHub repository created
- [ ] Code pushed to GitHub
- [ ] Run `mkdocs gh-deploy`

### For Manual Hosting:
- [ ] Web server access configured
- [ ] Plan to upload `site/` directory

## ✅ Team Onboarding

If sharing with team members:

- [ ] README.md accessible to team
- [ ] QUICKSTART.md shared
- [ ] Source document location communicated
- [ ] Update schedule established
- [ ] Deployment process documented

## 🚀 Final Verification

Complete this final check before going live:

1. **Full Pipeline Test**:
   ```bash
   ./run.sh
   ```
   - [ ] No errors in conversion
   - [ ] All documents converted
   - [ ] Index generated correctly
   - [ ] Build successful

2. **Preview Test**:
   ```bash
   mkdocs serve
   ```
   - [ ] All pages load
   - [ ] Navigation works
   - [ ] Search finds content
   - [ ] Dark mode toggle works
   - [ ] Mobile view looks good

3. **Content Review**:
   - [ ] All documents visible
   - [ ] Tables rendered correctly
   - [ ] Images display properly
   - [ ] Links work
   - [ ] No broken pages

4. **Performance Check**:
   - [ ] Pages load quickly
   - [ ] Search is responsive
   - [ ] No console errors (F12 in browser)

## 📋 Ongoing Maintenance

Regular tasks:

- [ ] **Weekly**: Add new documents if available
- [ ] **Monthly**: Review and update outdated content
- [ ] **Quarterly**: Check for dependency updates
- [ ] **As needed**: Update customizations

## 🆘 Troubleshooting Checklist

If something goes wrong:

- [ ] Checked error messages for clues
- [ ] Verified virtual environment is activated
- [ ] Confirmed source files exist and are accessible
- [ ] Reviewed USAGE.md troubleshooting section
- [ ] Tried rebuilding: `./build.sh`
- [ ] Tried clean rebuild: `rm -rf site/ && mkdocs build`
- [ ] Checked file permissions: `ls -la`

## ✨ Success Criteria

You're ready to go live when:

- ✅ Pipeline runs without errors
- ✅ Website builds successfully
- ✅ All documents are searchable
- ✅ Preview looks professional
- ✅ Team can access and use
- ✅ Deployment works
- ✅ Updates are easy to make

---

## Quick Reference Commands

```bash
# Setup (one time)
./setup.sh

# Activate environment
source venv/bin/activate

# Run complete pipeline
./run.sh

# Preview locally
mkdocs serve

# Rebuild only
./build.sh

# Deploy to GitHub Pages
mkdocs gh-deploy

# Clean rebuild
rm -rf site/ && mkdocs build
```

---

**Once all items are checked, you're ready to launch!** 🚀

Keep this checklist for future reference and team onboarding.
