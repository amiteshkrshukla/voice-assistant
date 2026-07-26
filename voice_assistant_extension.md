# 🔧 Extension Guide - Adding New Commands

## 📚 Table of Contents
1. [Adding Simple Application Commands](#adding-simple-application-commands)
2. [Adding Website Commands](#adding-website-commands)
3. [Adding System Commands](#adding-system-commands)
4. [Adding Complex Commands](#adding-complex-commands)
5. [Integration with External APIs](#integration-with-external-apis)

---

## 🎯 Adding Simple Application Commands

### Example: Adding VS Code

**Step 1: Add to config.py**
```python
APP_PATHS = {
    # Existing apps...
    "vscode": r"C:\Program Files\Microsoft VS Code\Code.exe",
    "code": r"C:\Program Files\Microsoft VS Code\Code.exe",  # Alias
}
```

**Step 2: Test**
```python
python main.py
# Say: "Hey AI"
# Say: "Open VS Code" or "VS Code kholo"
```

That's it! The existing system handles the rest.

---

## 🌐 Adding Website Commands

### Example: Adding Twitter/X

**Step 1: Add to config.py**
```python
WEBSITES = {
    # Existing sites...
    "twitter": "https://twitter.com",
    "x": "https://x.com",
}
```

**Step 2: Test**
```python
# Say: "Open Twitter" or "Twitter kholo"
```

---

## ⚙️ Adding System Commands

### Example: Volume Control

**Step 1: Add intent to config.py**
```python
COMMAND_PATTERNS = {
    # Existing patterns...
    "volume_up": [
        "volume up",
        "volume badhao",
        "increase volume",
        "awaz badhao",
    ],
    "volume_down": [
        "volume down",
        "volume kam karo",
        "decrease volume",
        "awaz kam karo",
    ],
}
```

**Step 2: Add parsing logic to intent_parser.py**
```python
def parse(self, text):
    # ... existing code ...
    
    # Check for volume commands
    if self._matches_pattern(text, self.patterns.get("volume_up", [])):
        return {
            "intent": "volume_up",
            "entity": None,
            "confidence": 0.95,
            "original_text": text
        }
    
    if self._matches_pattern(text, self.patterns.get("volume_down", [])):
        return {
            "intent": "volume_down",
            "entity": None,
            "confidence": 0.95,
            "original_text": text
        }
```

**Step 3: Add execution logic to executor.py**
```python
# Import at top
from ctypes import cast, POINTER
from comtypes import CLSCTX_ALL
from pycaw.pycaw import AudioUtilities, IAudioEndpointVolume

class Executor:
    def __init__(self):
        # ... existing code ...
        self._init_volume_control()
    
    def _init_volume_control(self):
        """Initialize volume control (Windows only)"""
        try:
            devices = AudioUtilities.GetSpeakers()
            interface = devices.Activate(
                IAudioEndpointVolume._iid_, CLSCTX_ALL, None)
            self.volume = cast(interface, POINTER(IAudioEndpointVolume))
        except:
            self.volume = None
    
    def execute(self, intent_result):
        # ... existing code ...
        
        if intent == "volume_up":
            return self._change_volume(increase=True)
        
        elif intent == "volume_down":
            return self._change_volume(increase=False)
    
    def _change_volume(self, increase=True):
        """Change system volume"""
        if not self.volume:
            return {
                "success": False,
                "message": "Volume control not available"
            }
        
        try:
            current = self.volume.GetMasterVolumeLevelScalar()
            new_volume = min(1.0, current + 0.1) if increase else max(0.0, current - 0.1)
            self.volume.SetMasterVolumeLevelScalar(new_volume, None)
            
            action = "बढ़ा रहा हूं। Increasing" if increase else "कम कर रहा हूं। Decreasing"
            return {
                "success": True,
                "message": f"Volume {action}"
            }
        except Exception as e:
            return {
                "success": False,
                "message": "Error changing volume"
            }
```

**Step 4: Install required package**
```bash
pip install pycaw comtypes
```

---

## 🎨 Adding Complex Commands

### Example: Taking Screenshots

**Step 1: Add intent to config.py**
```python
COMMAND_PATTERNS = {
    # Existing patterns...
    "take_screenshot": [
        "take screenshot",
        "screenshot lo",
        "capture screen",
        "screen capture karo",
        "photo lo screen ka",
    ],
}
```

**Step 2: Add parsing logic to intent_parser.py**
```python
def parse(self, text):
    # ... existing code ...
    
    if self._matches_pattern(text, self.patterns.get("take_screenshot", [])):
        return {
            "intent": "take_screenshot",
            "entity": None,
            "confidence": 0.95,
            "original_text": text
        }
```

**Step 3: Add execution to executor.py**
```python
import pyautogui
from datetime import datetime
import os

class Executor:
    def execute(self, intent_result):
        # ... existing code ...
        
        if intent == "take_screenshot":
            return self._take_screenshot()
    
    def _take_screenshot(self):
        """Take a screenshot and save it"""
        try:
            # Create screenshots folder if not exists
            screenshots_dir = os.path.join(os.path.expanduser("~"), "Pictures", "Screenshots")
            os.makedirs(screenshots_dir, exist_ok=True)
            
            # Generate filename with timestamp
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"screenshot_{timestamp}.png"
            filepath = os.path.join(screenshots_dir, filename)
            
            # Take screenshot
            screenshot = pyautogui.screenshot()
            screenshot.save(filepath)
            
            return {
                "success": True,
                "message": f"स्क्रीनशॉट लिया। Screenshot saved to {filename}"
            }
        
        except Exception as e:
            return {
                "success": False,
                "message": "Screenshot लेने में समस्या। Error taking screenshot."
            }
```

**Step 4: Install required package**
```bash
pip install pyautogui pillow
```

---

## 🌟 Integration with External APIs

### Example: Getting Weather Information

**Step 1: Add intent to config.py**
```python
COMMAND_PATTERNS = {
    # Existing patterns...
    "get_weather": [
        "what's the weather",
        "weather kya hai",
        "mausam kya hai",
        "tell me weather",
        "weather batao",
    ],
}
```

**Step 2: Add parsing logic to intent_parser.py**
```python
def parse(self, text):
    # ... existing code ...
    
    if self._matches_pattern(text, self.patterns.get("get_weather", [])):
        return {
            "intent": "get_weather",
            "entity": None,
            "confidence": 0.95,
            "original_text": text
        }
```

**Step 3: Add API integration to executor.py**
```python
import requests

class Executor:
    def __init__(self):
        # ... existing code ...
        # Get API key from environment or config
        self.weather_api_key = os.getenv("WEATHER_API_KEY", "your_api_key_here")
    
    def execute(self, intent_result):
        # ... existing code ...
        
        if intent == "get_weather":
            return self._get_weather()
    
    def _get_weather(self):
        """Get current weather information"""
        try:
            # Using OpenWeatherMap API (free tier)
            city = "Banjar"  # From user location
            url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={self.weather_api_key}&units=metric"
            
            response = requests.get(url, timeout=5)
            
            if response.status_code == 200:
                data = response.json()
                temp = data['main']['temp']
                description = data['weather'][0]['description']
                
                return {
                    "success": True,
                    "message": f"Temperature is {temp} degrees with {description}"
                }
            else:
                return {
                    "success": False,
                    "message": "Weather information not available"
                }
        
        except Exception as e:
            return {
                "success": False,
                "message": "Error getting weather"
            }
```

**Step 4: Install required package**
```bash
pip install requests
```

---

## 🔄 Adding Context-Aware Commands

### Example: "Play music" with Last Played Context

**Step 1: Add state tracking to main.py**
```python
class VoiceAssistant:
    def __init__(self):
        # ... existing code ...
        self.context = {
            "last_app_opened": None,
            "last_website_visited": None,
            "last_command": None,
        }
```

**Step 2: Update context in executor.py**
```python
def execute(self, intent_result):
    # ... existing code ...
    
    # Update context
    if intent == "open_app":
        self.context["last_app_opened"] = entity
    elif intent == "open_website":
        self.context["last_website_visited"] = entity
    
    self.context["last_command"] = intent
```

**Step 3: Use context for follow-up commands**
```python
COMMAND_PATTERNS = {
    "repeat_last": [
        "repeat",
        "again",
        "do it again",
        "phir se karo",
    ],
}

# In intent_parser.py
def parse(self, text):
    if self._matches_pattern(text, self.patterns.get("repeat_last", [])):
        return {
            "intent": "repeat_last",
            "entity": None,
            "confidence": 0.9,
            "original_text": text
        }
```

---

## 🎯 Advanced: AI-Powered Intent Detection

For more flexible command understanding, integrate an LLM:

```python
# In intent_parser.py
import anthropic

class IntentParser:
    def __init__(self):
        # ... existing code ...
        self.use_ai = True
        self.client = anthropic.Anthropic(api_key="your_key")
    
    def parse_with_ai(self, text):
        """Use Claude to understand intent"""
        prompt = f"""
        Analyze this voice command and return JSON:
        Command: "{text}"
        
        Available intents:
        - open_app (entity: app name)
        - open_website (entity: site name)
        - volume_up
        - volume_down
        - take_screenshot
        - close_assistant
        
        Return only JSON: {{"intent": "...", "entity": "...", "confidence": 0.0-1.0}}
        """
        
        try:
            response = self.client.messages.create(
                model="claude-sonnet-4-20250514",
                max_tokens=1000,
                messages=[{"role": "user", "content": prompt}]
            )
            
            # Parse AI response
            import json
            result = json.loads(response.content[0].text)
            return result
        
        except:
            # Fallback to pattern matching
            return None
```

---

## 📝 Quick Reference Template

When adding a new command, follow this checklist:

```
☐ 1. Add patterns to config.py (COMMAND_PATTERNS)
☐ 2. Add parsing logic to intent_parser.py (parse method)
☐ 3. Add execution logic to executor.py (execute method)
☐ 4. Add response message (bilingual)
☐ 5. Install any required packages
☐ 6. Test with multiple variations
☐ 7. Document in README
```

---

## 🐛 Testing Your Extensions

Create a test script:

```python
# test_new_command.py
from intent_parser import IntentParser
from executor import Executor

parser = IntentParser()
executor = Executor()

# Test commands
test_commands = [
    "your new command",
    "alternative phrasing",
    "hindi version",
]

for cmd in test_commands:
    print(f"\nTesting: {cmd}")
    intent = parser.parse(cmd)
    print(f"Intent: {intent}")
    
    if intent:
        result = executor.execute(intent)
        print(f"Result: {result}")
```

---

## 💡 Best Practices

1. **Always add bilingual support** (Hindi + English)
2. **Handle errors gracefully** (network failures, missing apps)
3. **Provide clear feedback** (both success and failure)
4. **Test edge cases** (typos, variations)
5. **Keep commands short and natural**
6. **Document all new features**
7. **Use existing patterns** when possible

---

## 🚀 Ready-to-Use Command Templates

Copy and customize these templates:

### Template 1: Simple App Launcher
```python
# config.py
APP_PATHS = {
    "your_app": r"C:\Path\To\Your\App.exe",
}
```

### Template 2: System Command
```python
# intent_parser.py
if self._matches_pattern(text, ["your trigger"]):
    return {"intent": "your_intent", "entity": None, "confidence": 0.9}

# executor.py
if intent == "your_intent":
    return self._your_handler()

def _your_handler(self):
    try:
        # Your code here
        return {"success": True, "message": "Success message"}
    except:
        return {"success": False, "message": "Error message"}
```

### Template 3: API Integration
```python
def _api_command(self):
    try:
        response = requests.get("your_api_url", timeout=5)
        data = response.json()
        return {"success": True, "message": f"Data: {data}"}
    except:
        return {"success": False, "message": "API error"}
```

---

**Happy Extending! 🎉**
