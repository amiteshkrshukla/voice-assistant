# Voice Assistant Configuration

# Debug mode (set to True for more detailed output)
DEBUG = True

# Wake words that activate the assistant
WAKE_WORDS = ["hey ai", "hello ai", "okay ai"]

# Text-to-Speech Settings
TTS_VOICE_INDEX = 0  # 0 for default voice, 1 for next available, etc.
TTS_RATE = 150       # Speech rate (words per minute)

# Speech Recognition Settings
LISTEN_TIMEOUT = 3       # Seconds to wait for speech to start
PHRASE_TIME_LIMIT = 5    # Maximum seconds of speech to record

# Command Patterns
COMMAND_PATTERNS = {
    # Basic commands
    "greeting": ["hello", "hi", "hey"],
    "goodbye": ["goodbye", "bye", "see you", "exit", "quit"],
    "thanks": ["thank", "thanks", "thank you"],
    
    # System commands
    "time": ["what time is it", "current time", "tell me the time"],
    "date": ["what's the date", "today's date", "what day is it"],
    "search": ["search for", "look up", "find"],
    
    # Application control
    "open_app": ["open", "launch", "start"],
    "close_app": ["close", "exit", "quit"],
    
    # Media control
    "play": ["play", "start playing"],
    "pause": ["pause", "stop playing"],
    "next": ["next", "skip"],
    "volume_up": ["volume up", "louder"],
    "volume_down": ["volume down", "quieter"],
    
    # Web browsing
    "browse": ["browse", "go to", "navigate to"],
    "scroll": ["scroll", "page"],
    
    # System control
    "shutdown": ["shutdown", "turn off"],
    "restart": ["restart", "reboot"],
    "sleep": ["sleep", "lock screen"],
}

# Application paths (update these to match your system)
APP_PATHS = {
    "chrome": r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    "notepad": r"C:\Windows\System32\notepad.exe",
    "calculator": r"C:\Windows\System32\calc.exe",
    "spotify": r"C:\Users\%USERNAME%\AppData\Roaming\Spotify\Spotify.exe",
}

# API Keys (if needed)
API_KEYS = {
    "openweathermap": "your_openweathermap_api_key_here",
    "google_search": "your_google_search_api_key_here",
}

# Other settings
LANGUAGE = "en-US"  # Language for speech recognition
TIME_ZONE = "Asia/Kolkata"  # Your timezone
