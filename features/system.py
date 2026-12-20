import os
import datetime
import psutil
import pygetwindow as gw


def shutdown():
    os.system("shutdown /s /t 5")


def restart():
    os.system("shutdown /r /t 5")


def lock_pc():
    os.system("rundll32.exe user32.dll,LockWorkStation")


def sleep_pc():
    os.system("rundll32.exe powrprof.dll,SetSuspendState 0,1,0")


def battery_status():

    battery = psutil.sensors_battery()

    if battery is None:
        return "Battery information is unavailable."

    return f"Battery is {battery.percent} percent"


def get_time():

    return datetime.datetime.now().strftime("%I:%M %p")


def get_date():

    return datetime.datetime.now().strftime("%d %B %Y")


def close_app(title):

    windows = gw.getWindowsWithTitle(title)

    if windows:

        for win in windows:

            try:
                win.close()

            except Exception:
                pass

        return True

    return False