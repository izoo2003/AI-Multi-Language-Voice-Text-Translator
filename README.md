Here is a clean, well-structured **README.md** for your project — simple, clear, and beginner-friendly:

---

# **AI Multi-Language Voice & Text Translator**

A modern Streamlit web app that lets users **translate text or speech** between multiple languages. It supports **speech-to-text**, **text-to-speech**, dark mode, gradient UI, and neon-styled interactive buttons for an engaging experience.

---

## 🚀 **Features**

* 🌍 Translate text between multiple languages (English, Urdu, French, Spanish, etc.)
* 🎤 Convert speech to text using Google Speech Recognition
* 🔊 Convert translated text to audio using gTTS
* ⬇️ Download the translated audio
* 🎛️ Modern UI with dark mode toggle, gradients, and neon buttons
* 🎙️ Animated microphone button using `streamlit-mic-recorder`
* 🌐 API-powered translation via MyMemory API

---

## 📁 **Project Structure**

```
project-folder/
│── app.py
│── requirements.txt
│── output.mp3
│── mic_input.wav
│── mic_input_converted.wav
└── README.md
```

---

## 🛠️ **Installation & Setup**

### **1. Clone this repository**

```bash
git clone https://github.com/your-username/your-repo-name.git
cd your-repo-name
```

### **2. Install dependencies**

```bash
pip install -r requirements.txt
```

### **3. Run the app**

```bash
streamlit run app.py
```

This will open the app in your browser.

---

## 📦 **Requirements**

Put these in `requirements.txt`:

```
streamlit
requests
gtts
speechrecognition
pydub
streamlit-mic-recorder
ffmpeg-python
```

You must also install **FFmpeg** on your system.

---

## 🎤 **Using Voice Input**

1. Click the microphone button.
2. Speak clearly.
3. The app converts speech → text → translation → audio.

---

## 📡 **API Used**

This project uses the **MyMemory Translation API**, a free translation service.
GET request format:

```
https://api.mymemory.translated.net/get?q=TEXT&langpair=SOURCE|TARGET
```

---

## 🧠 **What You Learn From This Project**

* API integration
* Speech-to-text processing
* Text-to-speech with gTTS
* Building interactive Streamlit apps
* Basic NLP concepts
* Frontend customization with HTML/CSS inside Streamlit

---

## 🤝 **Contributions**

Pull requests are welcome!
Feel free to open issues for improvements or bug fixes.

---

## 📜 **License**

This project is open-source and free to use.

---

If you want, I can also generate a **requirements.txt**, **project logo**, or **GIF preview** for your README.
