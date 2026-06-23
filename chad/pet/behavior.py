"""Pet behavior logic for CHAD.

Manages idle behaviors, reactions, and behavioral patterns.
"""

import random
import time
from typing import Callable, Optional

from .animation import AnimationState


class BehaviorEngine:
    """Manages CHAD's behaviors and reactions."""

    def __init__(self):
        """Initialize behavior engine."""
        self.idle_behaviors = [
            AnimationState.SITTING,
            AnimationState.STRETCHING,
            AnimationState.TAIL_FLICKING,
            AnimationState.GROOMING,
        ]
        self.last_behavior_time = time.time()
        self.behavior_interval = random.uniform(5, 15)  # Change behavior every 5-15 seconds
        self.current_behavior = AnimationState.IDLE

    def should_change_behavior(self) -> bool:
        """Check if it's time to change behavior.

        Returns:
            True if behavior should change
        """
        current_time = time.time()
        if current_time - self.last_behavior_time >= self.behavior_interval:
            self.last_behavior_time = current_time
            self.behavior_interval = random.uniform(5, 15)
            return True
        return False

    def get_next_idle_behavior(self) -> AnimationState:
        """Get the next idle behavior.

        Returns:
            Next animation state
        """
        return random.choice(self.idle_behaviors)

    def get_reaction_to_event(self, event_type: str) -> AnimationState:
        """Get reaction animation to an event.

        Args:
            event_type: Type of event (e.g., "click", "window_change", "error")

        Returns:
            Appropriate animation state
        """
        reactions = {
            "click": [AnimationState.CURIOUS, AnimationState.JUMPING],
            "window_change": [AnimationState.CURIOUS, AnimationState.REACTING],
            "error": [AnimationState.REACTING],
            "success": [AnimationState.JUMPING],
            "app_detected": [AnimationState.CURIOUS, AnimationState.REACTING],
        }

        possible_reactions = reactions.get(event_type, [AnimationState.REACTING])
        return random.choice(possible_reactions)

    def get_movement_behavior(self) -> AnimationState:
        """Get a movement behavior.

        Returns:
            Walking animation state
        """
        return random.choice([AnimationState.WALKING_LEFT, AnimationState.WALKING_RIGHT])

    def should_walk(self, probability: float = 0.3) -> bool:
        """Determine if pet should walk around.

        Args:
            probability: Probability of walking (0.0-1.0)

        Returns:
            True if should walk
        """
        return random.random() < probability

    def get_sleep_behavior(self) -> AnimationState:
        """Get sleep behavior.

        Returns:
            Sleep animation state
        """
        return AnimationState.SLEEPING

    def should_sleep(self, hours_active: float, probability_multiplier: float = 1.0) -> bool:
        """Determine if pet should sleep based on activity duration.

        Args:
            hours_active: How many hours the pet has been active
            probability_multiplier: Multiplier for sleep probability

        Returns:
            True if should sleep
        """
        # Increase sleep probability after longer activity
        base_probability = 0.1 * probability_multiplier
        adjusted_probability = min(0.7, base_probability * (hours_active / 2))
        return random.random() < adjusted_probability
