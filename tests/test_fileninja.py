"""
Unit tests for FileNinja components.

Run with: python -m pytest tests/test_fileninja.py
"""

import pytest
from pathlib import Path
import tempfile
import shutil

from fileninja.scanner import FileScanner, FileInfo
from fileninja.renamer import (
    RenameEngine,
    ReplaceRule,
    PrefixRule,
    SuffixRule,
    RemoveRule,
    CaseRule,
    NumberingRule
)
from fileninja.history import HistoryManager


class TestFileScanner:
    """Tests for FileScanner."""
    
    def test_scan_basic(self, tmp_path):
        """Test basic file scanning."""
        # Create test files
        (tmp_path / "file1.txt").touch()
        (tmp_path / "file2.pdf").touch()
        (tmp_path / "file3.jpg").touch()
        
        scanner = FileScanner(str(tmp_path))
        files = scanner.scan()
        
        assert len(files) == 3
        assert all(isinstance(f, FileInfo) for f in files)
    
    def test_scan_with_pattern(self, tmp_path):
        """Test scanning with pattern filter."""
        (tmp_path / "file1.txt").touch()
        (tmp_path / "file2.txt").touch()
        (tmp_path / "file3.pdf").touch()
        
        scanner = FileScanner(str(tmp_path))
        txt_files = scanner.scan(pattern="*.txt")
        
        assert len(txt_files) == 2
        assert all(f.extension == ".txt" for f in txt_files)
    
    def test_scan_recursive(self, tmp_path):
        """Test recursive scanning."""
        (tmp_path / "file1.txt").touch()
        subdir = tmp_path / "subdir"
        subdir.mkdir()
        (subdir / "file2.txt").touch()
        
        scanner = FileScanner(str(tmp_path))
        
        # Non-recursive
        files = scanner.scan(recursive=False)
        assert len(files) == 1
        
        # Recursive
        files = scanner.scan(recursive=True)
        assert len(files) == 2


class TestRenameRules:
    """Tests for rename rules."""
    
    def test_replace_rule(self):
        """Test ReplaceRule."""
        rule = ReplaceRule(" ", "_")
        assert rule.apply("my file.txt") == "my_file.txt"
    
    def test_prefix_rule(self):
        """Test PrefixRule."""
        rule = PrefixRule("new_")
        assert rule.apply("file.txt") == "new_file.txt"
    
    def test_suffix_rule(self):
        """Test SuffixRule."""
        rule = SuffixRule("_backup")
        assert rule.apply("file.txt") == "file_backup.txt"
    
    def test_remove_rule(self):
        """Test RemoveRule."""
        rule = RemoveRule("IMG ")
        assert rule.apply("IMG 001.jpg") == "001.jpg"
    
    def test_case_rule_lower(self):
        """Test CaseRule with lowercase."""
        rule = CaseRule("lower")
        assert rule.apply("MyFile.TXT") == "myfile.TXT"
    
    def test_case_rule_upper(self):
        """Test CaseRule with uppercase."""
        rule = CaseRule("upper")
        assert rule.apply("myfile.txt") == "MYFILE.txt"
    
    def test_numbering_rule(self):
        """Test NumberingRule."""
        rule = NumberingRule(start=1, digits=3)
        assert rule.apply("file.txt") == "file_001.txt"
        assert rule.apply("file.txt") == "file_002.txt"
        assert rule.apply("file.txt") == "file_003.txt"


class TestRenameEngine:
    """Tests for RenameEngine."""
    
    def test_engine_single_rule(self, tmp_path):
        """Test engine with single rule."""
        (tmp_path / "my file.txt").touch()
        
        scanner = FileScanner(str(tmp_path))
        files = scanner.scan()
        
        engine = RenameEngine()
        engine.add_rule(ReplaceRule(" ", "_"))
        
        operations = engine.preview(files)
        assert len(operations) == 1
        assert operations[0].new_name == "my_file.txt"
    
    def test_engine_multiple_rules(self, tmp_path):
        """Test engine with multiple rules."""
        (tmp_path / "My File.txt").touch()
        
        scanner = FileScanner(str(tmp_path))
        files = scanner.scan()
        
        engine = RenameEngine()
        engine.add_rule(ReplaceRule(" ", "_"))
        engine.add_rule(CaseRule("lower"))
        engine.add_rule(PrefixRule("doc_"))
        
        operations = engine.preview(files)
        assert operations[0].new_name == "doc_my_file.txt"
    
    def test_validate_operations(self, tmp_path):
        """Test operation validation."""
        (tmp_path / "file1.txt").touch()
        (tmp_path / "file2.txt").touch()
        
        scanner = FileScanner(str(tmp_path))
        files = scanner.scan()
        
        # Create duplicate names
        engine = RenameEngine()
        engine.add_rule(ReplaceRule("file1", "same"))
        engine.add_rule(ReplaceRule("file2", "same"))
        
        operations = engine.preview(files)
        is_valid, errors = engine.validate_operations(operations)
        
        assert not is_valid
        assert len(errors) > 0


class TestHistoryManager:
    """Tests for HistoryManager."""
    
    def test_add_entry(self, tmp_path):
        """Test adding history entry."""
        history_file = tmp_path / "history.json"
        history = HistoryManager(str(history_file))
        
        operations = [
            (Path("old1.txt"), Path("new1.txt")),
            (Path("old2.txt"), Path("new2.txt"))
        ]
        
        history.add_entry(operations, "Test operation")
        
        last_entry = history.get_last_entry()
        assert last_entry is not None
        assert len(last_entry.operations) == 2
        assert last_entry.description == "Test operation"
    
    def test_get_entries(self, tmp_path):
        """Test getting history entries."""
        history_file = tmp_path / "history.json"
        history = HistoryManager(str(history_file))
        
        # Add multiple entries
        for i in range(5):
            operations = [(Path(f"old{i}.txt"), Path(f"new{i}.txt"))]
            history.add_entry(operations, f"Operation {i}")
        
        entries = history.get_entries(limit=3)
        assert len(entries) == 3
        # Should be in reverse order (newest first)
        assert entries[0].description == "Operation 4"


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
