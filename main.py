import speech_recognition as sr
import pyttsx3
import ctypes
import requests
import webbrowser
import subprocess
from client import ai_intelligence
from human_voice import human_voice

# -----------------------------
# Suppress ALSA/JACK warnings
# -----------------------------


def suppress_audio_errors():
    try:
        ERROR_HANDLER_FUNC = ctypes.CFUNCTYPE(
            None,
            ctypes.c_char_p,
            ctypes.c_int,
            ctypes.c_char_p,
            ctypes.c_int,
            ctypes.c_char_p,
        )

        def py_error_handler(filename, line, function, err, fmt):
            pass

        c_error_handler = ERROR_HANDLER_FUNC(py_error_handler)
        ctypes.cdll.LoadLibrary("libasound.so").snd_lib_error_set_handler(
            c_error_handler
        )
    except Exception:
        pass


suppress_audio_errors()

# ------------------------
# Initialize TTS engine
# ------------------------
engine = pyttsx3.init(driverName="espeak")

def speak(text):
    engine.say(text)
    engine.runAndWait()


url = "https://newsapi.org/v2/top-headlines?country=us&apiKey=53087e2a73a74dbf95df6228fab7ff08"


def fetch_headlines():
    try:
        response = requests.get(url)
        data = response.json()
        if data["status"] == "ok":
            articles = data["articles"]
            if not articles:
                human_voice("Sorry, I could not find any news right now.")
                return

            human_voice("Here are the top headlines from India.")
            for idx, article in enumerate(
                articles[:5], start=1
            ):  # limit to 5 for speaking
                title = article["title"]
                source = article["source"]["name"]
                print(f"{idx}. {title}")
                print(f"   Source: {source}")
                print(f"   URL: {article['url']}\n")
                human_voice(f"Headline {idx}: {title}. Source: {source}.")
        else:
            error_msg = data.get("message", "Unknown error")
            print("Error fetching news:", error_msg)
            human_voice("Sorry, I could not fetch the news right now.")
    except Exception as e:
        print("Exception occurred:", e)
        human_voice("There was a problem fetching the news.")

# ------------------------
# Ai Intelligence
# ------------------------

def aiAccess(command):
    return ai_intelligence(command)


def processCommand(c):
    c = c.lower()
    if "open youtube" in c:
        webbrowser.open("https://www.youtube.com")
    elif "open twitter" in c or "x.com" in c:
        webbrowser.open("https://x.com/home")
    elif "chat" in c or "chatgpt" in c:
        webbrowser.open("https://chat.openai.com")
    elif "spotify" in c:
        webbrowser.open("https://open.spotify.com/")

    elif "tell news headlines" in c:
        fetch_headlines()

    # --- Local Applications ---
    elif "open firefox" in c:
        subprocess.Popen(["firefox"])
    elif "open vscode" in c or "open code" in c:
        subprocess.Popen(["code"])
    elif "open terminal" in c:
        subprocess.Popen(["gnome-terminal"])  # or "x-terminal-emulator"
    elif "open calculator" in c:
        subprocess.Popen(["gnome-calculator"])
    elif "open vlc media" in c:
        subprocess.Popen(["/snap/bin/vlc"])
    elif "shutdown" in c:
        human_voice("Shutting down the system")
        subprocess.Popen(["systemctl", "poweroff"])
    elif "restart" in c:
        human_voice("Restarting the system")
        subprocess.Popen(["systemctl", "reboot"])
    elif "close terminal" in c:
        human_voice("Closing terminal")
        subprocess.Popen(["pkill", "gnome-terminal"])

    else:
        output = aiAccess(c)
        human_voice(output)










# ------------------------
# Main loop
# ------------------------

if __name__ == "__main__":
    human_voice("Initializing Manav....")
    recognizer = sr.Recognizer()
    microphone = sr.Microphone()

    while True:
        print("Recognizing....")
        try:
            with microphone as source:
                recognizer.adjust_for_ambient_noise(source, duration=0.5)
                print("Listening...")
                audio = recognizer.listen(source, timeout=5, phrase_time_limit=5)

            word = recognizer.recognize_google(audio)
            print("You said:", word)
            if word.lower() == "Manav":
                human_voice("Ya Sir")
                # Listen for command
                with microphone as source:
                    print("Manav Activated...")
                    recognizer.adjust_for_ambient_noise(source, duration=0.5)
                    audio = recognizer.listen(source)
                    command = recognizer.recognize_google(audio)
                    processCommand(command)

        except sr.WaitTimeoutError:
            # Timeout waiting for phrase
            continue
        except sr.UnknownValueError:
            # Speech not understood
            print("Could not understand audio")
        except sr.RequestError as e:
            # Google API error
            print("Could not request results; {0}".format(e))
        except Exception as e:
            print("Error:", e)
