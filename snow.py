import speech_recognition as sr
import pyttsx3
import datetime
import wikipedia
import pyjokes
import pyaudio
import os
import webbrowser
import pywhatkit
import psutil
import pyautogui
import time
from googletrans import Translator
import requests
import shutil # For finding executables in PATH

# --- Configuration ---
# You can change these values. For API keys, consider using a .env file in a real application.
class Config:
    OPENWEATHER_API_KEY = "1a45e0667b1074687306201df0cf198f" # Your OpenWeatherMap API Key
    DEFAULT_CITY = "Kurnool" # Default city for weather information
    APP_PATHS = {
        "chrome": "C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe",
        # Example for VS Code, uncomment and adjust if needed:
        # "vscode": "C:\\Users\\ST DAWOOD PASHA\\AppData\\Local\\Programs\\Microsoft VS Code\\Code.exe",
        # Camera is handled via os.system and doesn't need a direct path
    }
    VOICE_INDEX = 1 # 0 for male, 1 for female (may vary by system)

# --- Initialize Engine ---
engine = pyttsx3.init()
engine.setProperty('rate', 170)
voices = engine.getProperty('voices')

# Attempt to set female voice. Fallback to default if index is out of bounds.
try:
    engine.setProperty('voice', voices[Config.VOICE_INDEX].id)
except IndexError:
    print(f"Warning: Voice index {Config.VOICE_INDEX} not found. Using default voice.")

# Initialize Translator
translator = Translator()

# --- Core Functions ---
def speak(text):
    """Converts text to speech and prints it."""
    print("Snow: " + text)
    engine.say(text)
    engine.runAndWait()

def greet():
    """Greets the user based on the time of day."""
    hour = datetime.datetime.now().hour
    if 0 <= hour < 12:
        speak("Good Morning! I am Snow, your personal assistant.")
    elif 12 <= hour < 18:
        speak("Good Afternoon! I am Snow, your personal assistant.")
    else:
        speak("Good Evening! I am Snow, your personal assistant.")
    speak("How can I help you?")

def take_command():
    """Listens for user's voice command and converts it to text."""
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        r.pause_threshold = 1.0  # seconds of non-speaking audio before a phrase is considered complete
        r.adjust_for_ambient_noise(source, duration=1) # Adjust for ambient noise for 1 second

        try:
            audio = r.listen(source, timeout=5, phrase_time_limit=8) # Listen for max 5 seconds, max phrase time 8 seconds
        except sr.WaitTimeoutError:
            print("No speech detected within the timeout period.")
            return ""

    try:
        command = r.recognize_google(audio)
        print("You said:", command)
        return command.lower()
    except sr.UnknownValueError:
        speak("Sorry, I didn't catch that. Could you please repeat?")
        return ""
    except sr.RequestError as e:
        speak(f"Could not request results from Google Speech Recognition service; {e}. Please check your internet connection.")
        return ""
    except Exception as e:
        speak(f"An unexpected error occurred during speech recognition: {e}")
        return ""

# --- Assistant Capabilities ---
def tell_time():
    """Tells the current time."""
    time_now = datetime.datetime.now().strftime('%I:%M %p')
    speak(f"The time is {time_now}")

def tell_joke():
    """Tells a random joke."""
    try:
        joke = pyjokes.get_joke()
        speak(joke)
    except Exception as e:
        speak(f"Sorry, I couldn't fetch a joke right now: {e}")

def open_app(app_name):
    """Opens a specified application."""
    app_name_lower = app_name.lower()
    
    # Handle special cases or hardcoded paths
    if app_name_lower == "camera":
        try:
            os.system("start microsoft.windows.camera:")
            speak(f"Opening {app_name}")
        except Exception as e:
            speak(f"Sorry, I couldn't open the camera: {e}")
        return

    # Check for predefined paths in Config
    if app_name_lower in Config.APP_PATHS:
        try:
            os.startfile(Config.APP_PATHS[app_name_lower])
            speak(f"Opening {app_name}")
        except FileNotFoundError:
            speak(f"The path for {app_name} is incorrect. Please update it in the configuration.")
        except Exception as e:
            speak(f"An error occurred while opening {app_name}: {e}")
        return

    # Try to find the executable in system PATH
    exe_path = shutil.which(f"{app_name_lower}.exe") # Common executable extension for Windows
    if exe_path:
        try:
            os.startfile(exe_path)
            speak(f"Opening {app_name}")
        except Exception as e:
            speak(f"An error occurred while opening {app_name}: {e}")
        return

    speak(f"Sorry, I can't find or open {app_name}. Please make sure it's installed or add its path to the configuration.")


def search_wikipedia(query):
    """Searches Wikipedia for a given query."""
    try:
        speak(f"Searching Wikipedia for {query}...")
        result = wikipedia.summary(query, sentences=2)
        speak(result)
    except wikipedia.exceptions.PageError:
        speak(f"Sorry, I couldn't find any information on {query}.")
    except wikipedia.exceptions.DisambiguationError as e:
        speak(f"There are multiple results for {query}. Can you be more specific?")
        print(f"Disambiguation options: {e.options[:5]}") # Print a few options for debugging
    except requests.exceptions.ConnectionError:
        speak("I'm having trouble connecting to the internet. Please check your connection.")
    except Exception as e:
        speak(f"An unexpected error occurred while searching Wikipedia: {e}")

