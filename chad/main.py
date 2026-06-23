"""Main entry point for CHAD.

Initializes the application and starts the main event loop.
"""

import sys
from typing import Optional

from PyQt6.QtCore import QTimer, pyqtSlot
from PyQt6.QtWidgets import QApplication, QDialog, QVBoxLayout, QLabel

from chad.config import config
from chad.monitoring.activity_monitor import ActivityMonitor
from chad.monitoring.battery_monitor import BatteryMonitor
from chad.monitoring.app_detector import AppDetector
from chad.monitoring.system_events import SystemEventDetector, SystemEvent
from chad.pet.behavior import BehaviorEngine
from chad.pet.personality import Personality, PersonalityType
from chad.ui.main_window import ChadWindow
from chad.ui.widgets import SettingsPanel
from chad.utils.helpers import set_windows_startup, get_time_of_day


class ChadApplication:
    """Main application controller."""

    def __init__(self):
        """Initialize the application."""
        self.app = QApplication(sys.argv)
        self.window = ChadWindow()
        self.settings_dialog: Optional[QDialog] = None

        # Initialize monitoring systems
        self.activity_monitor = ActivityMonitor(
            break_interval_minutes=config.get("break_suggestion_interval", 120),
            water_interval_minutes=config.get("water_reminder_interval", 60),
        )
        self.battery_monitor = BatteryMonitor(
            warning_threshold=config.get("battery_warning_threshold", 20)
        )
        self.app_detector = AppDetector(monitored_apps=config.get("monitored_apps", []))
        self.system_events = SystemEventDetector()
        self.behavior_engine = BehaviorEngine()

        # Setup auto-start if enabled
        if config.get("auto_start", True):
            set_windows_startup("CHAD", True)

        # Connect signals
        self.window.request_settings.connect(self.show_settings)
        self.window.pet_clicked.connect(self.on_pet_clicked)

        # Setup monitoring timer
        self.monitor_timer = QTimer()
        self.monitor_timer.timeout.connect(self.monitor_systems)
        self.monitor_timer.start(1000)  # Check every second

        # Welcome the user
        self.welcome_user()

    def welcome_user(self) -> None:
        """Welcome the user when application starts."""
        if config.get("welcome_greeting", True):
            time_of_day = get_time_of_day()
            greeting = self.window.personality.get_greeting(time_of_day)
            self.window.show_speech(greeting, duration_ms=4000)

    @pyqtSlot()
    def monitor_systems(self) -> None:
        """Monitor system events and activity."""
        # Check for system events
        events = self.system_events.detect_events()
        for event in events:
            self.handle_system_event(event)

        # Check water reminder
        if self.activity_monitor.should_remind_water():
            reminder = self.window.personality.get_water_reminder()
            self.window.show_speech(reminder)
            self.activity_monitor.record_water()

        # Check break suggestion
        if self.activity_monitor.should_suggest_break():
            suggestion = self.window.personality.get_break_suggestion()
            self.window.show_speech(suggestion)
            self.activity_monitor.record_break()

        # Check battery
        if self.battery_monitor.should_warn():
            battery_percent = self.battery_monitor.get_battery_percent()
            warning = self.window.personality.get_battery_warning(battery_percent or 0)
            self.window.show_speech(warning)

        # Update behavior
        if self.behavior_engine.should_change_behavior():
            next_behavior = self.behavior_engine.get_next_idle_behavior()
            self.window.set_animation_state(next_behavior)

    def handle_system_event(self, event: SystemEvent) -> None:
        """Handle a system event.

        Args:
            event: The system event to handle
        """
        if event == SystemEvent.SCREEN_UNLOCKED:
            greeting = self.window.personality.get_greeting(get_time_of_day())
            self.window.show_speech(greeting)
        elif event == SystemEvent.SESSION_START:
            if config.get("welcome_greeting", True):
                greeting = self.window.personality.get_greeting(get_time_of_day())
                self.window.show_speech(greeting, duration_ms=4000)

    @pyqtSlot()
    def on_pet_clicked(self) -> None:
        """Handle pet being clicked."""
        chat = self.window.personality.get_idle_chat()
        self.window.show_speech(chat)

    @pyqtSlot()
    def show_settings(self) -> None:
        """Show settings dialog."""
        if self.settings_dialog is None:
            self.settings_dialog = QDialog(self.window)
            self.settings_dialog.setWindowTitle("CHAD Settings")
            layout = QVBoxLayout()

            settings_panel = SettingsPanel()
            settings_panel.settings_changed.connect(self.on_settings_changed)
            layout.addWidget(settings_panel)

            self.settings_dialog.setLayout(layout)
            self.settings_dialog.setGeometry(200, 200, 400, 300)

        self.settings_dialog.show()

    @pyqtSlot(dict)
    def on_settings_changed(self, settings: dict) -> None:
        """Handle settings change.

        Args:
            settings: New settings dictionary
        """
        config.update(settings)
        # Update monitors with new intervals
        self.activity_monitor.break_interval = (
            config.get("break_suggestion_interval", 120) * 60
        )
        self.activity_monitor.water_interval = config.get("water_reminder_interval", 60) * 60

    def run(self) -> int:
        """Run the application.

        Returns:
            Application exit code
        """
        self.window.show()
        return self.app.exec()


def main() -> None:
    """Main entry point."""
    app = ChadApplication()
    sys.exit(app.run())


if __name__ == "__main__":
    main()
