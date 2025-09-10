# Snow ❄️ - A Python Voice Assistant

A simple yet powerful personal voice assistant built in Python. Snow can help you with a variety of tasks, from telling you the time to searching Wikipedia, all through voice commands.


## 🌟 Features

Snow comes with a range of capabilities to make your daily tasks easier:

  * **Greets you** based on the time of day.
  * **Tells the current time**.
  * **Tells a random joke** to lighten your mood.
  * **Plays music** on YouTube by name.
  * **Searches Wikipedia** for any query ("who is" or "what is").
  * **Opens applications** on your computer (e.g., "open chrome", "open camera").
  * **Takes and saves notes** to a `note.txt` file.
  * **Sets a reminder** and notifies you after a specified time.
  * **Provides weather updates** for a default city.
  * **Translates phrases** into English.

## 🛠️ Technologies & Libraries

This project is built with Python and utilizes several powerful libraries:

  * **Speech Recognition:** `SpeechRecognition` (for recognizing voice commands via Google's Speech API)
  * **Text-to-Speech:** `pyttsx3`
  * **Web Automation/Search:** `wikipedia`, `pywhatkit`
  * **Jokes:** `pyjokes`
  * **API Requests:** `requests` (for weather data)
  * **Translation:** `googletrans`
  * **System Interaction:** `os`, `shutil`

## 🚀 Setup and Installation

Follow these steps to get Snow up and running on your local machine.

### 1\. Prerequisites

  * **Python 3.7+**
  * A working **microphone**.
  * An active **internet connection** for most features.

### 2\. Clone the Repository

```bash
git clone https://github.com/C-Ravi-Shankar/personal_assistant
cd Personal Assistant Snow
```

### 3\. Install Dependencies

It's recommended to use a virtual environment to manage dependencies.

```bash
# Create and activate a virtual environment (optional but recommended)
python -m venv venv
source venv/bin/activate  # On Windows, use `venv\Scripts\activate`

# Install all the required packages
pip install -r requirements.txt
```

> **Note on PyAudio**: If you encounter errors while installing `PyAudio` on Windows, you may need to install it manually. Download the appropriate wheel (`.whl`) file for your Python version and system architecture from [UCL's Python Extension Packages] and then install it using:
> `pip install PyAudio-0.2.11-cpXX-cpXXm-win_amd64.whl` (replace with the correct filename).

Create a `requirements.txt` file in your project directory with the following content:

```txt
SpeechRecognition
pyttsx3
wikipedia
pyjokes
PyAudio
pywhatkit
googletrans==4.0.0-rc1
requests
shutil
```

### 4\. Configuration

Before running the script, you need to configure a few things in the `Config` class within the Python file:

1.  **OpenWeatherMap API Key:**

      * Sign up on [OpenWeatherMap](https://openweathermap.org/) to get a free API key.
      * Update the `OPENWEATHER_API_KEY` variable with your key.

    <!-- end list -->

    ```python
    class Config:
        OPENWEATHER_API_KEY = "YOUR_API_KEY_HERE"
        # ... other settings
    ```

2.  **Application Paths:**

      * To enable the `open <app_name>` command, you may need to add the full path to your application's executable in the `APP_PATHS` dictionary.

    <!-- end list -->

    ```python
    APP_PATHS = {
        "chrome": "C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe",
        "vscode": "C:\\Path\\To\\Your\\VSCode.exe",
    }
    ```

3.  **Voice Selection:**

      * You can change the assistant's voice by modifying `VOICE_INDEX`. `0` is typically male, and `1` is female, but this can vary by system.

## ▶️ How to Use

Once everything is installed and configured, simply run the main script from your terminal:

```bash
python snow.py
```

Snow will greet you, and you can start giving commands.

### Example Commands

  * *"Hello Snow"*
  * *"What time is it?"*
  * *"Tell me a joke"*
  * *"Play 'Believer' by Imagine Dragons"*
  * *"Who is Albert Einstein?"*
  * *"Open Chrome"*
  * *"Open camera"*
  * *"Take a note"*
  * *"Set a reminder"*
  * *"What's the weather like?"*
  * *"Translate 'cómo estás'"*
  * *"Stop"* or *"Goodbye"* (to exit the program)

## 🤝 How to Contribute

Contributions are welcome\! If you have ideas for new features or improvements, feel free to fork the repository and submit a pull request.

1.  **Fork** the repository.
2.  Create a new **branch** (`git checkout -b feature/NewFeature`).
3.  Make your changes and **commit** them (`git commit -m 'Add some NewFeature'`).
4.  **Push** to the branch (`git push origin feature/NewFeature`).
5.  Open a **Pull Request**.

## 📜 License

This project is licensed under the MIT License. See the `LICENSE` file for more details.