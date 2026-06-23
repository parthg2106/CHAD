"""Main window for CHAD application.

Handles the main UI and window management.
"""

import sys
from typing import Optional

from PyQt6.QtCore import Qt, QTimer, QRect, pyqtSignal, QSize
from PyQt6.QtGui import QColor, QImage, QPixmap, QPainter
from PyQt6.QtWidgets import QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QPushButton, QLabel

from chad.config import config
from chad.pet.animation import Animation, AnimationState
from chad.pet.personality import Personality, PersonalityType
from chad.ui.widgets import SpeechBubble, SettingsPanel


class ChadWindow(QMainWindow):
    """Main application window for CHAD."""

    pet_clicked = pyqtSignal()
    request_settings = pyqtSignal()

    def __init__(self):
        """Initialize main window."""
        super().__init__()
        self.setWindowTitle("CHAD - Virtual Desktop Pet")
        self.setGeometry(100, 100, 400, 400)
        self.setStyleSheet("background-color: rgba(0, 0, 0, 0);")

        # Make window transparent and always on top
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)
        self.setWindowFlags(
            Qt.WindowType.FramelessWindowHint
            | Qt.WindowType.WindowStaysOnTopHint
            | Qt.WindowType.Tool
        )

        # Initialize components
        self.animation = Animation(config.get("animation_speed", 1.0))
        personality_level = config.get("personality_level", "sarcastic")
        self.personality = Personality(
            PersonalityType(personality_level) if personality_level in ["sarcastic", "friendly", "grumpy"] else PersonalityType.SARCASTIC
        )

        self.speech_bubble: Optional[SpeechBubble] = None
        self.speech_timer: Optional[QTimer] = None

        # Setup UI
        self.setup_ui()

        # Timer for animations
        self.animation_timer = QTimer()
        self.animation_timer.timeout.connect(self.update_animation)
        self.animation_timer.start(16)  # ~60 FPS

    def setup_ui(self) -> None:
        """Setup the UI."""
        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        layout = QVBoxLayout(central_widget)
        layout.setContentsMargins(0, 0, 0, 0)

        # Settings button
        settings_button = QPushButton("⚙")
        settings_button.setMaximumWidth(40)
        settings_button.clicked.connect(self.on_settings_clicked)
        layout.addWidget(settings_button)

        central_widget.setLayout(layout)

    def on_settings_clicked(self) -> None:
        """Handle settings button click."""
        self.request_settings.emit()

    def show_speech(self, text: str, duration_ms: int = 3000) -> None:
        """Show a speech bubble.

        Args:
            text: Text to display
            duration_ms: How long to show (milliseconds)
        """
        if self.speech_bubble is None:
            self.speech_bubble = SpeechBubble(text)
            # Position above the pet
            self.speech_bubble.setGeometry(50, 10, 300, 80)
            self.speech_bubble.setParent(self)
        else:
            self.speech_bubble.set_text(text)

        self.speech_bubble.show()

        # Auto-hide after duration
        if self.speech_timer is not None:
            self.speech_timer.stop()

        self.speech_timer = QTimer()
        self.speech_timer.setSingleShot(True)
        self.speech_timer.timeout.connect(self.hide_speech)
        self.speech_timer.start(duration_ms)

    def hide_speech(self) -> None:
        """Hide the speech bubble."""
        if self.speech_bubble is not None:
            self.speech_bubble.hide()

    def set_animation_state(self, state: AnimationState) -> None:
        """Set the animation state.

        Args:
            state: New animation state
        """
        self.animation.set_state(state)

    def update_animation(self) -> None:
        """Update animation frame."""
        self.animation.update(0.016)  # 16ms for ~60 FPS
        self.update()

    def paintEvent(self, event) -> None:
        """Paint the window.

        Args:
            event: Paint event
        """
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)

        # Draw simple cat
        painter.drawText(
            self.rect(), Qt.AlignmentFlag.AlignCenter, f"Current: {self.animation.current_state.value}"
        )

    def mousePressEvent(self, event) -> None:
        """Handle mouse press.

        Args:
            event: Mouse event
        """
        self.pet_clicked.emit()
        self.animation.set_state(AnimationState.REACTING)
        self.show_speech(self.personality.get_idle_chat())

    def closeEvent(self, event) -> None:
        """Handle window close.

        Args:
            event: Close event
        """
        self.animation_timer.stop()
        if self.speech_timer is not None:
            self.speech_timer.stop()
        super().closeEvent(event)
