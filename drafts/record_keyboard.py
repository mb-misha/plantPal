import sounddevice as sd
from scipy.io.wavfile import write
import numpy as np
from pynput import keyboard


class Recorder:

    def __init__(self, output_file='output.wav', fs=44100):
        self.output_file = output_file
        self.fs = fs
        self.recording = []
        self.is_recording = False
        self.stream = None

    def start_or_stop_recording(self, key):
        if key.char == 'r':
            if not self.is_recording:
                self.is_recording = True
                self.recording = []
                self.stream = sd.InputStream(samplerate=self.fs, channels=1, callback=self.callback)
                self.stream.start()
                print("Recording started...")
            else:
                self.is_recording = False
                self.stream.stop()
                write(self.output_file, self.fs, np.array(self.recording))  # Save the recording as a WAV file
                self.listener.stop()
                print(f"Recording stopped. File saved as '{self.output_file}'")

    def callback(self, indata, frames, time, status):
        self.recording.extend(indata.copy())



# def on_press(key):
#     try:
#         Recorder().start_or_stop_recording(key)
#     except AttributeError:
#         pass  # Special keys will raise this error

# # Create an instance of the Recorder class
# recorder = Recorder()
#
# # Create a non-blocking listener that monitors for key presses
# listener = keyboard.Listener(on_press=on_press)
#
# # Start the listener
# listener.start()
#
# print("Press 'r' to start/stop recording.")
#
# listener.join()  # Wait for the listener thread to finish if this is the end of your main program
