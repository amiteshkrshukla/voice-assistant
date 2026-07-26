import speech_recognition as sr
import time

def test_microphone():
    # Initialize recognizer
    r = sr.Recognizer()
    
    # List all microphones
    print("\nAvailable microphones:")
    for i, mic_name in enumerate(sr.Microphone.list_microphone_names()):
        print(f"{i}: {mic_name}")
    
    # Use the microphone (device_index=1 for Realtek)
    with sr.Microphone(device_index=1) as source:
        print("\nAdjusting for ambient noise... (stay quiet for 2 seconds)")
        r.adjust_for_ambient_noise(source, duration=2)
        
        print("\nSpeak now! (listening for 3 seconds)")
        try:
            # Listen for audio
            audio = r.listen(source, timeout=3, phrase_time_limit=3)
            
            # Try to recognize speech
            print("\nProcessing...")
            text = r.recognize_google(audio)
            print(f"\nI heard: {text}")
            
        except sr.WaitTimeoutError:
            print("\nNo speech detected. Please speak louder or check your microphone.")
        except sr.UnknownValueError:
            print("\nCould not understand audio")
        except sr.RequestError as e:
            print(f"\nError with the speech recognition service: {e}")
        except Exception as e:
            print(f"\nAn error occurred: {e}")

if __name__ == "__main__":
    test_microphone()
    print("\nTest complete. Press Enter to exit.")
    input()
