import speech_recognition as sr
import pyttsx3
recognizer = sr.Recognizer()
def speak(text):
    print("Bot:", text)
    engine = pyttsx3.init() # new voice engine every time
    engine.say(text)
    engine.runAndWait()
    engine.stop()
def listen():
    with sr.Microphone() as source:
        print("Listening...🔊")
        recognizer.adjust_for_ambient_noise(source)
        audio = recognizer.listen(source)
    try:
        text = recognizer.recognize_google(audio)
        print("You:", text)
        return text
    except:
        return ""
speak("Welcome to the Program 🖥️😊")
speak("What is your name?")
name = listen()
speak("Hi! " + name + ". It's so nice to meet you!😊 How may I assist you today?")
for i in range(3):
    message = listen()
    if message == "":
        speak("Sorry, I wasn't able to hear you.")
    else:
        speak("Please repeat what you said." + message)
speak("Goodbye!!!👋🏽" + name)