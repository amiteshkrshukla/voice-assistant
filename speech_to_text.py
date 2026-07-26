"""
Speech to Text Module
Handles voice input and converts it to text
"""

import speech_recognition as sr
from config import DEBUG

class SpeechToText:
    def __init__(self):
        """Initialize the speech recognizer"""
        self.recognizer = sr.Recognizer()
        self.microphone = sr.Microphone()
        
        # Adjust for ambient noise
        with self.microphone as source:
            self.recognizer.adjust_for_ambient_noise(source, duration=1)
        
        if DEBUG:
            print("🔊 SpeechToText initialized")
    
    def listen(self, timeout=3, phrase_time_limit=5):
        """
        Listen for audio input and convert to text
        Returns:
            str: The recognized text, or None if no speech was detected
        """
        try:
            with self.microphone as source:
                if DEBUG:
                    print("\n🎤 Listening... (speak now)")
                
                # Listen for audio
                audio = self.recognizer.listen(
                    source,
                    timeout=timeout,
                    phrase_time_limit=phrase_time_limit
                )
                
                if DEBUG:
                    print("🎤 Processing speech...")
                
                # Convert speech to text
                text = self.recognizer.recognize_google(audio)
                
                if DEBUG:
                    print(f"🎤 Heard: {text}")
                
                return text.lower()
                
        except sr.WaitTimeoutError:
            if DEBUG:
                print("🎤 No speech detected")
            return None
            
        except sr.UnknownValueError:
            if DEBUG:
                print("🎤 Could not understand audio")
            return None
            
        except sr.RequestError as e:
            print(f"🎤 Error with the speech recognition service: {e}")
            return None
        
        except Exception as e:
            print(f"🎤 Unexpected error: {e}")
            return None
    
    def listen_and_recognize(self, timeout=3, phrase_time_limit=5):
        """
        Alias for listen() method for compatibility
        """
        return self.listen(timeout, phrase_time_limit)

if __name__ == "__main__":
    # Test the speech recognition
    print("Testing speech recognition...")
    stt = SpeechToText()
    print("Speak something...")
    text = stt.listen()
    if text:
        print(f"You said: {text}")
    else:
        print("No speech detected or could not understand audio")
