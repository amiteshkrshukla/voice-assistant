# 🎙️ Voice Assistant - Setup & Usage Guide

## 📦 Installation

### Step 1: Install Python
Make sure you have Python 3.10+ installed:
```bash
python --version
```

### Step 2: Install Dependencies

**Option A: Using pip (Standard)**
```bash
pip install SpeechRecognition
pip install pyttsx3
pip install pyaudio
pip install pywin32
```

**Option B: If pyaudio fails (Common on Windows)**
```bash
pip install pipwin
pipwin install pyaudio
```

**Option C: Using requirements.txt**
Create a `requirements.txt` file:
```txt
SpeechRecognition==3.10.0
pyttsx3==2.90
pyaudio==0.2.13
pywin32==305
```

Then install:
```bash
pip install -r requirements.txt
```

---

## 🏗️ Project Structure

```
voice_assistant/
│
├── main.py               # Main application
├── speech_to_text.py     # Speech recognition
├── intent_parser.py      # Command understanding
├── executor.py           # Action execution
├── text_to_speech.py     # Voice feedback
├── config.py             # Configuration
└── README.md             # This file
```

---

## ⚙️ Configuration

### Customize Application Paths

Edit `config.py` to match your installed applications:

```python
APP_PATHS = {
    "brave": r"C:\Program Files\BraveSoftware\Brave-Browser\Application\brave.exe",
    "chrome": r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    # Add your apps here
}
```

### Add Custom Websites

```python
WEBSITES = {
    "chatgpt": "https://chat.openai.com",
    "youtube": "https://www.youtube.com",
    # Add your sites here
}
```

---

## 🚀 Running the Assistant

### Basic Usage

```bash
python main.py
```

### Test Individual Modules

**Test Microphone:**
```bash
python speech_to_text.py
```

**Test Intent Parser:**
```bash
python intent_parser.py
```

**Test Executor:**
```bash
python executor.py
```

**Test Text-to-Speech:**
```bash
python text_to_speech.py
```

---

## 🎯 Using the Voice Assistant

### 1. Activation
Say one of these wake words:
- **"Hey AI"**
- **"Hello AI"**

### 2. Give Command
After activation, say your command:

**English Commands:**
- "Open Brave"
- "Open Calculator"
- "Open ChatGPT"
- "Open YouTube"

**Hindi Commands:**
- "Brave kholo"
- "Calculator kholo"
- "ChatGPT kholo"
- "YouTube kholo"

**Hinglish Commands:**
- "Brave open karo"
- "ChatGPT start karo"
- "Calculator chalu karo"

### 3. Exit
Say any of these:
- "Goodbye"
- "Bye"
- "Exit"
- "Band karo"

---

## 🛠️ Troubleshooting

### Problem: Microphone not detected
**Solution:**
```python
import speech_recognition as sr
print(sr.Microphone.list_microphone_names())
```
Then update microphone index in `speech_to_text.py`

### Problem: PyAudio installation fails
**Solution:**
```bash
pip install pipwin
pipwin install pyaudio
```

### Problem: TTS voice not clear
**Solution:**
Run `python text_to_speech.py` to list voices, then change `TTS_VOICE_INDEX` in `config.py`

### Problem: Commands not recognized
**Solution:**
1. Check `DEBUG = True` in `config.py`
2. Verify what's being recognized in console
3. Add patterns to `COMMAND_PATTERNS` in `config.py`

### Problem: Application path not found
**Solution:**
Find correct path:
```bash
# For Brave
where brave
# For Chrome
where chrome
```
Update `APP_PATHS` in `config.py`

---

## 🔧 Advanced Configuration

### Change Speech Recognition Language

In `config.py`:
```python
# For Hindi
SPEECH_RECOGNITION_LANGUAGE = "hi-IN"

# For English
SPEECH_RECOGNITION_LANGUAGE = "en-US"

# For Hinglish (Hindi with English)
SPEECH_RECOGNITION_LANGUAGE = "hi-IN"  # Best for mixed
```