def play_song(song_name):
    """Plays a song on YouTube using pywhatkit."""
    if not song_name:
        speak("Please tell me the song you want to play.")
        return
    speak(f"Playing {song_name} on YouTube")
    try:
        pywhatkit.playonyt(song_name)
    except Exception as e:
        speak(f"Sorry, I couldn't play {song_name}. An error occurred: {e}")
        speak("This might be due to a network issue or an invalid song name.")

def take_note():
    """Allows the user to dictate and save a note."""
    speak("What should I write?")
    note = take_command()
    if note:
        try:
            with open("note.txt", "a") as f:
                f.write(f"{datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')} - {note}\n")
            speak("Note saved successfully!")
        except Exception as e:
            speak(f"Sorry, I couldn't save the note: {e}")
    else:
        speak("No note was dictated.")

def set_reminder():
    """Sets a reminder for the user."""
    speak("What should I remind you about?")
    reminder = take_command()
    if not reminder:
        speak("I didn't catch what to remind you about.")
        return

    speak("After how many seconds should I remind you?")
    try:
        # Using input() here as speech recognition for numbers can be tricky for precise seconds
        seconds_str = input("Enter time in seconds (e.g., 60 for 1 minute): ")
        seconds = int(seconds_str)
        if seconds <= 0:
            speak("Please enter a positive number of seconds.")
            return
    except ValueError:
        speak("Invalid input for seconds. Please enter a number.")
        return

    speak(f"Okay, I will remind you about '{reminder}' in {seconds} seconds.")
    time.sleep(seconds)
    speak(f"Reminder: {reminder}")

def translate_to_english(text):
    """Translates given text to English."""
    if not text:
        speak("Please tell me what you want to translate.")
        return
    try:
        result = translator.translate(text, src='auto', dest='en')
        speak("In English: " + result.text)
    except Exception as e:
        speak(f"Sorry, I couldn't translate that: {e}. Please check your internet connection.")

def weather_info():
    """Fetches and speaks the current weather information for the default city."""
    city = Config.DEFAULT_CITY
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={Config.OPENWEATHER_API_KEY}&units=metric"
    try:
        response = requests.get(url)
        response.raise_for_status() # Raise an HTTPError for bad responses (4xx or 5xx)
        data = response.json()

        if data["cod"] == 200:
            temp = data["main"]["temp"]
            description = data["weather"][0]["description"]
            speak(f"The temperature in {city} is {temp}°C with {description}.")
        else:
            speak(f"Couldn't get weather info for {city}. Error code: {data.get('cod')}, Message: {data.get('message')}")
    except requests.exceptions.HTTPError as http_err:
        if response.status_code == 401:
            speak("Error: Invalid API key for weather service. Please check your OpenWeatherMap API key in the configuration.")
        elif response.status_code == 404:
            speak(f"Error: City '{city}' not found for weather information. Please check the city name in the configuration.")
        else:
            speak(f"HTTP error occurred while fetching weather: {http_err}")
    except requests.exceptions.ConnectionError:
        speak("I'm having trouble connecting to the internet to get weather information. Please check your connection.")
    except requests.exceptions.Timeout:
        speak("The request for weather information timed out.")
    except requests.exceptions.RequestException as e:
        speak(f"An unexpected error occurred while fetching weather information: {e}")
    except KeyError:
        speak("Couldn't parse weather data. The API response format might have changed or unexpected data received.")
    except Exception as e:
        speak(f"An unexpected error occurred during weather inquiry: {e}")

# --- Main Program Loop ---
def main():
    """Main function to run the personal assistant."""
    greet()

    while True:
        command = take_command()

        if "time" in command:
            tell_time()
        elif "joke" in command:
            tell_joke()
        elif "play" in command:
            # Extract song name after "play"
            song_name = command.replace("play", "", 1).strip()
            play_song(song_name)
        elif "who is" in command or "what is" in command:
            # Extract query after "who is" or "what is"
            query = command.replace("who is", "", 1).replace("what is", "", 1).strip()
            search_wikipedia(query)
        elif "note" in command:
            take_note()
        elif "remind" in command:
            set_reminder()
        elif "open" in command:
            # Extract app name after "open"
            app = command.replace("open", "", 1).strip()
            if app:
                open_app(app)
            else:
                speak("What application would you like me to open?")
        elif "translate" in command:
            speak("What should I translate to English?")
            phrase = take_command()
            translate_to_english(phrase)
        elif "weather" in command:
            weather_info()
        elif "stop" in command or "exit" in command or "goodbye" in command:
            speak("Okay, see you later! 😊")
            break
        elif command: # Only respond if a command was actually detected (not empty)
            speak("I'm still learning and don't understand that command. But I heard you.")

if __name__ == "__main__":
    main()