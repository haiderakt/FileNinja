# 🥷 FileNinja

FileNinja is a lightweight, cross-platform CLI tool designed to help users quickly organize and rename files in bulk. It allows you to scan a folder, preview how files will be renamed using simple rules like replacing characters or adding prefixes, and then execute the changes safely.

## ✨ Features

### Core Features
- 📁 **Scan folders** recursively or in a single directory with pattern filtering
- 👀 **Preview changes** before applying them with detailed statistics
- 🔄 **Bulk rename files** with multiple renaming strategies:
  - Replace characters or patterns (case-sensitive or case-insensitive)
  - Add prefixes or suffixes
  - Remove characters
  - Convert case (lowercase/uppercase)
  - Number files sequentially with custom formatting
- ⏮️ **Undo operations** - safely revert your last batch operation
- 📝 **Operation history** tracking with timestamps

### Advanced Features
- 🎯 **Preset Management** - Save and reuse common rename patterns
  - Create custom presets with any combination of rules
  - List, view, and delete saved presets
  - Apply presets instantly with `--preset` flag
  
- 🧹 **Smart Clean** - Automatically fix common filename issues
  - Remove multiple consecutive spaces
  - Strip leading/trailing spaces
  - Remove or replace special characters
  - Convert mixed case filenames to lowercase with underscores
  - Clean up multiple separators (underscores/dashes)
  
- 🎮 **Interactive Mode** - Manual control over each rename
  - Review and approve each file individually
  - Options: Yes, No, All (remaining), Quit
  - Perfect for selective renaming
  
- 🔒 **Conflict Resolution** - Handle duplicate target filenames
  - **Skip**: Skip files that would create duplicates
  - **Number**: Auto-number duplicates (file.txt → file_1.txt, file_2.txt)
  - **Abort**: Stop operation on first conflict
  
- � **Enhanced Previews** - Detailed statistics before renaming
  - Files to be renamed count
  - Files unchanged count
  - Visual table of before/after
  
- 🎨 **Rich terminal interface** with color-coded output and progress bars

## 🚀 Installation

### From Source

```bash
# Clone or navigate to the project directory
cd fileNinja

# Install in development mode
pip install -e .
```

### Using pip

```bash
pip install -r requirements.txt
```

## 📖 Usage

### Scan a folder

```bash
# Scan current directory
fileninja scan

# Scan a specific folder
fileninja scan --path /path/to/folder

# Scan recursively
fileninja scan --path /path/to/folder --recursive
```

### Preview renaming

```bash
# Replace spaces with underscores
fileninja preview --path /path/to/folder --replace " " "_"

# Add prefix to all files
fileninja preview --path /path/to/folder --prefix "photo_"

# Add suffix before extension
fileninja preview --path /path/to/folder --suffix "_backup"

# Combine multiple rules
fileninja preview --path /path/to/folder --replace " " "_" --prefix "doc_"
```

### Execute renaming

```bash
# Apply the rename operation (will ask for confirmation)
fileninja rename --path /path/to/folder --replace " " "_"

# Skip confirmation
fileninja rename --path /path/to/folder --replace " " "_" --yes
```

### Undo last operation

```bash
# Undo the last batch rename
fileninja undo

# View undo history
fileninja history
```

## 🎯 Examples

### Example 1: Clean up photo filenames

```bash
# Before: IMG 001.jpg, IMG 002.jpg, vacation photo.jpg
# After: photo_001.jpg, photo_002.jpg, photo_vacation.jpg

fileninja rename --path ./photos --replace "IMG " --replace "photo_" --replace " " --replace "_" --yes
```

### Example 2: Use smart clean for messy filenames

```bash
# Before: My  Document!!.pdf, REPORT (final).docx, notes@home.txt
# After: my_document.pdf, report_final.docx, notes_home.txt

fileninja clean --path ./documents --yes
```

### Example 3: Save and use presets

```bash
# Save a preset for photo organization
fileninja preset save clean-photos --pattern "*.jpg" --replace "IMG" --replace "photo" --lowercase --number

# Use the preset later
fileninja rename --path ./vacation --preset clean-photos
```

