import datetime
import speech_recognition as sr
from voice_engine import speak
from command_engine import process_command
recognizer = sr.Recognizer()


def listen():

    with sr.Microphone() as source:

        print("\nNova is listening... Speak now!")

        recognizer.adjust_for_ambient_noise(source, duration=1)

        try:
            audio = recognizer.listen(
                source,
                timeout=5,
                phrase_time_limit=10
            )

            print("Processing your voice...")

            text = recognizer.recognize_google(audio)

            print("You said:", text)

            return text

        except sr.WaitTimeoutError:
            print("No speech detected.")
            return None

        except sr.UnknownValueError:
            print("Sorry, I couldn't understand.")
            return None

        except sr.RequestError as e:
            print("Speech recognition service unavailable:", e)
            return None

        except Exception as e:
            print("Error:", e)
            return None


def handle_command(command):

    response = process_command(command)

    print("Nova:", response)

    speak(response)

    return response
if __name__ == "__main__":

    print("================================")
    print("     NOVA AI ASSISTANT")
    print("================================")

    command = listen()

    if command:
        handle_command(command)