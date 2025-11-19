import speech_recognition as sr

r = sr.Recognizer()

def test_mic(index):
    print(f"\nTesting microphone index {index}...")
    try:
        with sr.Microphone(device_index=index) as source:
            r.adjust_for_ambient_noise(source, duration=1)
            print("Speak now...")
            audio = r.listen(source, timeout=5)
            text = r.recognize_google(audio)
            print("You said:", text)
    except Exception as e:
        print("Failed:", e)

for i in [1,2,7,8,14,15,16,17]:
    test_mic(i)
