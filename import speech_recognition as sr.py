import speech_recognition as sr
import pyttsx3
import datetime
import webbrowser

# Initialize speech recognition
recognizer = sr.Recognizer()

# Initialize text-to-speech engine
engine = pyttsx3.init()

engine.setProperty("rate", 160)

def speak(text):
    print("AI:", text)
    engine.say(text)
    engine.runAndWait()


def listen():
    try:
        with sr.Microphone() as source:

            print("\nListening...")

            recognizer.adjust_for_ambient_noise(
                source,
                duration=0.5
            )

            audio = recognizer.listen(
                source,
                timeout=5,
                phrase_time_limit=8
            )

        print("Recognizing...")

        command = recognizer.recognize_google(audio)

        print("You:", command)

        return command.lower()

    except sr.WaitTimeoutError:
        print("No speech detected.")
        return ""

    except sr.UnknownValueError:
        print("Could not understand audio.")
        return ""

    except sr.RequestError:
        print("Speech recognition service unavailable.")
        return ""


def process_command(command):

    if "hello" in command:
        speak("Hello! How can I help you?")

    elif "your name" in command:
        speak("I am your AI voice assistant.")

    elif "time" in command:

        current_time = datetime.datetime.now().strftime("%I:%M %p")

        speak("The current time is " + current_time)

    elif "open google" in command:

        speak("Opening Google")

        webbrowser.open("https://www.google.com")

    elif "open youtube" in command:

        speak("Opening YouTube")

        webbrowser.open("https://www.youtube.com")

    elif "stop" in command or "exit" in command:

        speak("Goodbye!")

        return False

    elif command:

        speak("Sorry, I do not understand that command.")

    return True


def main():

    speak("AI Voice Recognition System Activated")

    running = True

    while running:

        command = listen()

        running = process_command(command)


if __name__ == "__main__":
    main()