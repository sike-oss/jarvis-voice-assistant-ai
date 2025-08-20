import pyttsx3
import speech_recognition as sr
import datetime
import wikipedia
import webbrowser
import os
import random
import cv2
import pywhatkit as kit
import pyautogui
import time
import operator
import requests

# ==========================
# VOICE ENGINE SETUP
# ==========================
engine = pyttsx3.init('sapi5')
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[0].id)
engine.setProperty('rate', 150)

def speak(text):
    """Speak text using pyttsx3"""
    print(f"🤖 NEXORA: {text}")
    engine.say(text)
    engine.runAndWait()

# ==========================
# GREETING
# ==========================
def wish_me():
    hour = datetime.datetime.now().hour
    if hour < 12:
        speak("Good Morning!")
    elif hour < 18:
        speak("Good Afternoon!")
    else:
        speak("Good Evening!")
    speak("Say 'Hey nexora' to activate me.")

# ==========================
# LISTEN FOR COMMANDS
# ==========================
def listen_command():
    """Listen & recognize speech via Google API"""
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("🎤 Listening...")
        r.pause_threshold = 1
        audio = r.listen(source)

    try:
        print("⏳ Recognizing...")
        query = r.recognize_google(audio, language='en-in')
        print(f"✅ You said: {query}\n")
    except Exception:
        print("⚠️ Didn't catch that...")
        return ""
    return query.lower()

# ==========================
# SIMPLE CALCULATOR HELPERS
# ==========================
def get_operator_fn(op):
    return {
        '+': operator.add,
        '-': operator.sub,
        'x': operator.mul,
        'divided': operator.truediv,
    }.get(op)

def eval_binary_expr(op1, oper, op2):
    op1, op2 = int(op1), int(op2)
    return get_operator_fn(oper)(op1, op2)

