import sys
import signal

from PySide6.QtCore import QCoreApplication

from voice_worker import JarvisVoiceWorker


def main():

    app = QCoreApplication(sys.argv)
    app.setApplicationName("Jarvis")

    worker = JarvisVoiceWorker()

    app.aboutToQuit.connect(worker.stop)
    worker.finished.connect(app.quit)

    signal.signal(signal.SIGINT, lambda signum, frame: app.quit())

    print("Starting Jarvis...")
    print("Say 'Hey Jarvis' to activate.")
    print("Press Ctrl+C to stop.")

    worker.start()

    try:
        return app.exec()

    finally:
        worker.stop()
        worker.wait()


if __name__ == "__main__":
    main()