### Adjust Speech Timeouts

```python
SPEECH_TIMEOUT = 5  # Wait time for speech start
SPEECH_PHRASE_LIMIT = 5  # Max duration of command
```

### Customize TTS Voice

```python
# Run this to see available voices
python text_to_speech.py

# Then set index in config.py
TTS_VOICE_INDEX = 1  # Change number
```

---

## 🎨 Adding New Commands

### Step 1: Define Intent Pattern

In `config.py`, add to `COMMAND_PATTERNS`:

```python
COMMAND_PATTERNS = {
    "your_new_intent": [
        "your pattern here",
        "alternative pattern",
    ]
}
```

### Step 2: Add Parsing Logic

In `intent_parser.py`, add new check in `parse()` method:

```python
def parse(self, text):
    # Existing code...
    
    # Add your new intent
    new_result = self._extract_your_command(text)
    if new_result:
        return new_result
```

### Step 3: Add Execution Logic

In `executor.py`, add to `execute()` method:

```python
def execute(self, intent_result):
    intent = intent_result.get("intent")
    
    # Add your handler
    if intent == "your_new_intent":
        return self._your_handler()
```

---

## 📊 Performance Optimization

### Faster Recognition
```python
# In config.py
SPEECH_TIMEOUT = 3  # Reduce from 5
SPEECH_PHRASE_LIMIT = 3  # Reduce from 5
```

### Reduce Ambient Noise Calibration
```python
# In speech_to_text.py __init__
self.recognizer.adjust_for_ambient_noise(source, duration=1)  # Reduce from 2
```

### Disable Debug Output
```python
# In config.py
DEBUG = False
```

---

## 🔐 Security Best Practices

1. **Never add destructive commands** (delete, format, shutdown)
2. **Validate all paths** before execution
3. **Use subprocess safely** - avoid shell injection
4. **Don't run with admin privileges** unless necessary
5. **Review all commands** before adding to config

---

## 📈 Future Enhancements

### Planned Features
- [ ] Offline wake word detection
- [ ] AI-based intent detection (LLM)
- [ ] Multi-user profiles
- [ ] Command history
- [ ] Web API integration
- [ ] Mobile app control
- [ ] Smart home integration

### Convert to Executable

```bash
pip install pyinstaller

pyinstaller --onefile --windowed --icon=icon.ico main.py
```

### Auto-start on Boot

1. Create shortcut to `main.py`
2. Press `Win + R`
3. Type `shell:startup`
4. Place shortcut in opened folder

---

## 🐛 Reporting Issues

If you encounter bugs:
1. Set `DEBUG = True` in `config.py`
2. Run the assistant
3. Save console output
4. Note exact command used
5. Share system info (Windows version, Python version)

---

## 📝 Example Session

```
🎤 Say 'Hey AI' or 'Hello AI' to activate

[User says: "Hey AI"]
✨ ACTIVATED! Listening for command...
🔊 Speaking: हां बोलिए। Yes, I'm listening.

[User says: "Brave kholo"]
💭 Processing: brave kholo
🎯 Intent: open_app - brave
🚀 Launching: C:\Program Files\BraveSoftware\Brave-Browser\Application\brave.exe
🔊 Speaking: brave खोल रहा हूं। Opening brave.

🎤 Ready for next wake word...
```

---

## 🤝 Contributing

To contribute new features:
1. Fork the repository
2. Add your feature
3. Test thoroughly
4. Submit pull request

---

## 📄 License

MIT License - Feel free to modify and distribute

---

## 💡 Tips

- Speak clearly and at normal pace
- Wait for "I'm listening" before commanding
- Use simple, direct commands
- Check console for debug info if issues occur
- Restart assistant if microphone stops working

---

**Happy Voice Controlling! 🎉**