### Example 4: Interactive mode for selective renaming

```bash
# Rename files one by one with manual approval
fileninja rename --path ./downloads --replace " " --replace "_" --interactive
```

### Example 5: Handle conflicts with auto-numbering

```bash
# If duplicates exist, automatically number them
fileninja rename --path ./files --prefix "backup_" --on-conflict number --yes
```

### Example 6: Case-insensitive replacement

```bash
# Replace "IMG", "img", "Img" all at once
fileninja rename --path ./photos --replace "img" --replace "photo" --ignore-case --yes
```

### Example 7: Add date prefix

```bash
# Before: report.pdf, summary.pdf
# After: 2025-11-08_report.pdf, 2025-11-08_summary.pdf

fileninja rename --path ./documents --prefix "2025-11-08_"
```

## 🛠️ Command Reference

### `fileninja scan`

Scan a directory and display all files.

**Options:**
- `--path TEXT` - Path to scan (default: current directory)
- `--recursive / -r` - Scan subdirectories (default: False)
- `--pattern TEXT` - Filter files by pattern (e.g., "*.txt", "*.jpg")

### `fileninja preview`

Preview how files will be renamed without making changes.

**Options:**
- `--path TEXT` - Path to scan (default: current directory)
- `--recursive / -r` - Include subdirectories
- `--pattern TEXT` - Only rename files matching pattern
- `--preset TEXT` - Use a saved preset
- `--replace TEXT TEXT` - Replace text (use twice: old new, can use multiple times)
- `--ignore-case / -i` - Case-insensitive replace
- `--prefix TEXT` - Add prefix to filenames
- `--suffix TEXT` - Add suffix before extension
- `--remove TEXT` - Remove text from filenames
- `--lowercase` - Convert to lowercase
- `--uppercase` - Convert to uppercase
- `--number` - Add sequential numbers
- `--number-start INTEGER` - Starting number (default: 1)
- `--number-digits INTEGER` - Number of digits (default: 3)

### `fileninja rename`

Execute the rename operation.

**Options:** Same as preview, plus:
- `--on-conflict TEXT` - How to handle conflicts: skip, number, abort (default: skip)
- `--interactive` - Prompt for each file individually (y/n/a/q)
- `--yes / -y` - Skip confirmation prompt

### `fileninja clean`

Smart clean: Auto-detect and fix common filename issues.

**Options:**
- `--path TEXT` - Path to scan (default: current directory)
- `--recursive / -r` - Include subdirectories
- `--pattern TEXT` - Only clean files matching pattern
- `--preview` - Preview changes without applying
- `--yes / -y` - Skip confirmation prompt

**Fixes:**
- Multiple consecutive spaces → single space
- Leading/trailing spaces
- Special characters (!, @, #, $, %, etc.) → removed
- Mixed case with spaces → lowercase with underscores
- Multiple underscores/dashes → single

### `fileninja preset`

Manage rename presets.

**Subcommands:**
- `save NAME` - Save a new preset
- `list` - List all saved presets
- `show NAME` - Show details of a preset
- `delete NAME` - Delete a preset

**Preset save options:**
- `--description / -d TEXT` - Preset description
- `--pattern TEXT` - File pattern to apply
- All rename options (--replace, --prefix, --suffix, etc.)

### `fileninja undo`

Undo the last rename operation.

### `fileninja history`

View the history of rename operations.

**Options:**
- `--limit INTEGER` - Number of operations to show (default: 10)

### `fileninja version`

Show FileNinja version and information.

## 🔧 Technical Details

- **Built with:** Python 3.7+
- **CLI Framework:** Typer
- **Terminal UI:** Rich
- **Cross-platform:** Windows, macOS, Linux

## 🤝 Contributing

Contributions are welcome! Feel free to open issues or submit pull requests.

## 📄 License

MIT License - feel free to use this project however you'd like!

## ⚠️ Disclaimer

Always preview changes before applying them. While FileNinja includes undo functionality, it's best to keep backups of important files.
