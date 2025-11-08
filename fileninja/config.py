"""Configuration management for FileNinja."""

import json
from pathlib import Path
from typing import Optional, Dict, Any


class Config:
    """Configuration manager for FileNinja."""
    
    DEFAULT_CONFIG = {
        "history_file": str(Path.home() / ".fileninja_history.json"),
        "max_history_entries": 100,
        "default_recursive": False,
        "confirm_by_default": True,
        "exclude_dirs": [".git", "__pycache__", "node_modules", ".venv", "venv"],
        "exclude_patterns": [],
    }
    
    def __init__(self, config_file: Optional[str] = None):
        """
        Initialize configuration.
        
        Args:
            config_file: Path to config file (default: ~/.fileninja_config.json)
        """
        if config_file is None:
            config_file = str(Path.home() / ".fileninja_config.json")
        
        self.config_file = Path(config_file)
        self.config: Dict[str, Any] = self.DEFAULT_CONFIG.copy()
        self._load_config()
    
    def _load_config(self) -> None:
        """Load configuration from file."""
        if self.config_file.exists():
            try:
                with open(self.config_file, 'r', encoding='utf-8') as f:
                    user_config = json.load(f)
                    self.config.update(user_config)
            except Exception as e:
                print(f"Warning: Could not load config: {e}")
    
    def save_config(self) -> None:
        """Save current configuration to file."""
        try:
            with open(self.config_file, 'w', encoding='utf-8') as f:
                json.dump(self.config, f, indent=2, ensure_ascii=False)
        except Exception as e:
            print(f"Warning: Could not save config: {e}")
    
    def get(self, key: str, default: Any = None) -> Any:
        """Get a configuration value."""
        return self.config.get(key, default)
    
    def set(self, key: str, value: Any) -> None:
        """Set a configuration value."""
        self.config[key] = value
    
    def reset_to_defaults(self) -> None:
        """Reset configuration to defaults."""
        self.config = self.DEFAULT_CONFIG.copy()
        self.save_config()
