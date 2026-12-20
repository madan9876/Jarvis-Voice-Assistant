import pyttsx3

from signals import signals

name = "jarvis"


def speak(text):

    signals.state_changed.emit("speaking")
    signals.message.emit(f"{name}: {text}")

    engine = pyttsx3.init()

    try:
        engine.say(text)
        engine.runAndWait()

    finally:
        engine.stop()