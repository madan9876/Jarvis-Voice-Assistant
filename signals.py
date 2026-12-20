from PySide6.QtCore import QObject, Signal


class JarvisSignals(QObject):

    state_changed = Signal(str)
    message = Signal(str)

    activate_ui = Signal()
    task_completed = Signal()


signals = JarvisSignals()