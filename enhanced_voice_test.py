import speech_recognition as sr
import pyaudio
import time

def test_voice_recognition():
    # Initialize recognizer
    r = sr.Recognizer()
    
    # Show available microphones
    print("\nAvailable audio input devices:")
    mic_list = sr.Microphone.list_microphone_names()
    for i, mic_name in enumerate(mic_list):
        print(f"{i}: {mic_name}")
    
    # Use the default microphone
    mic = sr.Microphone()
    
    print("\nVoice Recognition Test")
    print("====================")
    
    with mic as source:
        print("\n1. Adjusting for ambient noise (be quiet for 2 seconds)...")
        r.adjust_for_ambient_noise(source, duration=2)
        
        print("\n2. Testing voice levels (speak normally for 3 seconds)...")
        print("   Speak now!")
        
        # Listen for audio with a 3-second timeout
        start_time = time.time()
        audio = r.listen(source, timeout=3, phrase_time_limit=3)
        
        print("\n3. Analyzing your voice...")
        
        try:
            # Try Google's speech recognition
            print("\nTrying Google Speech Recognition...")
            text = r.recognize_google(audio)
            print(f"Success! Google heard: \"{text}\"")
            
        except sr.UnknownValueError:
            print("Google Speech Recognition could not understand audio")
        except sr.RequestError as e:
            print(f"Could not request results from Google Speech Recognition; {e}")
        
        try:
            # Try Sphinx as an alternative
            print("\nTrying Sphinx...")
            text = r.recognize_sphinx(audio)
            print(f"Sphinx heard: \"{text}\"")
        except sr.UnknownValueError:
            print("Sphinx could not understand audio")
        except sr.RequestError as e:
            print(f"Sphinx error; {e}")
    
    print("\nTroubleshooting Tips:")
    print("1. Make sure you're speaking clearly and at a normal volume")
    print("2. Try moving closer to the microphone")
    print("3. Reduce background noise")
    print("4. Check if your microphone is not muted in system settings")
    print("5. Try a different microphone if available")

if __name__ == "__main__":
    test_voice_recognition()
