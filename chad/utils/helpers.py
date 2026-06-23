"""Helper functions and utilities for CHAD."""

import subprocess
from datetime import datetime
from typing import Optional


def get_active_window_title() -> str:
    """Get the title of the currently active window.

    Returns:
        Title of active window, or empty string if unable to determine
    """
    try:
        import ctypes
        kernel32 = ctypes.windll.kernel32
        user32 = ctypes.windll.user32

        h_focused_window = user32.GetForegroundWindow()
        length = user32.GetWindowTextLength(h_focused_window)
        if length == 0:
            return ""

        buffer = ctypes.create_unicode_buffer(length + 1)
        user32.GetWindowTextW(h_focused_window, buffer, length + 1)
        return buffer.value
    except Exception:
        return ""


def is_process_running(process_name: str) -> bool:
    """Check if a process is currently running.

    Args:
        process_name: Name of the process to check

    Returns:
        True if process is running, False otherwise
    """
    try:
        import psutil
        for proc in psutil.process_iter(["name"]):
            if process_name.lower() in proc.info["name"].lower():
                return True
        return False
    except Exception:
        return False


def format_time(seconds: int) -> str:
    """Format seconds into human-readable time.

    Args:
        seconds: Number of seconds

    Returns:
        Formatted time string (e.g., "2h 30m 15s")
    """
    hours = seconds // 3600
    minutes = (seconds % 3600) // 60
    secs = seconds % 60

    parts = []
    if hours > 0:
        parts.append(f"{hours}h")
    if minutes > 0:
        parts.append(f"{minutes}m")
    if secs > 0 or not parts:
        parts.append(f"{secs}s")

    return " ".join(parts)


def set_windows_startup(app_name: str, enabled: bool = True) -> bool:
    """Add or remove application from Windows startup.

    Args:
        app_name: Name of the application
        enabled: True to enable startup, False to disable

    Returns:
        True if successful, False otherwise
    """
    try:
        import winreg
        import sys

        startup_key_path = r"Software\Microsoft\Windows\CurrentVersion\Run"
        reg_key = winreg.OpenKey(
            winreg.HKEY_CURRENT_USER, startup_key_path, 0, winreg.KEY_SET_VALUE
        )

        if enabled:
            # Add to startup
            app_path = f'"{sys.executable}" -m chad.main'
            winreg.SetValueEx(reg_key, app_name, 0, winreg.REG_SZ, app_path)
        else:
            # Remove from startup
            try:
                winreg.DeleteValue(reg_key, app_name)
            except FileNotFoundError:
                pass

        winreg.CloseKey(reg_key)
        return True
    except Exception as e:
        print(f"Error setting startup: {e}")
        return False


def detect_coding_error(code_text: str) -> Optional[str]:
    """Detect common coding errors in text.

    Args:
        code_text: Text to analyze for errors

    Returns:
        Description of detected error, or None if no error found
    """
    error_patterns = {
        "IndentationError": ["IndentationError", "expected an indented block"],
        "SyntaxError": ["SyntaxError", "invalid syntax"],
        "NameError": ["NameError", "is not defined"],
        "TypeError": ["TypeError", "unsupported operand"],
        "KeyError": ["KeyError", "not in dictionary"],
        "ImportError": ["ImportError", "No module named"],
        "RuntimeError": ["RuntimeError", "maximum recursion"],
    }

    for error_type, patterns in error_patterns.items():
        for pattern in patterns:
            if pattern.lower() in code_text.lower():
                return error_type

    return None


def get_time_of_day() -> str:
    """Get current time of day category.

    Returns:
        One of: "morning", "afternoon", "evening", "night"
    """
    hour = datetime.now().hour
    if 5 <= hour < 12:
        return "morning"
    elif 12 <= hour < 17:
        return "afternoon"
    elif 17 <= hour < 21:
        return "evening"
    else:
        return "night"
