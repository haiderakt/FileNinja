"""History and undo functionality for rename operations."""

import json
from pathlib import Path
from typing import List, Dict, Optional
from datetime import datetime


class HistoryEntry:
    """Represents a single rename operation in history."""
    
    def __init__(
        self,
        timestamp: str,
        operations: List[Dict[str, str]],
        description: str = ""
    ):
        self.timestamp = timestamp
        self.operations = operations  # List of {"from": old_path, "to": new_path}
        self.description = description
    
    def to_dict(self) -> Dict:
        """Convert to dictionary for JSON serialization."""
        return {
            "timestamp": self.timestamp,
            "operations": self.operations,
            "description": self.description
        }
    
    @classmethod
    def from_dict(cls, data: Dict) -> 'HistoryEntry':
        """Create from dictionary."""
        return cls(
            timestamp=data["timestamp"],
            operations=data["operations"],
            description=data.get("description", "")
        )


class HistoryManager:
    """Manages the history of rename operations."""
    
    def __init__(self, history_file: Optional[str] = None):
        """
        Initialize the history manager.
        
        Args:
            history_file: Path to the history JSON file
        """
        if history_file is None:
            history_file = str(Path.home() / ".fileninja_history.json")
        
        self.history_file = Path(history_file)
        self.entries: List[HistoryEntry] = []
        self._load_history()
    
    def _load_history(self) -> None:
        """Load history from file."""
        if self.history_file.exists():
            try:
                with open(self.history_file, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                    self.entries = [HistoryEntry.from_dict(entry) for entry in data]
            except Exception as e:
                print(f"Warning: Could not load history: {e}")
                self.entries = []
        else:
            self.entries = []
    
    def _save_history(self) -> None:
        """Save history to file."""
        try:
            with open(self.history_file, 'w', encoding='utf-8') as f:
                data = [entry.to_dict() for entry in self.entries]
                json.dump(data, f, indent=2, ensure_ascii=False)
        except Exception as e:
            print(f"Warning: Could not save history: {e}")
    
    def add_entry(
        self,
        operations: List[tuple],
        description: str = ""
    ) -> None:
        """
        Add a new entry to history.
        
        Args:
            operations: List of (old_path, new_path) tuples
            description: Optional description of the operation
        """
        timestamp = datetime.now().isoformat()
        
        # Convert Path objects to strings
        operations_dict = [
            {
                "from": str(old_path),
                "to": str(new_path)
            }
            for old_path, new_path in operations
        ]
        
        entry = HistoryEntry(timestamp, operations_dict, description)
        self.entries.append(entry)
        
        # Keep only last 100 entries
        if len(self.entries) > 100:
            self.entries = self.entries[-100:]
        
        self._save_history()
    
    def get_last_entry(self) -> Optional[HistoryEntry]:
        """Get the most recent history entry."""
        if self.entries:
            return self.entries[-1]
        return None
    
    def get_entries(self, limit: int = 10) -> List[HistoryEntry]:
        """
        Get recent history entries.
        
        Args:
            limit: Maximum number of entries to return
            
        Returns:
            List of recent HistoryEntry objects
        """
        return self.entries[-limit:][::-1]  # Return in reverse order (newest first)
    
    def undo_last(self) -> bool:
        """
        Undo the last rename operation.
        
        Returns:
            True if successful, False otherwise
        """
        entry = self.get_last_entry()
        if not entry:
            return False
        
        success_count = 0
        errors = []
        
        # Undo in reverse order
        for op in reversed(entry.operations):
            old_path = Path(op["from"])
            new_path = Path(op["to"])
            
            try:
                # Check if the new path exists (the renamed file)
                if new_path.exists():
                    # Check if reverting would overwrite an existing file
                    if old_path.exists():
                        errors.append(f"Cannot undo: {old_path} already exists")
                        continue
                    
                    # Rename back to original name
                    new_path.rename(old_path)
                    success_count += 1
                else:
                    errors.append(f"File not found: {new_path}")
            except Exception as e:
                errors.append(f"Error undoing {new_path}: {e}")
        
        if errors:
            for error in errors:
                print(f"Warning: {error}")
        
        # Remove the entry from history if all operations were undone
        if success_count > 0:
            self.entries.pop()
            self._save_history()
            return True
        
        return False
    
    def clear_history(self) -> None:
        """Clear all history."""
        self.entries = []
        if self.history_file.exists():
            self.history_file.unlink()
