# Changelog

All notable changes to FileNinja will be documented in this file.

## [1.0.0] - 2025-11-08

### Initial Release

#### Features
- ✨ **File Scanning**
  - Scan directories for files
  - Recursive and non-recursive modes
  - Pattern-based filtering (glob patterns)
  - Automatic exclusion of common directories (.git, node_modules, etc.)

- 🔄 **Bulk Renaming**
  - Replace text in filenames
  - Add prefixes and suffixes
  - Remove unwanted text
  - Change case (lowercase, uppercase)
  - Sequential numbering
  - Multiple rules can be chained together

- 👀 **Preview Mode**
  - See exactly what will change before executing
  - Validation of rename operations
  - Detection of duplicate target names
  - Detection of invalid characters

- ⏮️ **Undo Functionality**
  - Revert the last batch operation
  - Safe restoration of original filenames
  - Automatic conflict detection

- 📊 **Rich Terminal UI**
  - Color-coded file listings
  - Beautiful tables for previews
  - Progress indicators
  - Clear status messages

- 📝 **Operation History**
  - Automatic tracking of all operations
  - Timestamped operation log
  - View history of past operations
  - JSON-based storage

- ⚙️ **Configuration**
  - Customizable settings
  - User preferences storage
  - Default exclusion patterns

#### Commands
- `fileninja scan` - Scan and list files
- `fileninja preview` - Preview rename operations
- `fileninja rename` - Execute rename operations
- `fileninja undo` - Undo last operation
- `fileninja history` - View operation history
- `fileninja version` - Show version information

#### Technical Details
- Built with Python 3.7+
- CLI powered by Typer
- Rich terminal UI with color support
- Cross-platform (Windows, macOS, Linux)
- Comprehensive test suite
- Well-documented codebase

#### Documentation
- Comprehensive README
- Quick start guide
- Example usage patterns
- Full API documentation
- Interactive demo script

### Notes
- First stable release
- Tested on Windows 10/11
- Ready for production use

---

## Future Roadmap

### Planned Features
- [ ] Regular expression support for advanced pattern matching
- [ ] Template-based renaming
- [ ] Date/time formatting in filenames
- [ ] Batch undo (multiple operations)
- [ ] Configuration profiles
- [ ] Plugin system for custom rules
- [ ] Interactive mode for selective renaming
- [ ] File metadata extraction (EXIF, ID3, etc.)
- [ ] Dry-run statistics
- [ ] Export/import rename configurations

### Potential Improvements
- [ ] Performance optimization for large directories
- [ ] Better error handling and recovery
- [ ] More comprehensive test coverage
- [ ] GUI version
- [ ] Integration with file managers

---

## Contributing

We welcome contributions! If you'd like to add a feature or fix a bug, please:
1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## Reporting Issues

Found a bug or have a suggestion? Please open an issue with:
- Description of the problem
- Steps to reproduce
- Expected vs actual behavior
- Your environment (OS, Python version)
