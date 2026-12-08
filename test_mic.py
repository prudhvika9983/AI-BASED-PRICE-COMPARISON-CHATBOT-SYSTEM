import speech_recognition as sr
import pyttsx3 # This makes the computer speak back

# Initialize the recognizer and the speech engine
r = sr.Recognizer()
engine = pyttsx3.init()

def speak(text):
    """Helper function to speak text out loud"""
    print(f"Bot: {text}")
    engine.say(text)
    engine.runAndWait()

# Use the microphone as the audio source
with sr.Microphone() as source:
    print("Adjusting for background noise... (Please be quiet for 1 sec)")
    r.adjust_for_ambient_noise(source, duration=1)
    
    print("Sasta fridge dhikao... (Listening now)")
    
    try:
        # Capture the audio
        audio = r.listen(source, timeout=5, phrase_time_limit=5)
        
        # Recognize speech using Google (Hindi-India support)
        print("Recognizing your voice...")
        text = r.recognize_google(audio, language='hi-IN')
        print("You said: " + text)

        # Logic to respond
        if "fridge" in text.lower() or "refrigerator" in text.lower():
            speak("Searching for the cheapest fridges for you on Flipkart and Amazon.")
        else:
            speak(f"I heard you say: {text}")

    except sr.UnknownValueError:
        print("Sorry, I could not understand what you said.")
        speak("Maaf kijiye, mujhe samajh nahi aaya.")
    except sr.RequestError:
        print("Network error! Please check your internet connection.")
    except Exception as e:
        print(f"An error occurred: {e}")