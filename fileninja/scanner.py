"""File scanner module for discovering and listing files."""

import os
from pathlib import Path
from typing import List, Optional
import fnmatch


class FileInfo:
    """Represents a file with its metadata."""
    
    def __init__(self, path: Path):
        self.path = path
        self.name = path.name
        self.parent = path.parent
        self.extension = path.suffix
        self.stem = path.stem
        self.size = path.stat().st_size if path.exists() else 0
        
    def __repr__(self):
        return f"FileInfo({self.path})"
    
    @property
    def full_path(self) -> str:
        """Return the full absolute path as a string."""
        return str(self.path.absolute())


class FileScanner:
    """Scanner for discovering files in directories."""
    
    def __init__(self, base_path: str = "."):
        """
        Initialize the file scanner.
        
        Args:
            base_path: The base directory to scan
        """
        self.base_path = Path(base_path).resolve()
        
    def scan(
        self,
        recursive: bool = False,
        pattern: Optional[str] = None,
        exclude_dirs: Optional[List[str]] = None
    ) -> List[FileInfo]:
        """
        Scan for files in the directory.
        
        Args:
            recursive: Whether to scan subdirectories
            pattern: Glob pattern to filter files (e.g., "*.txt")
            exclude_dirs: List of directory names to exclude
            
        Returns:
            List of FileInfo objects
        """
        if not self.base_path.exists():
            raise ValueError(f"Path does not exist: {self.base_path}")
        
        if not self.base_path.is_dir():
            raise ValueError(f"Path is not a directory: {self.base_path}")
        
        exclude_dirs = exclude_dirs or ['.git', '__pycache__', 'node_modules', '.venv', 'venv']
        files = []
        
        if recursive:
            for root, dirs, filenames in os.walk(self.base_path):
                # Remove excluded directories from the walk
                dirs[:] = [d for d in dirs if d not in exclude_dirs]
                
                for filename in filenames:
                    file_path = Path(root) / filename
                    if self._matches_pattern(filename, pattern):
                        files.append(FileInfo(file_path))
        else:
            for item in self.base_path.iterdir():
                if item.is_file():
                    if self._matches_pattern(item.name, pattern):
                        files.append(FileInfo(item))
        
        return sorted(files, key=lambda f: f.name.lower())
    
    def _matches_pattern(self, filename: str, pattern: Optional[str]) -> bool:
        """
        Check if filename matches the given pattern.
        
        Args:
            filename: The filename to check
            pattern: Glob pattern (e.g., "*.txt", "image_*")
            
        Returns:
            True if matches or no pattern specified
        """
        if pattern is None:
            return True
        return fnmatch.fnmatch(filename, pattern)
    
    def get_file_count(self, recursive: bool = False, pattern: Optional[str] = None) -> int:
        """
        Get the count of files matching criteria.
        
        Args:
            recursive: Whether to count in subdirectories
            pattern: Glob pattern to filter files
            
        Returns:
            Number of matching files
        """
        return len(self.scan(recursive=recursive, pattern=pattern))
