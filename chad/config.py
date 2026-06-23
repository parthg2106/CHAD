"""Configuration management for CHAD.

Handles loading, saving, and managing user settings and preferences.
"""

import json
import os
from pathlib import Path
from typing import Any, Dict


class Config:
    """Manages application configuration and user settings."""

    DEFAULT_SETTINGS = {
        "water_reminder_interval": 60,  # Minutes
        "break_suggestion_interval": 120,  # Minutes
        "battery_warning_threshold": 20,  # Percentage
        "animation_speed": 1.0,  # Multiplier
        "personality_level": "sarcastic",  # sarcastic, friendly, grumpy
        "auto_start": True,
        "welcome_greeting": True,
        "chat_frequency": "medium",  # low, medium, high
        "monitored_apps": [
            "Code",  # VS Code
            "idea",  # IntelliJ
            "eclipse",  # Eclipse
            "pycharm",  # PyCharm
            "visualstudio",  # Visual Studio
        ],
    }

    def __init__(self):
        """Initialize configuration manager."""
        self.config_dir = Path.home() / ".chad"
        self.config_file = self.config_dir / "settings.json"
        self.settings: Dict[str, Any] = {}
        self.load()

    def load(self) -> None:
        """Load settings from file or create defaults."""
        if self.config_file.exists():
            try:
                with open(self.config_file, "r", encoding="utf-8") as f:
                    self.settings = json.load(f)
                # Merge with defaults to ensure all keys exist
                for key, value in self.DEFAULT_SETTINGS.items():
                    if key not in self.settings:
                        self.settings[key] = value
            except (json.JSONDecodeError, IOError) as e:
                print(f"Error loading config: {e}. Using defaults.")
                self.settings = self.DEFAULT_SETTINGS.copy()
        else:
            self.settings = self.DEFAULT_SETTINGS.copy()
            self.save()

    def save(self) -> None:
        """Save current settings to file."""
        self.config_dir.mkdir(parents=True, exist_ok=True)
        try:
            with open(self.config_file, "w", encoding="utf-8") as f:
                json.dump(self.settings, f, indent=2)
        except IOError as e:
            print(f"Error saving config: {e}")

    def get(self, key: str, default: Any = None) -> Any:
        """Get a configuration value.

        Args:
            key: Configuration key
            default: Default value if key not found

        Returns:
            Configuration value or default
        """
        return self.settings.get(key, default)

    def set(self, key: str, value: Any) -> None:
        """Set a configuration value.

        Args:
            key: Configuration key
            value: Value to set
        """
        self.settings[key] = value
        self.save()

    def update(self, updates: Dict[str, Any]) -> None:
        """Update multiple settings at once.

        Args:
            updates: Dictionary of key-value pairs to update
        """
        self.settings.update(updates)
        self.save()

    def reset_to_defaults(self) -> None:
        """Reset all settings to defaults."""
        self.settings = self.DEFAULT_SETTINGS.copy()
        self.save()


# Global config instance
config = Config()