# ==========================
# EXECUTE COMMAND
# ==========================
def execute_command(query):
    """Execute a single command"""

    # ==== Wikipedia ====
    if 'wikipedia' in query:
        speak("Searching Wikipedia...")
        topic = query.replace("wikipedia", "")
        try:
            result = wikipedia.summary(topic, sentences=2)
            speak(result)
        except:
            speak("Sorry, I couldn't find anything.")

    # ==== YouTube & Google ====
    elif 'search on youtube' in query:
        search = query.replace("search on youtube", "")
        webbrowser.open(f"https://www.youtube.com/results?search_query={search}")

    elif 'open youtube' in query:
        speak("Opening YouTube. What should I play?")
        yt_query = listen_command()
        kit.playonyt(yt_query)

    elif 'open google' in query or 'open chrome' in query:
        speak("Opening Google. What should I search?")
        search_query = listen_command()
        webbrowser.open(f"https://www.google.com/search?q={search_query}")
        try:
            result = wikipedia.summary(search_query, sentences=2)
            speak(result)
        except:
            pass

    elif 'open stack overflow' in query:
        webbrowser.open("https://stackoverflow.com")

    elif 'open facebook' in query:
        webbrowser.open("https://www.facebook.com")

    elif 'open instagram' in query:
        webbrowser.open("https://www.instagram.com")

    elif 'open twitter' in query:
        webbrowser.open("https://www.twitter.com")

    elif 'open linkedin' in query:  
        webbrowser.open("https://www.linkedin.com")

    elif 'close stack overflow' in query or 'close facebook' in query or 'close instagram' in query or 'close twitter' in query or 'close linkedin' in query:
        os.system("taskkill /f /im chrome.exe")
        os.system("taskkill /f /im msedge.exe")

    elif 'close chrome' in query or 'close google' in query or 'close youtube' in query:
        os.system("taskkill /f /im chrome.exe")
        os.system("taskkill /f /im msedge.exe")

  
    # ==== Music & Movies ====
    elif 'play music' in query:
        music_dir = "E:\\Musics"
        songs = os.listdir(music_dir)
        os.startfile(os.path.join(music_dir, random.choice(songs)))

    elif 'play iron man movie' in query:
        movie_path = "E:\\ironman.mkv"
        os.startfile(movie_path)

    elif 'close movie' in query or 'close music' in query:
        os.system("taskkill /f /im vlc.exe")

    # ==== Time & System Control ====
    elif 'the time' in query:
        now = datetime.datetime.now().strftime("%H:%M:%S")
        speak(f"The time is {now}")

    elif "shut down the system" in query:
        os.system("shutdown /s /t 5")

    elif "restart the system" in query:
        os.system("shutdown /r /t 5")

    elif "lock the system" in query:
        os.system("rundll32.exe powrprof.dll,SetSuspendState 0,1,0")

    # ==== CMD, Notepad, Camera ====
    elif "open command prompt" in query:
        os.system("start cmd")

    elif "close command prompt" in query:
        os.system("taskkill /f /im cmd.exe")

    elif "open notepad" in query:
        os.system("start notepad")    

    elif "close notepad" in query:
        os.system("taskkill /f /im notepad.exe")

    elif "open camera" in query:
        cap = cv2.VideoCapture(0)
        while True:
            ret, frame = cap.read()
            if not ret:
                speak("Failed to access the camera.")
                break
            cv2.imshow("Camera", frame)
            if cv2.waitKey(1) & 0xFF == ord('q'):
                break
        cap.release()
        cv2.destroyAllWindows()

    # ==== Screenshot ====
    elif "take screenshot" in query:
        speak("Tell me a name for the file")
        name = listen_command()
        time.sleep(2)
        img = pyautogui.screenshot()
        img.save(f"{name}.png")
        speak("Screenshot saved")

    # ==== Calculator ====
    elif "calculate" in query:
        speak("Speak the calculation, like 2 plus 3")
        calc_query = listen_command()
        print(calc_query)
        try:
            result = eval_binary_expr(*(calc_query.split()))
            speak(f"Your result is {result}")
        except:
            speak("Sorry, I couldn't calculate that.")

    # ==== IP Address ====
    elif "ip address" in query:
        try:
            ip = requests.get("https://api.ipify.org").text
            speak(f"Your IP is {ip}")
        except:
            speak("Couldn't fetch IP")

    # ==== Volume Control ====
    elif "volume up" in query:
        for _ in range(10):
            pyautogui.press("volumeup")

    elif "volume down" in query:
        for _ in range(10):
            pyautogui.press("volumedown")

    elif "mute" in query:
        pyautogui.press("volumemute")

    # ==== Paint Spiral ====
    elif "open paint" in query:
        os.system("mspaint")

    elif "rectangular spiral" in query:
        os.system("mspaint")
        time.sleep(2)
        distance = 300
        while distance > 0:
            pyautogui.dragRel(distance, 0, 0.1, button="left")
            distance -= 10
            pyautogui.dragRel(0, distance, 0.1, button="left")
            pyautogui.dragRel(-distance, 0, 0.1, button="left")
            distance -= 10
            pyautogui.dragRel(0, -distance, 0.1, button="left")

    elif "close paint" in query:
        os.system("taskkill /f /im mspaint.exe")

    # ==== Identity ====
    elif "who are you" in query:
        speak("My name is Nexora. I can do everything my creator Imran programmed me to do.")

    elif "who created you" in query:
        speak("I was created by Sir Imran in Python inside Visual Studio Code.")

    # ==== Typing Automation ====
    elif "type" in query:
        text_to_type = query.replace("type", "")
        pyautogui.write(text_to_type)

    # ==== Chrome Automation ====
    elif 'open chrome' in query:
        os.startfile("C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe")

    elif 'maximize this window' in query:
        pyautogui.hotkey('alt', 'space')
        time.sleep(1)
        pyautogui.press('x')

    elif 'minimize this window' in query:
        pyautogui.hotkey('alt', 'space')
        time.sleep(1)
        pyautogui.press('n')    

    elif 'google search' in query:
        search = query.replace("google search", "")
        pyautogui.hotkey('alt', 'd')
        pyautogui.write(search, 0.1)
        pyautogui.press('enter')

    elif 'youtube search' in query:
        search = query.replace("youtube search", "")
        pyautogui.hotkey('alt', 'd')
        time.sleep(1)
        pyautogui.press('tab', presses=4, interval=0.2)
        pyautogui.write(search, 0.1)
        pyautogui.press('enter')

    elif 'open new window' in query:
        pyautogui.hotkey('ctrl', 'n')

    elif 'open incognito window' in query:
        pyautogui.hotkey('ctrl', 'shift', 'n')

    elif 'previous tab' in query:
        pyautogui.hotkey('ctrl', 'shift', 'tab')

    elif 'next tab' in query:
        pyautogui.hotkey('ctrl', 'tab')

    elif 'close tab' in query:
        pyautogui.hotkey('ctrl', 'w')

    elif 'close window' in query:
        pyautogui.hotkey('ctrl', 'shift', 'w')

    elif 'clear browsing history' in query:
        pyautogui.hotkey('ctrl', 'shift', 'delete')

    # ==== Exit ====
    elif "go to sleep" in query or "exit" in query:
        speak("Going to sleep. Say Hey Nexora to wake me again.")
        return False

    else:
        speak("I don't know how to do that yet.")
    return True

# ==========================
def main():
    wish_me()
    while True:
        wake = listen_command()
        if "hey " in wake:
            speak("Yes, I’m listening...")
            while True:
                command = listen_command()
                if command.strip() != "":
                    if not execute_command(command):
                        return
                else:
                    speak("Please say the command again.")
                    break

if __name__ == "__main__":
    main()
