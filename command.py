import os
import webbrowser
import yt_dlp

import application

from features.ai import ask_ai
from features.speech import speak
from features import system
from features import browser


# Register Brave browser
webbrowser.register(
    'brave',
    None,
    webbrowser.BackgroundBrowser(application.brave_path)
)


def process_command(c):

    print(f"Command: {c}")
    c = c.lower().strip()

    # Open applications
    if c.startswith("open"):

        for app_name, app_path in application.app.items():

            if app_name in c:

                speak(f"Opening {app_name}")

                if app_path.startswith("http"):
                    webbrowser.open(app_path)
                else:
                    os.startfile(app_path)

                return

        speak("Application not found")

    # Shutdown
    elif "shutdown" in c:

        speak("Shutting down the system")
        system.shutdown()

    # Restart
    elif "restart" in c:

        speak("Restarting the system")
        system.restart()

    # Lock
    elif "lock" in c:

        speak("Locking the computer")
        system.lock_pc()

    # Sleep
    elif "sleep" in c:

        speak("Putting the computer to sleep")
        system.sleep_pc()

    # Battery
    elif "battery status" in c:

        speak(system.battery_status())

    # Time
    elif "time" in c:

        speak(f"The time is {system.get_time()}")

    # Date
    elif "date" in c:

        speak(system.get_date())

    # Google Search
    elif c.startswith("search"):

        query = c.replace("search", "", 1).strip()

        speak(browser.search_google(query))

    # Play music on YouTube
    elif c.startswith("play"):

        song = c.replace("play", "", 1).strip()

        if song:

            speak(f"Playing {song}")

            ydl_opts = {
                "quiet": True,
                "extract_flat": True
            }

            with yt_dlp.YoutubeDL(ydl_opts) as ydl:

                result = ydl.extract_info(
                    f"ytsearch1:{song}",
                    download=False
                )

            if "entries" in result and result["entries"]:

                video_id = result["entries"][0]["id"]

                video_url = f"https://www.youtube.com/watch?v={video_id}"

                webbrowser.get("brave").open(video_url)

            else:
                speak("I could not find that song")

        else:
            speak("Please tell me what to play")

    # Close applications
    elif c.startswith("close "):

        app_name = c[6:]

        if system.close_app(app_name):
            speak(f"Closing {app_name}")

        else:
            speak(f"Could not find {app_name}")

    # AI response
    else:

        try:
            answer = ask_ai(c)

        except Exception as error:

            print("AI error:", error)

            answer = "I'm having trouble connecting to the AI server right now."

        speak(answer)