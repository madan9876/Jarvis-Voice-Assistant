import os
import shutil
from pathlib import Path


# Get current user's home directory
HOME = Path.home()


# Find Brave Browser
def find_brave():

    possible_paths = [
        Path(os.environ.get("PROGRAMFILES", "C:/Program Files"))
        / "BraveSoftware/Brave-Browser/Application/brave.exe",

        Path(os.environ.get("PROGRAMFILES(X86)", "C:/Program Files (x86)"))
        / "BraveSoftware/Brave-Browser/Application/brave.exe",

        HOME / "AppData/Local/BraveSoftware/Brave-Browser/Application/brave.exe"
    ]

    for path in possible_paths:
        if path.exists():
            return str(path)

    return shutil.which("brave") or "brave.exe"


# Find VS Code
def find_vscode():

    vscode = shutil.which("code")

    if vscode:
        return vscode

    possible_paths = [
        HOME / "AppData/Local/Programs/Microsoft VS Code/Code.exe",

        Path(os.environ.get("PROGRAMFILES", "C:/Program Files"))
        / "Microsoft VS Code/Code.exe"
    ]

    for path in possible_paths:
        if path.exists():
            return str(path)

    return "code"


# Browser configuration
brave_path = find_brave()


# Application configuration
app = {
    "youtube": "https://www.youtube.com",
    "facebook": "https://www.facebook.com",
    "github": "https://github.com",
    "instagram": "https://www.instagram.com",
    "messenger": "https://www.messenger.com",
    "google": "https://www.google.com",
    "vs code": find_vscode()
}
