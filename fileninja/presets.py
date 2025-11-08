"""Preset management for common rename patterns."""
import json
from pathlib import Path
from typing import Dict, List, Optional
from dataclasses import dataclass, asdict


@dataclass
class PresetRule:
    """Represents a single rename rule in a preset."""
    type: str  # replace, prefix, suffix, remove, lowercase, uppercase, number
    params: Dict  # Parameters for the rule
    
    def to_dict(self):
        return asdict(self)
    
    @staticmethod
    def from_dict(data: Dict):
        return PresetRule(type=data['type'], params=data['params'])


@dataclass
class Preset:
    """Represents a saved rename preset."""
    name: str
    description: str
    rules: List[PresetRule]
    pattern: Optional[str] = None
    
    def to_dict(self):
        return {
            'name': self.name,
            'description': self.description,
            'pattern': self.pattern,
            'rules': [rule.to_dict() for rule in self.rules]
        }
    
    @staticmethod
    def from_dict(data: Dict):
        rules = [PresetRule.from_dict(r) for r in data['rules']]
        return Preset(
            name=data['name'],
            description=data['description'],
            rules=rules,
            pattern=data.get('pattern')
        )


class PresetManager:
    """Manages saving and loading of rename presets."""
    
    def __init__(self, config_dir: Optional[Path] = None):
        """
        Initialize preset manager.
        
        Args:
            config_dir: Directory to store presets (defaults to ~/.fileninja)
        """
        if config_dir is None:
            config_dir = Path.home() / ".fileninja"
        
        self.config_dir = config_dir
        self.presets_file = config_dir / "presets.json"
        self._ensure_config_dir()
    
    def _ensure_config_dir(self):
        """Ensure config directory exists."""
        self.config_dir.mkdir(parents=True, exist_ok=True)
    
    def save_preset(self, preset: Preset) -> None:
        """
        Save a preset.
        
        Args:
            preset: Preset to save
        """
        presets = self.load_all_presets()
        
        # Update or add preset
        presets[preset.name] = preset.to_dict()
        
        # Write to file
        with open(self.presets_file, 'w', encoding='utf-8') as f:
            json.dump(presets, f, indent=2)
    
    def load_preset(self, name: str) -> Optional[Preset]:
        """
        Load a preset by name.
        
        Args:
            name: Name of the preset
            
        Returns:
            Preset object or None if not found
        """
        presets = self.load_all_presets()
        
        if name in presets:
            return Preset.from_dict(presets[name])
        
        return None
    
    def load_all_presets(self) -> Dict:
        """
        Load all presets.
        
        Returns:
            Dictionary of preset name -> preset data
        """
        if not self.presets_file.exists():
            return {}
        
        with open(self.presets_file, 'r', encoding='utf-8') as f:
            return json.load(f)
    
    def delete_preset(self, name: str) -> bool:
        """
        Delete a preset.
        
        Args:
            name: Name of the preset to delete
            
        Returns:
            True if preset was deleted, False if not found
        """
        presets = self.load_all_presets()
        
        if name in presets:
            del presets[name]
            
            with open(self.presets_file, 'w', encoding='utf-8') as f:
                json.dump(presets, f, indent=2)
            
            return True
        
        return False
    
    def list_presets(self) -> List[Preset]:
        """
        List all presets.
        
        Returns:
            List of Preset objects
        """
        presets = self.load_all_presets()
        return [Preset.from_dict(data) for data in presets.values()]
    
    def create_builtin_presets(self) -> None:
        """Create helpful built-in presets."""
        builtins = [
            Preset(
                name="clean-spaces",
                description="Replace spaces with underscores and lowercase",
                rules=[
                    PresetRule(type="replace", params={"old": " ", "new": "_"}),
                    PresetRule(type="lowercase", params={})
                ]
            ),
            Preset(
                name="clean-photos",
                description="Organize photo files: remove IMG prefix, add photo_ prefix, lowercase",
                pattern="*.jpg",
                rules=[
                    PresetRule(type="replace", params={"old": "IMG_", "new": ""}),
                    PresetRule(type="replace", params={"old": "IMG ", "new": ""}),
                    PresetRule(type="prefix", params={"text": "photo_"}),
                    PresetRule(type="lowercase", params={}),
                    PresetRule(type="number", params={"start": 1, "digits": 3})
                ]
            ),
            Preset(
                name="clean-docs",
                description="Organize document files: replace spaces, lowercase, add doc_ prefix",
                pattern="*.{txt,doc,docx,pdf}",
                rules=[
                    PresetRule(type="replace", params={"old": " ", "new": "_"}),
                    PresetRule(type="lowercase", params={}),
                    PresetRule(type="prefix", params={"text": "doc_"})
                ]
            ),
            Preset(
                name="date-prefix",
                description="Add today's date as prefix (YYYY-MM-DD_)",
                rules=[
                    PresetRule(type="prefix", params={"text": "date_prefix_placeholder"})
                ]
            )
        ]
        
        for preset in builtins:
            self.save_preset(preset)
