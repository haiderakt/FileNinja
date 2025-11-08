# FileNinja Tests

This directory contains unit tests for FileNinja.

## Running Tests

### Install pytest
```bash
pip install pytest
```

### Run all tests
```bash
python -m pytest tests/ -v
```

### Run specific test file
```bash
python -m pytest tests/test_fileninja.py -v
```

### Run with coverage
```bash
pip install pytest-cov
python -m pytest tests/ --cov=fileninja --cov-report=html
```

## Test Structure

- `test_fileninja.py` - Main test suite covering:
  - FileScanner functionality
  - Rename rules (Replace, Prefix, Suffix, etc.)
  - RenameEngine operations
  - HistoryManager functionality
