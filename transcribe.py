
import speech_recognition as sr

# Initialize recognizer
recognizer = sr.Recognizer()

# Audio file path
audio_file = "audio.wav"

try:
    # Load audio file
    with sr.AudioFile(audio_file) as source:
        print("Processing audio...")
        audio = recognizer.record(source)

    # Convert speech to text
    text = recognizer.recognize_google(audio)

    print("\nTranscription:")
    print(text)

    # Save transcription to a text file
    with open("transcription.txt", "w", encoding="utf-8") as file:
        file.write(text)

    print("\nTranscript saved to transcription.txt")

except sr.UnknownValueError:
    print("Could not understand the audio.")

except sr.RequestError as e:
    print(f"Speech recognition service error: {e}")

except FileNotFoundError:
    print("Audio file not found. Check the file name and path.")
