import sounddevice as sd
import numpy as np
import keyboard

# Parameters
fs = 44100  # Sample rate
channels = 1  # Mono audio
duration = 10  # Maximum duration in seconds
filename = '../output.wav'  # Filename to save the recording

# Prepare the recorder
recorder = sd.rec(int(duration * fs), samplerate=fs, channels=channels)
recording = False


def on_press(event):
    global recording
    if event.name == 'r':
        print("Recording started...")
        recording = True
        sd.wait()  # Wait for the recording to finish if it's already in progress


def on_release(event):
    global recording
    if event.name == 'r':
        recording = False
        print("Recording stopped.")
        sd.stop()
        # Save the recording
        sd.write(filename, recorder, fs)
        print(f"File saved as {filename}")


# Register the keyboard events
keyboard.on_press(on_press)
keyboard.on_release(on_release)

print("Press and hold the 'r' key to start recording, release to stop.")

try:
    while True:
        if recording:
            sd.wait()
        else:
            sd.stop()
except KeyboardInterrupt:
    print("\nRecording finished: 'output.wav'")
finally:
    keyboard.unhook_all()
