"""Renaming engine with various renaming strategies."""

from pathlib import Path
from typing import List, Tuple, Optional, Callable
import re


class RenameRule:
    """Base class for rename rules."""
    
    def apply(self, filename: str) -> str:
        """
        Apply the rule to a filename.
        
        Args:
            filename: The original filename
            
        Returns:
            The transformed filename
        """
        raise NotImplementedError


class ReplaceRule(RenameRule):
    """Replace text in filenames."""
    
    def __init__(self, old_text: str, new_text: str, case_sensitive: bool = True):
        self.old_text = old_text
        self.new_text = new_text
        self.case_sensitive = case_sensitive
    
    def apply(self, filename: str) -> str:
        if self.case_sensitive:
            return filename.replace(self.old_text, self.new_text)
        else:
            pattern = re.compile(re.escape(self.old_text), re.IGNORECASE)
            return pattern.sub(self.new_text, filename)


class PrefixRule(RenameRule):
    """Add a prefix to filenames."""
    
    def __init__(self, prefix: str):
        self.prefix = prefix
    
    def apply(self, filename: str) -> str:
        return f"{self.prefix}{filename}"


class SuffixRule(RenameRule):
    """Add a suffix before the file extension."""
    
    def __init__(self, suffix: str):
        self.suffix = suffix
    
    def apply(self, filename: str) -> str:
        path = Path(filename)
        stem = path.stem
        extension = path.suffix
        return f"{stem}{self.suffix}{extension}"


class RemoveRule(RenameRule):
    """Remove specific text from filenames."""
    
    def __init__(self, text: str):
        self.text = text
    
    def apply(self, filename: str) -> str:
        return filename.replace(self.text, "")


class CaseRule(RenameRule):
    """Change the case of filenames."""
    
    def __init__(self, mode: str = "lower"):
        """
        Initialize case rule.
        
        Args:
            mode: 'lower', 'upper', or 'title'
        """
        self.mode = mode
    
    def apply(self, filename: str) -> str:
        path = Path(filename)
        stem = path.stem
        extension = path.suffix
        
        if self.mode == "lower":
            stem = stem.lower()
        elif self.mode == "upper":
            stem = stem.upper()
        elif self.mode == "title":
            stem = stem.title()
        
        return f"{stem}{extension}"


class NumberingRule(RenameRule):
    """Add sequential numbers to filenames."""
    
    def __init__(self, start: int = 1, digits: int = 3, separator: str = "_"):
        self.counter = start - 1  # Will be incremented before first use
        self.digits = digits
        self.separator = separator
    
    def apply(self, filename: str) -> str:
        self.counter += 1
        path = Path(filename)
        stem = path.stem
        extension = path.suffix
        number = str(self.counter).zfill(self.digits)
        return f"{stem}{self.separator}{number}{extension}"


class RenameOperation:
    """Represents a single file rename operation."""
    
    def __init__(self, original_path: Path, new_name: str):
        self.original_path = original_path
        self.new_name = new_name
        self.new_path = original_path.parent / new_name
        
    @property
    def will_change(self) -> bool:
        """Check if the rename will actually change the filename."""
        return self.original_path.name != self.new_name
    
    def __repr__(self):
        return f"RenameOperation({self.original_path.name} -> {self.new_name})"


class RenameEngine:
    """Engine for applying rename rules to files."""
    
    def __init__(self):
        self.rules: List[RenameRule] = []
    
    def add_rule(self, rule: RenameRule) -> None:
        """Add a rename rule to the engine."""
        self.rules.append(rule)
    
    def clear_rules(self) -> None:
        """Clear all rules."""
        self.rules = []
    
    def preview(self, files: List) -> List[RenameOperation]:
        """
        Preview how files will be renamed.
        
        Args:
            files: List of FileInfo objects
            
        Returns:
            List of RenameOperation objects
        """
        operations = []
        
        for file_info in files:
            new_name = file_info.name
            
            # Apply all rules in sequence
            for rule in self.rules:
                new_name = rule.apply(new_name)
            
            operations.append(RenameOperation(file_info.path, new_name))
        
        return operations
    
    def execute(self, operations: List[RenameOperation], dry_run: bool = False, on_conflict: str = "skip") -> List[Tuple[Path, Path]]:
        """
        Execute the rename operations.
        
        Args:
            operations: List of RenameOperation objects
            dry_run: If True, don't actually rename files
            on_conflict: How to handle conflicts ("skip", "number", "abort")
            
        Returns:
            List of tuples (old_path, new_path) for successful renames
        """
        results = []
        conflict_counter = {}
        
        for op in operations:
            if not op.will_change:
                continue
            
            if not dry_run:
                try:
                    new_path = op.new_path
                    
                    # Check if target already exists
                    if new_path.exists():
                        if on_conflict == "skip":
                            print(f"Warning: {new_path} already exists, skipping...")
                            continue
                        elif on_conflict == "number":
                            # Add number to make unique
                            stem = new_path.stem
                            ext = new_path.suffix
                            parent = new_path.parent
                            counter = conflict_counter.get(str(new_path), 1)
                            
                            while new_path.exists():
                                new_path = parent / f"{stem}_{counter}{ext}"
                                counter += 1
                            
                            conflict_counter[str(op.new_path)] = counter
                        elif on_conflict == "abort":
                            print(f"Error: {new_path} already exists, aborting...")
                            return results  # Return what we've done so far
                    
                    op.original_path.rename(new_path)
                    results.append((op.original_path, new_path))
                except Exception as e:
                    print(f"Error renaming {op.original_path}: {e}")
            else:
                results.append((op.original_path, op.new_path))
        
        return results
    
    def validate_operations(self, operations: List[RenameOperation], on_conflict: str = "skip") -> Tuple[bool, List[str]]:
        """
        Validate rename operations for potential issues.
        
        Args:
            operations: List of RenameOperation objects
            on_conflict: How conflicts will be handled ("skip", "number", "abort")
            
        Returns:
            Tuple of (is_valid, list of error messages)
        """
        errors = []
        new_names = {}
        
        for op in operations:
            if not op.will_change:
                continue
            
            # Check for invalid characters in filename
            invalid_chars = '<>:"|?*'
            if any(char in op.new_name for char in invalid_chars):
                errors.append(f"Invalid characters in: {op.new_name}")
            
            # Check for duplicate target names (unless numbering will handle it)
            if on_conflict != "number":
                if op.new_name in new_names:
                    errors.append(f"Duplicate target name: {op.new_name}")
                else:
                    new_names[op.new_name] = op.original_path
            
            # Check for empty filenames
            if not op.new_name or op.new_name.strip() == "":
                errors.append(f"Empty filename for: {op.original_path.name}")
        
        return len(errors) == 0, errors
