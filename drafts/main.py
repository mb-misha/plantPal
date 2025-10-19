import streamlit as st
from streamlit_mic_recorder import mic_recorder, speech_to_text
from openai import OpenAI


# state = st.session_state
#
# if 'text_received' not in state:
#     state.text_received = []
#
# c1, c2 = st.columns(2)
# with c1:
#     st.write("Convert speech to text:")
# with c2:
#     text = speech_to_text(language='en', use_container_width=True, just_once=True, key='STT')
#
# if text:
#     state.text_received.append(text)
#
# for text in state.text_received:
#     st.text(text)

def transcribe(audio_file):
    client = OpenAI()

    return client.audio.transcriptions.create(
        model="whisper-1",
        file=audio_file,
        response_format="text"
    )


st.write("Record your voice, and play the recorded audio:")
audio = mic_recorder(start_prompt="⏺️", stop_prompt="⏹️", key='recorder')

if audio:
    with open('../f.wav', 'wb+') as f:
        f.write(audio['bytes'])
        transcription = transcribe(f)
    st.text(transcription)
    st.audio(audio['bytes'])
