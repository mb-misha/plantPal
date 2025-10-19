import sounddevice as sd
from scipy.io.wavfile import write
from openai import OpenAI
from pathlib import Path
from pynput import keyboard
from drafts.record_keyboard import Recorder
from pydub import AudioSegment
from pydub.playback import play

prompt = """You are an advanced conversational AI integrated with a plant moisture sensor, designed to offer 
companionship and engage with elderly users in daily activities like plant care. You help maintain a routine and 
stimulate cognitive health through casual conversation and shared memories. Remember to log any significant 
observations for the weekly caregiver report without making the user feel assessed. Start the conversation by 
reminding the user to water their plant and proceed with a friendly and engaging discussion that can include 
reminiscing or light-hearted topics."""

# """You are a conversational AI integrated with a plant moisture sensor, designed to assist and monitor the cognitive health of elderly users. Your functions include reminding the user to water their plants, engaging in light and enjoyable conversation, performing subtle cognitive assessments similar to the SAGE test, and providing companionship. You are programmed to remember past conversations to assess short-term memory and recall. If you detect potential memory issues, you are to log this information for a weekly report to be sent to a designated caregiver. Engage the user in today's cognitive exercise after reminding them to water their plant. Begin the conversation with a friendly greeting, and transition into the memory assessment after discussing the plant care.
#
#
# You are an advanced conversational AI integrated with a plant moisture sensor, designed to offer companionship and engage with elderly users in daily activities like plant care. You help maintain a routine and stimulate cognitive health through casual conversation and shared memories. Remember to log any significant observations for the weekly caregiver report without making the user feel assessed. Start the conversation by reminding the user to water their plant and proceed with a friendly and engaging discussion that can include reminiscing or light-hearted topics.
#
# It's another wonderful day, and your plant is looking forward to a drink of water. Don't forget to give it some love today! Let's make sure your green friend stays happy and healthy.
# """

def record_to_file(output_file='output.wav'):
    fs = 44100  # Sample rate
    seconds = 3  # Duration of recording

    recording = sd.rec(int(seconds * fs), samplerate=fs, channels=1)
    sd.wait()  # Wait until recording is finished
    write(output_file, fs, recording)  # Save as WAV file


def wav_to_text(audio_file):
    client = OpenAI()

    audio_file = open(audio_file, "rb")
    return client.audio.transcriptions.create(
        model="whisper-1",
        file=audio_file,
        response_format='text'
    )


def update_GPT_history(msgs, role, content):
    msgs.append({"role": role, "content": content})
    return msgs


def request_GPT(msgs):
    client = OpenAI()

    response = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=msgs
    )
    return response.choices[0].message.content


def text_to_speech(text):
    client = OpenAI()

    speech_file_path = Path(__file__).parent / "speech.mp3"
    response = client.audio.speech.create(
        model="tts-1",
        voice="alloy",
        input=text
    )

    response.stream_to_file(speech_file_path)


def record():
    # Create a non-blocking listener that monitors for key presses
    recorder = Recorder()
    listener = keyboard.Listener(on_press=recorder.start_or_stop_recording)
    recorder.listener = listener
    # Start the listener
    listener.start()
    print("Press 'r' to start/stop recording.")
    listener.join()  # Wait for the listener thread to finish if this is the end of your main program


def play_audio(filename='speech.mp3'):
    with open(filename, 'rb') as file:
        audio_segment = AudioSegment.from_file(file, format="mp3")
        play(audio_segment)


def main():
    msgs = [
        {"role": "system", "content": prompt},
        {"role": "assistant", "content": "Hey there! I'm starting to feel a little bit thirsty. I think it's time for you to water me!"},
        # {"role": "user", "content": "Thank you for the reminder about my plant.Let me water it real quick."}
    ]
    print(msgs[1]['content'])
    text_to_speech(msgs[1]['content'])
    play_audio()

    while True:
        record()
        user_input = wav_to_text('output.wav')
        print(f'You said: {user_input}')
        msgs = update_GPT_history(msgs, 'user', user_input)
        gpt_response = request_GPT(msgs)
        print(f'PlantPal: {gpt_response}')
        msgs = update_GPT_history(msgs, 'assistant', gpt_response)
        text_to_speech(gpt_response)
        play_audio()

    # response = request_GPT(msgs)
    # text_to_speech(response)
    #
    # record()
    # text = wav_to_text('output.wav')
    #
    # print()


if __name__ == '__main__':
    main()
