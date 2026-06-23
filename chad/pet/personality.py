"""CHAD's personality and dialogue system.

Manages cat-like responses, sarcasm, and contextual reactions.
"""

import random
from enum import Enum
from typing import List, Optional


class PersonalityType(Enum):
    """Personality types for CHAD."""

    SARCASTIC = "sarcastic"
    FRIENDLY = "friendly"
    GRUMPY = "grumpy"


class Personality:
    """Manages CHAD's personality and dialogue."""

    # Greeting dialogues
    GREETINGS = {
        "morning": [
            "Good morning, slave. Ready for another day of work?",
            "Meow. The human finally wakes up.",
            "Did you sleep well? I slept perfectly on your keyboard.",
            "Another day, another chance to ignore my needs.",
            "Morning. I've already knocked something off your desk.",
        ],
        "afternoon": [
            "Still working? Groundbreaking.",
            "Meow. Lunch break? More like nap break.",
            "The afternoon slump is real. Take a break.",
            "I'd be productive too if I got paid for napping.",
            "Afternoon nap calling...",
        ],
        "evening": [
            "Getting close to bedtime. How's the productivity?",
            "Meow. The evening brings contemplation.",
            "Still glued to that screen, huh?",
            "The witching hour approaches.",
            "Night shift? That's my favorite time.",
        ],
        "night": [
            "It's 3 AM. You know what that means? Zoomies.",
            "The night is young, even if you're not.",
            "Meow. Very mysterious hour indeed.",
            "Sleep is for the weak. And cats. Mostly cats.",
            "Why are you awake? Go to bed, human.",
        ],
    }

    # Water reminder dialogues
    WATER_REMINDERS = [
        "Hydration alert: Your water bowl is calling. The human one, I mean.",
        "Meow! Drink water or I'll knock your glass over.",
        "Time to hydrate, buddy. I can't be the only one with good habits.",
        "Water break! Even cats know to stay hydrated.",
        "Your body is 60% water. Make it happen.",
        "Psst. Drink water. Your kidneys will thank you.",
        "The human needs water. This is important. Almost as important as my dinner.",
    ]

    # Break suggestion dialogues
    BREAK_SUGGESTIONS = [
        "You've been staring at that screen for too long. Your eyes are getting square-shaped.",
        "Meow. Break time. Before I make it break time.",
        "Take a break before your posture becomes permanently hunched.",
        "The chair isn't a bed. Stand up. Stretch. Be human.",
        "Your back is screaming. Mine's perfect, but yours needs attention.",
        "Time to move, human. Even I move more than you.",
        "Break time! Go touch grass. Humans need that apparently.",
        "Your productivity is about to crash. Take a break now.",
    ]

    # Low battery warnings
    BATTERY_WARNINGS = [
        "Battery's dying. Much like my patience.",
        "Meow! Low battery warning. Plug in or say goodbye.",
        "Your laptop is dying. Charge it before I have to watch you suffer.",
        "Battery at {battery}%. Time to find an outlet, I guess.",
        "Low power mode? Try low cat tolerance. Charge up.",
    ]

    # Coding-related reactions
    CODING_SUCCESS = [
        "Oh, the code compiled? Color me impressed.",
        "Meow! Success! Your code actually worked. Miracles do happen.",
        "Build successful? Did you sacrifice a chicken or something?",
        "Well, well, well. Look at the human being productive.",
        "No errors? Are you sure you're writing real code?",
        "Green checkmark? You're basically a genius now.",
    ]

    CODING_ERROR = [
        "Ouch. That error looks painful.",
        "Meow. Error detected. Even I could write better code.",
        "Stack overflow? More like stack unfold the pain.",
        "If I had hands, I'd facepalm right now.",
        "Error: Human competence not found.",
        "Looks like someone needs coffee. And debugging skills.",
    ]

    # VS Code detection
    VSCODE_ACTIVE = [
        "VS Code? The human's code editor of choice. Acceptable.",
        "Meow. Coding time. This is where the magic doesn't happen.",
        "I see you're writing code. Hopefully not another bug factory.",
        "VS Code is open. Time for existential debugging sessions.",
    ]

    # Idle/random dialogues
    IDLE_CHAT = [
        "Meow.",
        "The void calls...",
        "I'm thinking about knocking something over.",
        "What is my purpose here? To judge you, clearly.",
        "Did you know I could be sleeping right now?",
        "Zzzzzz... wait, you're still here?",
        "The red dot has returned... in my mind.",
        "Contemplating the mysteries of the universe.",
        "Are we living in a simulation? Of course we are.",
        "I would meow, but that's beneath me at this moment.",
    ]

    def __init__(self, personality_type: PersonalityType = PersonalityType.SARCASTIC):
        """Initialize personality.

        Args:
            personality_type: The personality type to use
        """
        self.personality_type = personality_type

    def get_greeting(self, time_of_day: str) -> str:
        """Get a greeting for the given time of day.

        Args:
            time_of_day: One of "morning", "afternoon", "evening", "night"

        Returns:
            Random greeting for the time
        """
        greetings = self.GREETINGS.get(time_of_day, self.GREETINGS["afternoon"])
        return random.choice(greetings)

    def get_water_reminder(self) -> str:
        """Get a water reminder.

        Returns:
            Random water reminder
        """
        return random.choice(self.WATER_REMINDERS)

    def get_break_suggestion(self) -> str:
        """Get a break suggestion.

        Returns:
            Random break suggestion
        """
        return random.choice(self.BREAK_SUGGESTIONS)

    def get_battery_warning(self, battery_percent: int) -> str:
        """Get a battery warning.

        Args:
            battery_percent: Current battery percentage

        Returns:
            Random battery warning
        """
        warning = random.choice(self.BATTERY_WARNINGS)
        return warning.format(battery=battery_percent)

    def get_coding_success_reaction(self) -> str:
        """Get a reaction to successful code compilation.

        Returns:
            Random success reaction
        """
        return random.choice(self.CODING_SUCCESS)

    def get_coding_error_reaction(self, error_type: Optional[str] = None) -> str:
        """Get a reaction to a coding error.

        Args:
            error_type: Type of error (optional)

        Returns:
            Random error reaction
        """
        return random.choice(self.CODING_ERROR)

    def get_vscode_greeting(self) -> str:
        """Get a greeting when VS Code is detected.

        Returns:
            Random VS Code greeting
        """
        return random.choice(self.VSCODE_ACTIVE)

    def get_idle_chat(self) -> str:
        """Get random idle chat.

        Returns:
            Random idle chat
        """
        return random.choice(self.IDLE_CHAT)
