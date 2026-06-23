"""Monitor system battery status.

Tracks battery percentage and alerts on low battery.
"""

from typing import Optional

import psutil


class BatteryMonitor:
    """Monitors system battery status."""

    def __init__(self, warning_threshold: int = 20):
        """Initialize battery monitor.

        Args:
            warning_threshold: Battery percentage to trigger warning
        """
        self.warning_threshold = warning_threshold
        self.last_warning_level = 100

    def get_battery_percent(self) -> Optional[int]:
        """Get current battery percentage.

        Returns:
            Battery percentage (0-100), or None if not available
        """
        try:
            battery = psutil.sensors_battery()
            if battery:
                return int(battery.percent)
        except Exception:
            pass
        return None

    def is_charging(self) -> Optional[bool]:
        """Check if device is currently charging.

        Returns:
            True if charging, False if discharging, None if unable to determine
        """
        try:
            battery = psutil.sensors_battery()
            if battery:
                return battery.power_plugged
        except Exception:
            pass
        return None

    def should_warn(self) -> bool:
        """Check if battery warning should be shown.

        Returns:
            True if warning should be displayed
        """
        battery_percent = self.get_battery_percent()
        is_charging = self.is_charging()

        if battery_percent is None or is_charging:
            return False

        # Warn if battery drops below threshold and hasn't warned at this level
        if battery_percent <= self.warning_threshold and battery_percent < self.last_warning_level:
            self.last_warning_level = battery_percent
            return True

        # Reset if charging
        if is_charging:
            self.last_warning_level = 100

        return False

    def get_time_remaining(self) -> Optional[int]:
        """Get estimated time remaining on battery.

        Returns:
            Estimated seconds remaining, or None if unable to determine
        """
        try:
            battery = psutil.sensors_battery()
            if battery and battery.secsleft > 0:
                return int(battery.secsleft)
        except Exception:
            pass
        return None
