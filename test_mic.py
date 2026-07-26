import speech_recognition as sr
import pyaudio

def test_microphone():
    # Initialize the recognizer
    recognizer = sr.Recognizer()
    
    print("Testing microphone...")
    print("Please speak something after the prompt...")
    
    try:
        # Use the default microphone as the audio source
        with sr.Microphone() as source:
            # Adjust for ambient noise
            print("Adjusting for ambient noise, please wait...")
            recognizer.adjust_for_ambient_noise(source, duration=2)
            
            # Listen for audio input
            print("Speak now!")
            audio = recognizer.listen(source, timeout=5, phrase_time_limit=5)
            
            # Try to recognize the speech
            try:
                text = recognizer.recognize_google(audio)
                print(f"I heard: {text}")
            except sr.UnknownValueError:
                print("Sorry, I couldn't understand what you said.")
            except sr.RequestError as e:
                print(f"Could not request results from Google Speech Recognition service; {e}")
                
    except Exception as e:
        print(f"Error: {e}")
    
    print("\nMicrophone test complete.")

if __name__ == "__main__":
    test_microphone()
