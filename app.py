import streamlit as st
import requests
import urllib.parse
from gtts import gTTS
import speech_recognition as sr

dark_mode_css = """
<style>
body, .stApp {
    background-color: #0e0e0e !important;
    color: white !important;
}
h1, h2, h3, h4, h5, h6, label {
    color: white !important;
}
textarea, .stTextInput>div>div>input {
    background-color: #1c1c1c !important;
    color: white !important;
    border: 1px solid #444 !important;
}
.stSelectbox div[data-baseweb="select"] {
    background-color: #1c1c1c !important;
    color: white !important;
}
.stButton>button {
    background-color: #333 !important;
    color: white !important;
    border-radius: 8px;
    padding: 0.6rem 1.2rem;
}
.stButton>button:hover {
    background-color: #555 !important;
}
</style>
"""

st.markdown(dark_mode_css, unsafe_allow_html=True)

def translate_text(text, source, target):
    url = f"https://api.mymemory.translated.net/get?q={urllib.parse.quote(text)}&langpair={source}|{target}"
    response = requests.get(url)
    data = response.json()
    return data["responseData"]["translatedText"]

def text_to_speech(text, lang):
    tts = gTTS(text=text, lang=lang)
    tts.save("output.mp3")
    return "output.mp3"

def record_voice():
    r = sr.Recognizer()
    mic = sr.Microphone(device_index=1)
    with mic as source:
        r.adjust_for_ambient_noise(source, duration=1)
        st.info("Listening...")
        audio = r.listen(source, timeout=5, phrase_time_limit=10)
    try:
        return r.recognize_google(audio)
    except:
        return ""

st.set_page_config(page_title="AI Translator", layout="centered")
st.title("AI Translator")

languages = {
    "English": "en",
    "Urdu": "ur",
    "Spanish": "es",
    "French": "fr",
    "German": "de",
    "Hindi": "hi",
    "Arabic": "ar",
    "Chinese": "zh-CN"
}

source = st.selectbox("From language:", languages.keys())
target = st.selectbox("To language:", languages.keys())
text = st.text_area("Enter text to translate:", height=150)

if st.button("🎤 Speak with Microphone"):
    spoken_text = record_voice()
    if spoken_text.strip() == "":
        st.error("Could not recognize speech. Try again.")
    else:
        st.success("You said:")
        st.write(spoken_text)
        text = spoken_text

if st.button("Translate"):
    if text.strip() != "":
        translated = translate_text(text, languages[source], languages[target])
        st.text_area("Translated Output:", translated, height=150)
        audio_file = text_to_speech(translated, languages[target])
        audio_bytes = open(audio_file, "rb").read()
        st.audio(audio_bytes, format="audio/mp3")
        st.download_button("Download Audio", audio_bytes, "translated_audio.mp3", "audio/mp3")
