import speech_recognition as sr  # for speech-to-text
import pyttsx3  # for text-to-speech
from datetime import datetime  # to respond with current time
import sounddevice as sd  # to record audio without PyAudio
import numpy as np  # for audio data handling

# Function to make the assistant speak
def speak(text):
    engine = pyttsx3.init()
    engine.setProperty('rate', 150)  # Set speaking rate
    engine.say(text)
    engine.runAndWait()

# Function to get audio input from the user using sounddevice
def get_audio():
    r = sr.Recognizer()

    samplerate = 16000  # Sample rate in Hz
    duration = 5  # Duration of recording in seconds

    print("🎤 Speak now...")
    try:
        # Record audio from microphone
        audio_data = sd.rec(int(samplerate * duration), samplerate=samplerate, channels=1, dtype='int16')
        sd.wait()  # Wait until recording is finished

        # Convert to AudioData for speech_recognition
        audio_bytes = audio_data.tobytes()
        audio = sr.AudioData(audio_bytes, samplerate, 2)

        # Recognize speech using Google Web Speech API
        command = r.recognize_google(audio)
        print(f"✅ You said: {command}")
        return command.lower()

    except sr.UnknownValueError:
        print("❌ Could not understand.")
    except sr.RequestError as e:
        print(f"❌ API Error: {e}")
    except Exception as e:
        print(f"❌ Recording error: {e}")

    return ""

# Function to respond based on voice commands
def respond_to_command(command):
    if "hello" in command:
        speak("Hi there! How can I help you today?")
    elif "your name" in command:
        speak("I am your Python voice assistant.")
    elif "time" in command:
        now = datetime.now().strftime("%H:%M")
        speak(f"The time is {now}")
    elif "exit" in command or "stop" in command:
        speak("Goodbye!")
        return False
    else:
        speak("I'm not sure how to help with that.")
    return True

# Main function to activate the assistant
def main():
    speak("Voice assistant activated. Say something!")
    while True:
        command = get_audio()
        if command and not respond_to_command(command):
            break

# Run the assistant
if __name__ == "__main__":
    main()
