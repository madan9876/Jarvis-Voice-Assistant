import time

import numpy as np
import pyaudio
import speech_recognition as sr

from openwakeword.model import Model
from PySide6.QtCore import QThread

import command
from features.speech import speak
from signals import signals


class JarvisVoiceWorker(QThread):

    def __init__(self):
        super().__init__()

        self.running = True

        self.chunk = 1280
        self.rate = 16000

        self.cooldown = 3
        self.last_detection = 0

        self.audio = None
        self.stream = None
        self.model = None

        self.recognizer = sr.Recognizer()

    def open_wakeword_stream(self):

        self.stream = self.audio.open(
            format=pyaudio.paInt16,
            channels=1,
            rate=self.rate,
            input=True,
            frames_per_buffer=self.chunk
        )

    def close_wakeword_stream(self):

        if self.stream is not None:

            self.stream.stop_stream()
            self.stream.close()

            self.stream = None

    def listen_for_command(self):

        signals.state_changed.emit("listening")

        with sr.Microphone() as source:

            print("Listening for your command...")

            self.recognizer.adjust_for_ambient_noise(
                source,
                duration=0.3
            )

            audio_data = self.recognizer.listen(
                source,
                timeout=8,
                phrase_time_limit=15
            )

        signals.state_changed.emit("processing")

        text = self.recognizer.recognize_google(audio_data)

        print("You:", text)

        signals.message.emit(f"You: {text}")

        command.process_command(text)

    def run(self):

        try:

            self.audio = pyaudio.PyAudio()

            self.model = Model(
                inference_framework="onnx"
            )

            self.open_wakeword_stream()

            print("Jarvis is running. Say Hey Jarvis.")

            while self.running:

                pcm = self.stream.read(
                    self.chunk,
                    exception_on_overflow=False
                )

                audio_data = np.frombuffer(
                    pcm,
                    dtype=np.int16
                )

                prediction = self.model.predict(audio_data)

                score = prediction.get("hey_jarvis", 0)

                if score > 0.5:

                    now = time.time()

                    if now - self.last_detection < self.cooldown:
                        continue

                    self.last_detection = now

                    print("Wake word detected!")

                    signals.activate_ui.emit()

                    self.close_wakeword_stream()

                    try:

                        self.model.reset()

                        speak("Yes?")

                        self.listen_for_command()

                    except sr.WaitTimeoutError:

                        print("No command received.")
                        speak("I didn't hear a command.")

                    except sr.UnknownValueError:

                        print("Couldn't understand the command.")
                        speak("Sorry, I didn't understand.")

                    except sr.RequestError as error:

                        print("Speech recognition error:", error)

                        speak(
                            "Speech recognition is unavailable."
                        )

                    except Exception as error:

                        print("Unexpected error:", error)

                    finally:

                        self.model.reset()

                        if self.running:
                            self.open_wakeword_stream()

                        signals.task_completed.emit()

        except Exception as error:

            print("Jarvis voice worker error:", error)

        finally:

            self.close_wakeword_stream()

            if self.audio is not None:
                self.audio.terminate()

    def stop(self):

        self.running = False

        try:
            self.close_wakeword_stream()

        except Exception:
            pass