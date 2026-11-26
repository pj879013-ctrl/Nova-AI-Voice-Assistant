
import pyttsx3

def speak(message):

    engine = pyttsx3.init("sapi5")

    voices = engine.getProperty("voices")

    # Find Microsoft Zira
    zira_voice = None

    for voice in voices:
        if "zira" in voice.name.lower():
            zira_voice = voice
            break

    if zira_voice:
        engine.setProperty("voice", zira_voice.id)
        print("Female voice selected:", zira_voice.name)
    else:
        print("Microsoft Zira not found!")

    engine.setProperty("rate", 150)
    engine.setProperty("volume", 1.0)

    engine.say(message)
    engine.runAndWait()

    engine.stop()
    del engine
