"""Detect active coding applications.

Monitors for VS Code, IntelliJ, Eclipse, PyCharm, and other IDEs.
"""

from typing import List, Optional, Set

import psutil

from chad.utils.helpers import get_active_window_title


class AppDetector:
    """Detects active coding applications."""

    CODING_APPS = {
        "code": "VS Code",
        "idea": "IntelliJ IDEA",
        "eclipse": "Eclipse IDE",
        "pycharm": "PyCharm",
        "visualstudio": "Visual Studio",
        "sublime": "Sublime Text",
        "atom": "Atom",
        "vim": "Vim",
        "nvim": "Neovim",
        "emacs": "Emacs",
        "notepad++": "Notepad++",
    }

    def __init__(self, monitored_apps: Optional[List[str]] = None):
        """Initialize app detector.

        Args:
            monitored_apps: List of app names to monitor (lowercase)
        """
        self.monitored_apps: Set[str] = set()
        self.previous_active_app: Optional[str] = None
        self.app_detection_time: dict = {}

        if monitored_apps:
            self.monitored_apps = set(app.lower() for app in monitored_apps)
        else:
            self.monitored_apps = set(self.CODING_APPS.keys())

    def get_active_app(self) -> Optional[str]:
        """Get the currently active coding application.

        Returns:
            Name of active app, or None if none detected
        """
        window_title = get_active_window_title().lower()

        for app_key, app_name in self.CODING_APPS.items():
            if app_key in self.monitored_apps and app_key in window_title:
                return app_name

        # Also check process list
        try:
            for proc in psutil.process_iter(["name"]):
                proc_name = proc.info["name"].lower()
                for app_key, app_name in self.CODING_APPS.items():
                    if app_key in self.monitored_apps and app_key in proc_name:
                        return app_name
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            pass

        return None

    def has_app_changed(self) -> bool:
        """Check if the active app has changed.

        Returns:
            True if active app is different from last check
        """
        current_app = self.get_active_app()
        if current_app != self.previous_active_app:
            self.previous_active_app = current_app
            return True
        return False

    def is_coding_app_active(self) -> bool:
        """Check if any coding app is currently active.

        Returns:
            True if a coding app is active
        """
        return self.get_active_app() is not None

    def set_monitored_apps(self, apps: List[str]) -> None:
        """Update list of monitored apps.

        Args:
            apps: List of app names to monitor (lowercase)
        """
        self.monitored_apps = set(app.lower() for app in apps)
