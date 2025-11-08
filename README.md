# 🥷 FileNinja

FileNinja is a lightweight, cross-platform CLI tool designed to help users quickly organize and rename files in bulk. It allows you to scan a folder, preview how files will be renamed using simple rules like replacing characters or adding prefixes, and then execute the changes safely.

## ✨ Features

- 📁 **Scan folders** recursively or in a single directory
- 👀 **Preview changes** before applying them
- 🔄 **Bulk rename files** with multiple renaming strategies:
  - Replace characters or patterns
  - Add prefixes or suffixes
  - Remove characters
  - Number files sequentially
- ⏮️ **Undo operations** - revert your last batch operation
- 🎨 **Rich terminal interface** with color-coded previews
- 🔒 **Safe operations** with confirmation prompts
- 📝 **Operation history** tracking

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

fileninja rename --path ./photos --replace "IMG " "photo_" --replace " " "_" --yes
```

### Example 2: Add date prefix

```bash
# Before: report.pdf, summary.pdf
# After: 2025-11-08_report.pdf, 2025-11-08_summary.pdf

fileninja rename --path ./documents --prefix "2025-11-08_"
```

### Example 3: Organize downloads

```bash
# Preview changes first
fileninja preview --path ~/Downloads --replace " " "-" --lowercase

# Apply if satisfied
fileninja rename --path ~/Downloads --replace " " "-" --lowercase
```

## 🛠️ Command Reference

### `fileninja scan`

Scan a directory and display all files.

**Options:**
- `--path TEXT` - Path to scan (default: current directory)
- `--recursive / --no-recursive` - Scan subdirectories (default: False)
- `--pattern TEXT` - Filter files by pattern (e.g., "*.txt")

### `fileninja preview`

Preview how files will be renamed without making changes.

**Options:**
- `--path TEXT` - Path to scan (default: current directory)
- `--recursive / --no-recursive` - Include subdirectories
- `--replace TEXT TEXT` - Replace text (can use multiple times)
- `--prefix TEXT` - Add prefix to filenames
- `--suffix TEXT` - Add suffix before extension
- `--remove TEXT` - Remove text from filenames
- `--lowercase` - Convert to lowercase
- `--uppercase` - Convert to uppercase
- `--pattern TEXT` - Only rename files matching pattern

### `fileninja rename`

Execute the rename operation.

**Options:** Same as preview, plus:
- `--yes / --no-yes` - Skip confirmation prompt

### `fileninja undo`

Undo the last rename operation.

### `fileninja history`

View the history of rename operations.

**Options:**
- `--limit INTEGER` - Number of operations to show (default: 10)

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
