import tkinter as tk
from tkinter import messagebox
import sounddevice as sd
from scipy.io.wavfile import write
import threading

def record_to_file(output_file='output.wav'):
    fs = 44100  # Sample rate
    seconds = 3  # Duration of recording

    # Start recording in a new thread to prevent freezing the GUI
    def start_recording():
        recording = sd.rec(int(seconds * fs), samplerate=fs, channels=1)
        sd.wait()  # Wait until recording is finished
        write(output_file, fs, recording)  # Save as WAV file
        messagebox.showinfo("Recording Finished", f"Recording saved as {output_file}")

    # Create a new thread for recording
    recording_thread = threading.Thread(target=start_recording)
    recording_thread.start()

def on_button_click():
    # Start recording to a file when the button is clicked
    record_to_file()

# Create a GUI window
root = tk.Tk()
root.title("Audio Recorder")

# Create a button to start recording
record_button = tk.Button(root, text="Record", command=on_button_click)
record_button.pack()

# Run the GUI event loop
root.mainloop()
