"""Renderer for CHAD's visual representation.

Handles drawing the cat, speech bubbles, and UI elements.
"""

from typing import Optional, Tuple

from PIL import Image, ImageDraw, ImageFont


class Renderer:
    """Handles all rendering for CHAD."""

    def __init__(self, width: int = 200, height: int = 200):
        """Initialize renderer.

        Args:
            width: Canvas width
            height: Canvas height
        """
        self.width = width
        self.height = height
        self.canvas: Optional[Image.Image] = None

    def create_canvas(self) -> Image.Image:
        """Create a transparent canvas.

        Returns:
            PIL Image with transparent background
        """
        return Image.new("RGBA", (self.width, self.height), (0, 0, 0, 0))

    def draw_simple_cat(
        self, canvas: Image.Image, x: int = 50, y: int = 50, color: str = "#FF9900"
    ) -> Image.Image:
        """Draw a simple tabby cat.

        Args:
            canvas: PIL Image to draw on
            x: X position
            y: Y position
            color: Hex color for cat

        Returns:
            Updated canvas
        """
        draw = ImageDraw.Draw(canvas)

        # Convert hex to RGB
        color_rgb = tuple(int(color.lstrip("#")[i : i + 2], 16) for i in (0, 2, 4))

        # Draw body (ellipse)
        body_bbox = [(x, y + 20), (x + 80, y + 80)]
        draw.ellipse(body_bbox, fill=color_rgb)

        # Draw head (circle)
        head_bbox = [(x + 40, y - 20), (x + 100, y + 40)]
        draw.ellipse(head_bbox, fill=color_rgb)

        # Draw ears (triangles - approximate with polygons)
        ear_left = [(x + 50, y - 20), (x + 45, y - 40), (x + 55, y - 25)]
        ear_right = [(x + 90, y - 20), (x + 85, y - 25), (x + 95, y - 40)]
        draw.polygon(ear_left, fill=color_rgb)
        draw.polygon(ear_right, fill=color_rgb)

        # Draw tail (arc-like shape)
        tail_bbox = [(x + 70, y + 60), (x + 120, y + 110)]
        draw.arc(tail_bbox, 0, 180, fill=color_rgb, width=8)

        return canvas

    def draw_speech_bubble(
        self, canvas: Image.Image, text: str, x: int = 10, y: int = 10, max_width: int = 150
    ) -> Image.Image:
        """Draw a speech bubble with text.

        Args:
            canvas: PIL Image to draw on
            text: Text to display
            x: X position
            y: Y position
            max_width: Maximum width of bubble

        Returns:
            Updated canvas
        """
        draw = ImageDraw.Draw(canvas)

        # Draw bubble background
        bubble_color = (255, 255, 200, 220)  # Light yellow with transparency
        text_color = (50, 50, 50, 255)  # Dark gray

        # Simple rectangle for bubble
        padding = 10
        bubble_bbox = [(x - padding, y - padding), (x + max_width + padding, y + 40 + padding)]
        draw.rectangle(bubble_bbox, fill=bubble_color, outline=(100, 100, 100, 255), width=2)

        # Draw text
        try:
            # Try to use a default font
            font = ImageFont.load_default()
        except Exception:
            font = ImageFont.load_default()

        draw.text((x, y), text, font=font, fill=text_color)

        return canvas

    def draw_energy_indicator(
        self, canvas: Image.Image, energy: float, x: int = 10, y: int = 10
    ) -> Image.Image:
        """Draw an energy/mood indicator.

        Args:
            canvas: PIL Image to draw on
            energy: Energy level (0.0-1.0)
            x: X position
            y: Y position

        Returns:
            Updated canvas
        """
        draw = ImageDraw.Draw(canvas)

        # Draw background bar
        bar_width = 50
        bar_height = 5
        bg_bbox = [(x, y), (x + bar_width, y + bar_height)]
        draw.rectangle(bg_bbox, fill=(200, 200, 200, 200))

        # Draw energy bar
        energy_width = int(bar_width * max(0, min(1, energy)))
        if energy_width > 0:
            energy_bbox = [(x, y), (x + energy_width, y + bar_height)]
            # Color changes with energy level
            if energy > 0.6:
                color = (50, 200, 50, 200)  # Green
            elif energy > 0.3:
                color = (200, 200, 50, 200)  # Yellow
            else:
                color = (200, 50, 50, 200)  # Red
            draw.rectangle(energy_bbox, fill=color)

        return canvas
