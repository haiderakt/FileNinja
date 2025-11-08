"""
FileNinja - Quick Start Examples

This module contains example usage patterns for FileNinja.
"""

# Example 1: Basic rename with space replacement
# Before: "my file.txt", "another file.pdf"
# After: "my_file.txt", "another_file.pdf"
# Command: fileninja rename --path ./files --replace " " "_"

# Example 2: Add prefix to organize files
# Before: "report.pdf", "summary.doc"
# After: "2025_report.pdf", "2025_summary.doc"
# Command: fileninja rename --path ./docs --prefix "2025_"

# Example 3: Clean up photo filenames with multiple rules
# Before: "IMG 001.jpg", "vacation photo.JPG"
# After: "photo_001.jpg", "photo_vacation.jpg"
# Command: fileninja rename --path ./photos --replace "IMG " "photo_" --replace " " "_" --lowercase

# Example 4: Add suffix to create backups
# Before: "config.json", "settings.yaml"
# After: "config_backup.json", "settings_backup.yaml"
# Command: fileninja rename --path ./configs --suffix "_backup"

# Example 5: Number files sequentially
# Before: "image.jpg", "photo.jpg", "picture.jpg"
# After: "image_001.jpg", "photo_002.jpg", "picture_003.jpg"
# Command: fileninja rename --path ./images --number --number-start 1 --number-digits 3

# Example 6: Preview before executing
# Step 1: Preview the changes
# Command: fileninja preview --path ./files --replace " " "-" --lowercase

# Step 2: If satisfied, execute
# Command: fileninja rename --path ./files --replace " " "-" --lowercase

# Example 7: Scan with pattern filter
# Only show/rename .txt files
# Command: fileninja scan --path ./documents --pattern "*.txt"
# Command: fileninja rename --path ./documents --pattern "*.txt" --prefix "doc_"

# Example 8: Recursive operations
# Rename files in current directory and all subdirectories
# Command: fileninja rename --path ./project --recursive --replace " " "_"

# Example 9: Undo last operation
# If you made a mistake, revert it
# Command: fileninja undo

# Example 10: Check history
# View recent rename operations
# Command: fileninja history --limit 20


if __name__ == "__main__":
    print("FileNinja Examples")
    print("==================")
    print("See the comments in this file for usage examples.")
    print("Run 'fileninja --help' for full command reference.")
