import whisper
import sounddevice as sd
import numpy as np
import pyttsx3
import requests


# Configuration
SAMPLE_RATE = 16000
RECORD_SECONDS = 5
OLLAMA_URL = "http://localhost:11434/api/chat"
OLLAMA_MODEL = "llama3.2:3b"

# Load Whisper model
print("Loading Whisper AI model...")
model = whisper.load_model("base")

# Initialize text-to-speech
engine = pyttsx3.init()
engine.setProperty("rate", 160)

# Conversation history
messages = [
    {
        "role": "system",
        "content": (
            "You are a helpful AI voice assistant. "
            "Provide clear and concise spoken responses."
        )
    }
]


def speak(text):
    print("\nAI:", text)
    engine.say(text)
    engine.runAndWait()


def record_audio():
    print("\nRecording... Speak now!")

    audio = sd.rec(
        int(RECORD_SECONDS * SAMPLE_RATE),
        samplerate=SAMPLE_RATE,
        channels=1,
        dtype="float32"
    )

    sd.wait()

    print("Recording complete.")

    return audio.flatten()

def speech_to_text(audio):

    print("\nWhisper is recognizing speech...")

    try:
        # Convert microphone audio into the correct format
        audio = np.asarray(audio, dtype=np.float32)

        # Convert to a one-dimensional array
        audio = audio.flatten()

        # Process audio directly without FFmpeg
        result = model.transcribe(
            audio,
            fp16=False,
            language="en"
        )

        text = result["text"].strip()

        print("\nYou:", text)

        return text

    except Exception as error:
        print("Whisper Error:", error)
        return ""

    # Convert floating-point audio to PCM WAV
    audio_int16 = np.int16(
        np.clip(audio, -1, 1) * 32767
    )

    with tempfile.NamedTemporaryFile(
        suffix=".wav",
        delete=False
    ) as temp_file:
        filename = temp_file.name

    try:
        wav.write(
            filename,
            SAMPLE_RATE,
            audio_int16
        )

        result = model.transcribe(
            filename,
            fp16=False,
            language="en"
        )

        text = result["text"].strip()

        print("\nYou:", text)

        return text

    finally:
        if os.path.exists(filename):
            os.remove(filename)


def ask_ai(question):
    print("\nAI is thinking...")

    messages.append({
        "role": "user",
        "content": question
    })

    try:
        response = requests.post(
            OLLAMA_URL,
            json={
                "model": OLLAMA_MODEL,
                "messages": messages,
                "stream": False
            },
            timeout=120
        )

        response.raise_for_status()

        answer = response.json()["message"]["content"]

        messages.append({
            "role": "assistant",
            "content": answer
        })

        return answer

    except requests.RequestException as error:
        messages.pop()
        return f"Cannot connect to the AI model. {error}"


def main():
    speak("Hello! Your AI voice assistant is ready.")

    print("\nAI Voice Assistant Started")

    while True:
        input("\nPress ENTER to record your voice...")

        try:
            audio = record_audio()

            text = speech_to_text(audio)

            if not text:
                print("No speech recognized.")
                continue

            if text.lower().strip(" .!?") in [
                "stop",
                "exit",
                "goodbye",
                "quit"
            ]:
                speak("Goodbye!")
                break

            answer = ask_ai(text)

            speak(answer)

        except KeyboardInterrupt:
            print("\nAssistant stopped.")
            break

        except Exception as error:
            print("Error:", error)


if __name__ == "__main__":
    main()