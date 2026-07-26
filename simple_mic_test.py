import pyaudio
import wave
import sys

def record_audio():
    CHUNK = 1024
    FORMAT = pyaudio.paInt16
    CHANNELS = 1
    RATE = 44100
    RECORD_SECONDS = 5
    
    p = pyaudio.PyAudio()
    
    # List audio devices
    print("\nAvailable audio input devices:")
    for i in range(p.get_device_count()):
        dev = p.get_device_info_by_index(i)
        if dev['maxInputChannels'] > 0:  # Only show input devices
            print(f"Device {i}: {dev['name']} (Input channels: {dev['maxInputChannels']})")
    
    # Try to use the default input device
    try:
        stream = p.open(format=FORMAT,
                        channels=CHANNELS,
                        rate=RATE,
                        input=True,
                        frames_per_buffer=CHUNK)
        
        print("\nRecording for 5 seconds... Speak into your microphone.")
        frames = []
        
        for i in range(0, int(RATE / CHUNK * RECORD_SECONDS)):
            data = stream.read(CHUNK, exception_on_overflow=False)
            frames.append(data)
            # Print a dot to show it's recording
            sys.stdout.write('.')
            sys.stdout.flush()
        
        print("\nFinished recording.")
        
        # Stop and close the stream
        stream.stop_stream()
        stream.close()
        p.terminate()
        
        # Save the recorded data as a WAV file
        wf = wave.open('test_recording.wav', 'wb')
        wf.setnchannels(CHANNELS)
        wf.setsampwidth(p.get_sample_size(FORMAT))
        wf.setframerate(RATE)
        wf.writeframes(b''.join(frames))
        wf.close()
        
        print("Recording saved as 'test_recording.wav'")
        print("Please check if you can hear your recording.")
        
    except Exception as e:
        print(f"\nError: {e}")
        print("\nTroubleshooting steps:")
        print("1. Make sure your microphone is properly connected")
        print("2. Check if another application is using the microphone")
        print("3. Try using a different microphone if available")
        print("4. Check Windows sound settings to ensure the correct input device is selected")
        print("5. Make sure the microphone is not muted and the volume is turned up")

if __name__ == "__main__":
    record_audio()
