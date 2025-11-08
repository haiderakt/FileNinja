# FileNinja Quick Start Guide

## Installation

1. **Navigate to the project directory:**
   ```bash
   cd fileNinja
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Install FileNinja:**
   ```bash
   pip install -e .
   ```

4. **Verify installation:**
   ```bash
   fileninja version
   ```

## First Steps

### 1. Scan a folder
```bash
# Scan current directory
fileninja scan

# Scan a specific folder
fileninja scan --path C:\Users\YourName\Documents

# Scan recursively (include subdirectories)
fileninja scan --path C:\Users\YourName\Downloads --recursive
```

### 2. Preview changes
Before renaming files, always preview what will happen:

```bash
# Replace spaces with underscores
fileninja preview --path C:\Users\YourName\Downloads --replace " " "_"

# Add a prefix
fileninja preview --path C:\Users\YourName\Photos --prefix "vacation_"

# Combine multiple rules
fileninja preview --path C:\Users\YourName\Documents --replace " " "-" --lowercase
```

### 3. Execute the rename
Once you're satisfied with the preview:

```bash
# With confirmation prompt
fileninja rename --path C:\Users\YourName\Downloads --replace " " "_"

# Skip confirmation (use with caution!)
fileninja rename --path C:\Users\YourName\Downloads --replace " " "_" --yes
```

### 4. Undo if needed
Made a mistake? No problem!

```bash
fileninja undo
```

## Common Use Cases

### Clean up download folder
```bash
# Preview
fileninja preview --path C:\Users\YourName\Downloads --replace " " "-" --lowercase

# Execute
fileninja rename --path C:\Users\YourName\Downloads --replace " " "-" --lowercase --yes
```

### Organize photos
```bash
# Add date prefix to all photos
fileninja rename --path C:\Users\YourName\Pictures\Vacation --prefix "2025-11-08_"
```

### Batch rename with numbering
```bash
# Number all files sequentially
fileninja rename --path C:\Users\YourName\Scans --number --number-start 1 --prefix "scan_"
```

### Work with specific file types
```bash
# Only rename PDF files
fileninja rename --path C:\Users\YourName\Documents --pattern "*.pdf" --prefix "doc_"

# Only rename image files
fileninja rename --path C:\Users\YourName\Pictures --pattern "*.jpg" --suffix "_photo"
```

## Tips

1. **Always preview first**: Use `preview` before `rename` to see what will happen
2. **Use patterns**: Filter specific file types with `--pattern "*.ext"`
3. **Be careful with --yes**: The `--yes` flag skips confirmation - use it carefully
4. **Check history**: Use `fileninja history` to see past operations
5. **Undo is your friend**: If something goes wrong, `fileninja undo` can save you

## Getting Help

```bash
# General help
fileninja --help

# Help for specific commands
fileninja scan --help
fileninja preview --help
fileninja rename --help
```

## Troubleshooting

**Q: The `fileninja` command is not found**
A: Make sure you've installed the package with `pip install -e .` and that your Python Scripts folder is in your PATH.

**Q: Can I undo multiple operations?**
A: Currently, you can only undo the most recent operation. Always preview changes before applying them.

**Q: Will FileNinja rename folders?**
A: No, FileNinja only renames files, not directories.

**Q: What happens if two files would have the same name?**
A: FileNinja validates operations before executing and will show an error if duplicate names are detected.

## Next Steps

- Read the full [README.md](README.md) for detailed documentation
- Check [examples.py](examples.py) for more usage patterns
- Experiment with different combinations of rename rules
