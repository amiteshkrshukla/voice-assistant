"""
Configuration file for Voice Assistant
Contains app paths, wake words, and command mappings
"""

import os

# Wake words to activate the assistant
WAKE_WORDS = ["hello ai", "hey ai", "hello a i", "hey a i"]

# Application paths (customize for your system)
APP_PATHS = {
    "brave": r"C:\Program Files\BraveSoftware\Brave-Browser\Application\brave.exe",
    "chrome": r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    "notepad": "notepad.exe",
    "calculator": "calc.exe",
    "file explorer": "explorer.exe",
    "paint": "mspaint.exe",
    "word": r"C:\Program Files\Microsoft Office\root\Office16\WINWORD.EXE",
    "excel": r"C:\Program Files\Microsoft Office\root\Office16\EXCEL.EXE",
}

# Website URLs
WEBSITES = {
    "chatgpt": "https://chat.openai.com",
    "youtube": "https://www.youtube.com",
    "google": "https://www.google.com",
    "gmail": "https://mail.google.com",
    "github": "https://github.com",
    "claude": "https://claude.ai",
}

# Command patterns for intent recognition
# Format: {intent: [list of patterns]}
COMMAND_PATTERNS = {
    # Open application commands
    "open_app": [
        "open {app}",
        "{app} kholo",
        "{app} open karo",
        "launch {app}",
        "{app} start karo",
        "start {app}",
        "{app} chalu karo",
    ],
    # Open website commands
    "open_website": [
        "open {site}",
        "{site} kholo",
        "{site} open karo",
        "go to {site}",
        "{site} par jao",
        "browse {site}",
    ],
    # System commands
    "close_assistant": [
        "goodbye",
        "bye",
        "exit",
        "quit",
        "band karo",
        "close",
        "stop",
    ],
}

# Speech recognition settings
SPEECH_RECOGNITION_LANGUAGE = "hi-IN"  # Hindi with English support
SPEECH_TIMEOUT = 5  # seconds to wait for speech
SPEECH_PHRASE_LIMIT = 5  # max seconds for a command

# Text-to-Speech settings
TTS_RATE = 150  # Words per minute
TTS_VOLUME = 1.0  # 0.0 to 1.0
TTS_VOICE_INDEX = 0  # 0 for default, change if needed

# Debug mode
DEBUG = True
