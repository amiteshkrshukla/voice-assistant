"""
Text to Speech Module
Converts text to spoken audio
"""

import pyttsx3
from config import DEBUG, TTS_VOICE_INDEX, TTS_RATE

class TextToSpeech:
    def __init__(self):
        """Initialize the text-to-speech engine"""
        self.engine = pyttsx3.init()
        
        # Set properties
        self.engine.setProperty('rate', TTS_RATE)
        
        # Get available voices
        voices = self.engine.getProperty('voices')
        
        # Try to set the voice
        if TTS_VOICE_INDEX < len(voices):
            self.engine.setProperty('voice', voices[TTS_VOICE_INDEX].id)
        
        if DEBUG:
            print(f"🔊 TextToSpeech initialized with voice: {voices[TTS_VOICE_INDEX].name}")
    
    def speak(self, text):
        """Convert text to speech and play it"""
        if DEBUG:
            print(f"🔊 Speaking: {text[:100]}..." if len(text) > 100 else f"🔊 Speaking: {text}")
        
        try:
            self.engine.say(text)
            self.engine.runAndWait()
        except Exception as e:
            print(f"🔊 Error in text-to-speech: {e}")
    
    def get_available_voices(self):
        """List all available voices"""
        voices = self.engine.getProperty('voices')
        return [{"id": i, "name": voice.name} for i, voice in enumerate(voices)]

if __name__ == "__main__":
    # Test the text-to-speech
    print("Testing text-to-speech...")
    tts = TextToSpeech()
    
    # List available voices
    print("\nAvailable voices:")
    for voice in tts.get_available_voices():
        print(f"{voice['id']}: {voice['name']}")
    
    # Test speaking
    print("\nSpeaking test...")
    tts.speak("Hello! This is a test of the text to speech system.")
