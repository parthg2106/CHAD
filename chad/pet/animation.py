"""Animation system for CHAD.

Handles sprite-based animations and state transitions.
"""

from enum import Enum
from typing import Dict, List, Tuple


class AnimationState(Enum):
    """Animation states for CHAD."""

    IDLE = "idle"
    SITTING = "sitting"
    SLEEPING = "sleeping"
    WALKING_LEFT = "walking_left"
    WALKING_RIGHT = "walking_right"
    STRETCHING = "stretching"
    TAIL_FLICKING = "tail_flicking"
    CURIOUS = "curious"
    JUMPING = "jumping"
    GROOMING = "grooming"
    REACTING = "reacting"


class Animation:
    """Manages animation states and transitions."""

    # Frame counts for each animation
    ANIMATION_FRAMES: Dict[AnimationState, int] = {
        AnimationState.IDLE: 4,
        AnimationState.SITTING: 2,
        AnimationState.SLEEPING: 3,
        AnimationState.WALKING_LEFT: 6,
        AnimationState.WALKING_RIGHT: 6,
        AnimationState.STRETCHING: 5,
        AnimationState.TAIL_FLICKING: 4,
        AnimationState.CURIOUS: 3,
        AnimationState.JUMPING: 4,
        AnimationState.GROOMING: 5,
        AnimationState.REACTING: 3,
    }

    # Frame durations (milliseconds per frame)
    ANIMATION_DURATIONS: Dict[AnimationState, int] = {
        AnimationState.IDLE: 200,
        AnimationState.SITTING: 250,
        AnimationState.SLEEPING: 600,
        AnimationState.WALKING_LEFT: 100,
        AnimationState.WALKING_RIGHT: 100,
        AnimationState.STRETCHING: 150,
        AnimationState.TAIL_FLICKING: 120,
        AnimationState.CURIOUS: 200,
        AnimationState.JUMPING: 120,
        AnimationState.GROOMING: 150,
        AnimationState.REACTING: 200,
    }

    def __init__(self, animation_speed: float = 1.0):
        """Initialize animation system.

        Args:
            animation_speed: Speed multiplier for animations (1.0 = normal)
        """
        self.animation_speed = animation_speed
        self.current_state = AnimationState.IDLE
        self.current_frame = 0
        self.frame_time_elapsed = 0.0
        self.is_playing = True

    def set_state(self, new_state: AnimationState) -> None:
        """Change animation state.

        Args:
            new_state: New animation state
        """
        if new_state != self.current_state:
            self.current_state = new_state
            self.current_frame = 0
            self.frame_time_elapsed = 0.0

    def update(self, delta_time: float) -> None:
        """Update animation frame.

        Args:
            delta_time: Time elapsed since last update (seconds)
        """
        if not self.is_playing:
            return

        # Get duration for current animation
        duration = self.ANIMATION_DURATIONS.get(self.current_state, 200)
        adjusted_duration = duration / self.animation_speed

        self.frame_time_elapsed += delta_time * 1000  # Convert to milliseconds

        if self.frame_time_elapsed >= adjusted_duration:
            self.frame_time_elapsed = 0.0
            self.current_frame += 1

            # Loop animation
            max_frames = self.ANIMATION_FRAMES.get(self.current_state, 4)
            if self.current_frame >= max_frames:
                self.current_frame = 0

    def get_current_frame(self) -> int:
        """Get current animation frame.

        Returns:
            Current frame index
        """
        return self.current_frame

    def get_frame_rect(self, frame_width: int, frame_height: int) -> Tuple[int, int, int, int]:
        """Get the rectangle for the current frame in sprite sheet.

        Args:
            frame_width: Width of each frame
            frame_height: Height of each frame

        Returns:
            Tuple of (x, y, width, height) in sprite sheet
        """
        frame = self.get_current_frame()
        x = frame * frame_width
        y = 0
        return (x, y, frame_width, frame_height)

    def pause(self) -> None:
        """Pause animation."""
        self.is_playing = False

    def resume(self) -> None:
        """Resume animation."""
        self.is_playing = True
