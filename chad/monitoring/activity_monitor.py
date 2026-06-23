"""Monitor user activity and computer usage.

Tracks usage time and suggests breaks.
"""

import time
from typing import Optional

import psutil


class ActivityMonitor:
    """Monitors user activity and computer usage."""

    def __init__(self, break_interval_minutes: int = 120, water_interval_minutes: int = 60):
        """Initialize activity monitor.

        Args:
            break_interval_minutes: Minutes between break suggestions
            water_interval_minutes: Minutes between water reminders
        """
        self.break_interval = break_interval_minutes * 60  # Convert to seconds
        self.water_interval = water_interval_minutes * 60
        self.session_start_time = time.time()
        self.last_break_time = time.time()
        self.last_water_time = time.time()
        self.is_active = True

    def get_session_duration(self) -> float:
        """Get how long the current session has been active.

        Returns:
            Duration in seconds
        """
        return time.time() - self.session_start_time

    def should_suggest_break(self) -> bool:
        """Check if a break should be suggested.

        Returns:
            True if break time
        """
        current_time = time.time()
        return current_time - self.last_break_time >= self.break_interval

    def should_remind_water(self) -> bool:
        """Check if user should be reminded to drink water.

        Returns:
            True if time for water reminder
        """
        current_time = time.time()
        return current_time - self.last_water_time >= self.water_interval

    def record_break(self) -> None:
        """Record that user has taken a break."""
        self.last_break_time = time.time()

    def record_water(self) -> None:
        """Record that user has had water."""
        self.last_water_time = time.time()

    def reset_session(self) -> None:
        """Reset the current session."""
        self.session_start_time = time.time()
        self.last_break_time = time.time()
        self.last_water_time = time.time()

    def get_cpu_usage(self) -> float:
        """Get current CPU usage percentage.

        Returns:
            CPU usage (0-100)
        """
        try:
            return psutil.cpu_percent(interval=0.1)
        except Exception:
            return 0.0

    def get_system_load(self) -> tuple:
        """Get system load average.

        Returns:
            Tuple of (1min, 5min, 15min) load averages
        """
        try:
            return psutil.getloadavg()
        except Exception:
            return (0.0, 0.0, 0.0)

    def is_system_idle(self, idle_threshold_seconds: int = 300) -> bool:
        """Check if system appears to be idle.

        Args:
            idle_threshold_seconds: Seconds of low activity to consider idle

        Returns:
            True if system is idle
        """
        cpu_usage = self.get_cpu_usage()
        return cpu_usage < 5.0  # Less than 5% CPU usage
