"""Custom widgets and UI components for CHAD."""

from PyQt6.QtCore import Qt, QRect, QTimer, pyqtSignal
from PyQt6.QtGui import QColor, QFont, QPainter, QPen, QBrush
from PyQt6.QtWidgets import QWidget, QVBoxLayout, QPushButton, QLabel, QSlider


class SpeechBubble(QWidget):
    """A speech bubble widget for displaying text."""

    def __init__(self, text: str = "", parent=None):
        """Initialize speech bubble.

        Args:
            text: Text to display
            parent: Parent widget
        """
        super().__init__(parent)
        self.text = text
        self.background_color = QColor(255, 255, 200, 220)
        self.border_color = QColor(100, 100, 100)
        self.text_color = QColor(50, 50, 50)
        self.setMinimumHeight(60)
        self.setMinimumWidth(200)

    def set_text(self, text: str) -> None:
        """Set bubble text.

        Args:
            text: Text to display
        """
        self.text = text
        self.update()

    def paintEvent(self, event) -> None:
        """Paint the speech bubble.

        Args:
            event: Paint event
        """
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)

        # Draw background rectangle
        painter.fillRect(self.rect(), self.background_color)
        painter.setPen(QPen(self.border_color, 2))
        painter.drawRect(self.rect())

        # Draw tail (small triangle)
        tail_points = [(10, self.height()), (20, self.height() - 10), (0, self.height() - 10)]
        painter.drawPolygon(*zip(*tail_points))

        # Draw text
        painter.setPen(QPen(self.text_color))
        font = QFont()
        font.setPointSize(10)
        painter.setFont(font)
        painter.drawText(self.rect().adjusted(10, 10, -10, -10), Qt.TextFlag.TextWordWrap, self.text)
        painter.end()


class SettingsPanel(QWidget):
    """Settings panel for CHAD configuration."""

    settings_changed = pyqtSignal(dict)

    def __init__(self, parent=None):
        """Initialize settings panel.

        Args:
            parent: Parent widget
        """
        super().__init__(parent)
        self.init_ui()

    def init_ui(self) -> None:
        """Initialize UI elements."""
        layout = QVBoxLayout()

        # Water reminder interval
        water_label = QLabel("Water Reminder Interval (minutes):")
        self.water_slider = QSlider(Qt.Orientation.Horizontal)
        self.water_slider.setMinimum(15)
        self.water_slider.setMaximum(180)
        self.water_slider.setValue(60)
        self.water_label_value = QLabel("60")
        self.water_slider.valueChanged.connect(self.on_water_changed)

        layout.addWidget(water_label)
        layout.addWidget(self.water_slider)
        layout.addWidget(self.water_label_value)

        # Break interval
        break_label = QLabel("Break Suggestion Interval (minutes):")
        self.break_slider = QSlider(Qt.Orientation.Horizontal)
        self.break_slider.setMinimum(30)
        self.break_slider.setMaximum(300)
        self.break_slider.setValue(120)
        self.break_label_value = QLabel("120")
        self.break_slider.valueChanged.connect(self.on_break_changed)

        layout.addWidget(break_label)
        layout.addWidget(self.break_slider)
        layout.addWidget(self.break_label_value)

        # Save button
        save_button = QPushButton("Save Settings")
        save_button.clicked.connect(self.on_save_settings)
        layout.addWidget(save_button)

        self.setLayout(layout)

    def on_water_changed(self, value: int) -> None:
        """Handle water interval change.

        Args:
            value: New value
        """
        self.water_label_value.setText(str(value))

    def on_break_changed(self, value: int) -> None:
        """Handle break interval change.

        Args:
            value: New value
        """
        self.break_label_value.setText(str(value))

    def on_save_settings(self) -> None:
        """Handle save settings button."""
        settings = {
            "water_reminder_interval": self.water_slider.value(),
            "break_suggestion_interval": self.break_slider.value(),
        }
        self.settings_changed.emit(settings)
