# FileNinja Project Structure

```
fileNinja/
│
├── fileninja/                  # Main package directory
│   ├── __init__.py            # Package initialization
│   ├── main.py                # CLI application entry point (Typer commands)
│   ├── scanner.py             # File scanning functionality
│   ├── renamer.py             # Rename engine and rules
│   ├── history.py             # Operation history and undo functionality
│   ├── config.py              # Configuration management
│   └── logger.py              # Logging utilities
│
├── tests/                      # Test suite
│   ├── __init__.py
│   ├── test_fileninja.py      # Unit tests
│   └── README.md              # Test documentation
│
├── setup.py                    # Package setup configuration
├── requirements.txt            # Python dependencies
├── README.md                   # Main documentation
├── QUICKSTART.md              # Quick start guide
├── LICENSE                     # MIT License
├── .gitignore                 # Git ignore patterns
├── examples.py                # Usage examples
└── demo.py                    # Interactive demo script
```

## Module Descriptions

### `fileninja/main.py`
- CLI interface using Typer framework
- Commands: scan, preview, rename, undo, history, version
- Rich terminal UI with tables, colors, and progress indicators

### `fileninja/scanner.py`
- `FileScanner` class for discovering files
- Supports recursive scanning and pattern filtering
- Returns `FileInfo` objects with file metadata

### `fileninja/renamer.py`
- `RenameEngine` for applying rename rules
- Rule classes:
  - `ReplaceRule` - Replace text in filenames
  - `PrefixRule` - Add prefix to filenames
  - `SuffixRule` - Add suffix before extension
  - `RemoveRule` - Remove specific text
  - `CaseRule` - Change case (lower/upper/title)
  - `NumberingRule` - Add sequential numbers
- `RenameOperation` for preview and validation

### `fileninja/history.py`
- `HistoryManager` for tracking operations
- JSON-based history storage
- Undo functionality to revert last operation
- History viewing and management

### `fileninja/config.py`
- `Config` class for user preferences
- JSON-based configuration
- Default settings and customization

### `fileninja/logger.py`
- Logging setup utilities
- Console and file logging support
- Configurable log levels

## Key Features Implementation

### 1. File Scanning
- Recursive and non-recursive scanning
- Pattern-based filtering (glob patterns)
- Excluded directory support (.git, node_modules, etc.)

### 2. Rename Rules
- Multiple rules can be chained together
- Rules are applied in sequence
- Preview before execution

### 3. Safety Features
- Preview mode to see changes before applying
- Validation to detect duplicate names
- Confirmation prompts
- Undo functionality

### 4. History & Undo
- All operations are logged with timestamps
- JSON storage in user's home directory
- Can undo most recent operation
- View history of past operations

### 5. Rich Terminal UI
- Color-coded output
- Tables for file listings and previews
- Progress indicators
- Clear success/error messages

## Data Flow

```
User Command
    ↓
CLI (main.py)
    ↓
FileScanner (scanner.py) → Discover files
    ↓
RenameEngine (renamer.py) → Apply rules & validate
    ↓
Preview/Execute
    ↓
HistoryManager (history.py) → Save operation
```

## Configuration Files

### User Home Directory
- `~/.fileninja_history.json` - Operation history
- `~/.fileninja_config.json` - User configuration (optional)

## Dependencies

- **typer** - CLI framework
- **rich** - Terminal formatting and UI
- **pathlib2** - Enhanced path handling
- Standard library: json, logging, datetime, os, re, fnmatch
