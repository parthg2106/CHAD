# CHAD - Virtual Desktop Cat Pet

CHAD is an interactive Windows desktop application featuring a virtual tabby cat that lives on your screen. Inspired by real tabby cat behavior, CHAD provides companionship while helping you maintain healthy computing habits.

## Features

- **Always-On-Top Desktop Window**: Transparent window that stays visible on your desktop
- **Rich Animations**: Sitting, sleeping, walking, stretching, tail flicking, curiosity, and more
- **Smart Monitoring**: 
  - Tracks active computer usage
  - Reminds you to drink water every hour
  - Suggests breaks after long sessions
  - Monitors battery percentage and reacts to low battery
- **Developer Integration**:
  - Detects active coding applications (VS Code, IntelliJ, Eclipse, PyCharm)
  - Reacts to successful program execution
  - Responds to common coding errors with humor
- **Natural Dialogue**: Speech bubbles with cat-like, sarcastic personality
- **Auto-Start**: Launch automatically when Windows starts
- **Welcome Greetings**: Welcomes you when laptop is opened
- **Customizable Settings**:
  - Reminder intervals
  - Personality settings
  - Animation preferences
- **Persistent Storage**: Local settings saved and restored

## Architecture

```
CHAD/
├── chad/
│   ├── __init__.py
│   ├── main.py                 # Entry point
│   ├── config.py              # Configuration management
│   ├── ui/
│   │   ├── __init__.py
│   │   ├── main_window.py     # Main PyQt6 window
│   │   └── widgets.py         # Custom UI components
│   ├── pet/
│   │   ├── __init__.py
│   │   ├── animation.py       # Animation system
│   │   ├── behavior.py        # Pet behavior logic
│   │   ├── renderer.py        # Drawing/rendering
│   │   └── personality.py     # Dialogue and responses
│   ├── monitoring/
│   │   ├── __init__.py
│   │   ├── activity_monitor.py    # Usage tracking
│   │   ├── battery_monitor.py     # Battery monitoring
│   │   ├── app_detector.py        # Coding app detection
│   │   └── system_events.py       # System event handling
│   └── utils/
│       ├── __init__.py
│       └── helpers.py         # Utility functions
├── resources/
│   ├── settings.json          # Default settings
│   └── assets/               # Sprite sheets and images
├── requirements.txt
├── setup.py
└── README.md
```

## Requirements

- Python 3.9+
- Windows 10/11
- PyQt6
- psutil
- pywin32

## Installation

1. Clone the repository
2. Install dependencies: `pip install -r requirements.txt`
3. Run: `python -m chad.main`

## Development

This project uses a modular architecture for easy extension and maintenance. Key modules:

- **Animation System**: Handles sprite-based animations and state transitions
- **Behavior Engine**: Manages pet reactions and idle behaviors
- **Monitoring System**: Tracks system events, battery, and application activity
- **UI Layer**: PyQt6-based rendering and window management

## Configuration

Settings are stored in `~/.chad/settings.json` and include:
- Reminder intervals
- Personality traits
- Animation speed
- Behavior preferences

## License

MIT License