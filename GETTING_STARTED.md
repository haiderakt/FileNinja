# 🥷 FileNinja - Getting Started

Welcome to FileNinja! This guide will help you get up and running quickly.

## 📋 Table of Contents

1. [Installation](#installation)
2. [First Run](#first-run)
3. [Basic Usage](#basic-usage)
4. [Common Tasks](#common-tasks)
5. [Best Practices](#best-practices)
6. [Troubleshooting](#troubleshooting)

---

## 🚀 Installation

### Prerequisites
- Python 3.7 or higher
- pip (Python package installer)

### Quick Install (Windows PowerShell)

```powershell
# Navigate to the fileNinja directory
cd C:\Users\Haider\Desktop\fileNinja

# Run the installation script
.\install.ps1
```

### Manual Install

```powershell
# Install dependencies
pip install -r requirements.txt

# Install FileNinja
pip install -e .

# Verify installation
fileninja version
```

---

## 🎯 First Run

### Try the Demo

The easiest way to learn FileNinja is through the interactive demo:

```powershell
python demo.py
```

This will:
- Create a demo folder with sample files
- Show you common usage examples
- Open the folder so you can see the results

### Your First Command

Try scanning your Downloads folder:

```powershell
fileninja scan --path "$env:USERPROFILE\Downloads"
```

---

## 📚 Basic Usage

### 1. Scan Files

See what files are in a directory:

```powershell
# Scan current directory
fileninja scan

# Scan specific folder
fileninja scan --path "C:\Users\YourName\Documents"

# Scan recursively (include subdirectories)
fileninja scan --path "C:\Users\YourName\Documents" --recursive

# Filter by pattern
fileninja scan --path "C:\Users\YourName\Pictures" --pattern "*.jpg"
```

### 2. Preview Changes

**Always preview before renaming!**

```powershell
# Replace spaces with underscores
fileninja preview --path "C:\Users\YourName\Downloads" --replace " " "_"

# Add a prefix
fileninja preview --path "C:\Users\YourName\Photos" --prefix "2025_"

# Convert to lowercase
fileninja preview --path "C:\Users\YourName\Documents" --lowercase

# Combine multiple rules
fileninja preview --path "C:\Users\YourName\Downloads" --replace " " "-" --lowercase --prefix "doc_"
```

### 3. Execute Renaming

Once you're happy with the preview:

```powershell
# With confirmation prompt
fileninja rename --path "C:\Users\YourName\Downloads" --replace " " "_"

# Skip confirmation (be careful!)
fileninja rename --path "C:\Users\YourName\Downloads" --replace " " "_" --yes
```

### 4. Undo Mistakes

Made a mistake? No problem:

```powershell
fileninja undo
```

### 5. View History

See your recent operations:

```powershell
fileninja history
```

---

## 💡 Common Tasks

### Clean Up Downloads Folder

```powershell
# Preview the changes
fileninja preview --path "$env:USERPROFILE\Downloads" --replace " " "_" --lowercase

# Execute if satisfied
fileninja rename --path "$env:USERPROFILE\Downloads" --replace " " "_" --lowercase
```

### Organize Photos

```powershell
# Add date prefix to vacation photos
fileninja rename --path "C:\Users\YourName\Pictures\Vacation2025" --prefix "2025-11-08_"

# Clean up IMG files from camera
fileninja rename --path "C:\Users\YourName\Pictures" --pattern "IMG_*.jpg" --replace "IMG_" "photo_" --number
```

### Prepare Documents for Sharing

```powershell
# Remove spaces and special characters, convert to lowercase
fileninja rename --path "C:\Users\YourName\Documents\ToShare" --replace " " "-" --lowercase
```

### Batch Rename PDFs

```powershell
# Add prefix to all PDFs
fileninja rename --path "C:\Users\YourName\Documents" --pattern "*.pdf" --prefix "doc_"
```

### Number Files Sequentially

```powershell
# Add sequential numbers to scanned documents
fileninja rename --path "C:\Users\YourName\Scans" --number --number-start 1 --number-digits 3
```

---

## ✅ Best Practices

### 1. Always Preview First
```powershell
# DON'T do this immediately:
fileninja rename --path "..." --replace "..." "..." --yes

# DO this instead:
fileninja preview --path "..." --replace "..." "..."
# Check the output, then:
fileninja rename --path "..." --replace "..." "..."
```

### 2. Start Small
- Test on a small folder first
- Use `--pattern` to limit which files are affected
- Work on copies of important files

### 3. Use Patterns for Specific Files
```powershell
# Only rename .txt files
fileninja rename --path "..." --pattern "*.txt" --prefix "text_"

# Only rename image files
fileninja rename --path "..." --pattern "*.jpg" --suffix "_photo"
```

### 4. Keep Backups
Before bulk renaming important files:
- Make a backup of the folder
- Or use version control (Git)
- Remember: `fileninja undo` only works for the last operation

### 5. Chain Rules Logically
```powershell
# Good: logical order
fileninja rename --replace " " "_" --lowercase --prefix "doc_"

# This applies rules in order:
# 1. Replace spaces
# 2. Convert to lowercase  
# 3. Add prefix
```

---

## 🔧 Troubleshooting

### Command Not Found

**Problem:** `fileninja : The term 'fileninja' is not recognized`

**Solution:**
1. Make sure you ran `pip install -e .`
2. Restart your terminal/PowerShell
3. Check if Python Scripts folder is in PATH:
   ```powershell
   $env:PATH -split ';' | Select-String "Python"
   ```

### Import Errors

**Problem:** `ImportError: No module named 'typer'`

**Solution:**
```powershell
pip install -r requirements.txt
```

### Permission Errors

**Problem:** `PermissionError: [WinError 32]`

**Solution:**
- Close any programs that might be using the files
- Run PowerShell as Administrator
- Check if files are read-only

### Files Not Found

**Problem:** No files show up when scanning

**Solution:**
- Check the path is correct
- Try using quotes around the path: `--path "C:\Path\To\Folder"`
- Use `--recursive` to include subdirectories
- Check `--pattern` filter if used

### Undo Not Working

**Problem:** Cannot undo operation

**Solution:**
- Undo only works for the most recent operation
- Files must not have been moved or deleted manually
- Check history: `fileninja history`

---

## 🆘 Getting Help

### Built-in Help

```powershell
# General help
fileninja --help

# Command-specific help
fileninja scan --help
fileninja preview --help
fileninja rename --help
```

### Documentation

- `README.md` - Full documentation
- `QUICKSTART.md` - Quick reference
- `STRUCTURE.md` - Project structure
- `examples.py` - Code examples

### Example Output

When you run commands, you'll see:
- ✅ Green for success
- ⚠️ Yellow for warnings
- ❌ Red for errors
- 📊 Tables showing file changes
- 📈 Progress indicators

---

## 🎓 Next Steps

1. ✅ Run `python demo.py` to see FileNinja in action
2. ✅ Try scanning one of your folders
3. ✅ Preview some rename operations
4. ✅ Execute a safe rename on test files
5. ✅ Read `QUICKSTART.md` for more examples

---

## 📖 Additional Resources

- **README.md** - Comprehensive documentation
- **CHANGELOG.md** - Version history and features
- **examples.py** - Code examples
- **tests/** - Unit tests for reference

---

Happy file organizing! 🥷✨
