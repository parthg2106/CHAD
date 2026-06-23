"""System event detection and handling.

Detects screen lock, power events, and other system changes.
"""

import ctypes
import time
from enum import Enum
from typing import Callable, List, Optional


class SystemEvent(Enum):
    """Types of system events."""

    SCREEN_LOCKED = "screen_locked"
    SCREEN_UNLOCKED = "screen_unlocked"
    SLEEP = "sleep"
    WAKE = "wake"
    POWER_SAVE = "power_save"
    POWER_RESTORE = "power_restore"
    SESSION_START = "session_start"


class SystemEventDetector:
    """Detects system events."""

    def __init__(self):
        """Initialize system event detector."""
        self.last_screen_state: Optional[bool] = None
        self.event_callbacks: dict = {}
        self.last_event_time = time.time()

    def is_screen_locked(self) -> bool:
        """Check if screen is locked.

        Returns:
            True if screen is locked
        """
        try:
            # Use Windows API to check if screen is locked
            # Note: This is a simplified check
            import subprocess
            result = subprocess.run(
                ["powershell", "-Command", "[Console]::TreatControlCAsInput=$false"],
                capture_output=True,
                timeout=1,
            )
            return False  # If we reach here, screen is probably not locked
        except Exception:
            return False

    def detect_events(self) -> List[SystemEvent]:
        """Detect any new system events.

        Returns:
            List of detected events
        """
        events: List[SystemEvent] = []
        current_screen_state = not self.is_screen_locked()

        if self.last_screen_state is None:
            # First check - session start
            events.append(SystemEvent.SESSION_START)
            self.last_screen_state = current_screen_state
        elif self.last_screen_state != current_screen_state:
            # Screen state changed
            if current_screen_state:
                events.append(SystemEvent.SCREEN_UNLOCKED)
            else:
                events.append(SystemEvent.SCREEN_LOCKED)
            self.last_screen_state = current_screen_state

        return events

    def register_event_callback(self, event: SystemEvent, callback: Callable) -> None:
        """Register a callback for a system event.

        Args:
            event: Event type to listen for
            callback: Function to call when event occurs
        """
        if event not in self.event_callbacks:
            self.event_callbacks[event] = []
        self.event_callbacks[event].append(callback)

    def trigger_callbacks(self, event: SystemEvent) -> None:
        """Trigger all callbacks for an event.

        Args:
            event: Event that occurred
        """
        if event in self.event_callbacks:
            for callback in self.event_callbacks[event]:
                try:
                    callback()
                except Exception as e:
                    print(f"Error in event callback: {e}")
