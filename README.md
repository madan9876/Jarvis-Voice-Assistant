# 🤖 Jarvis – AI-Powered Python Voice Assistant

**Jarvis** is a personal desktop voice assistant built using Python. It allows users to interact with their computers through voice commands and perform everyday tasks without manually navigating applications.

It combines speech recognition, text-to-speech, AI integration, browser automation, and system operations to create a hands-free desktop experience.

The project is designed to make computer interaction easier, faster, and more accessible through voice.

---

## ✨ Features

### 🎙️ Voice Interaction
- Recognizes voice commands through a microphone.
- Converts text responses into speech.
- Provides voice-based interaction with the assistant.

### 🧠 AI Integration
- Uses the OpenAI API for intelligent responses.
- Answers general questions.
- Handles questions that are not recognized as predefined commands.

### 💻 System Automation
- Opens desktop applications.
- Closes running applications.
- Performs supported system operations.
- Checks system and battery information.
- Provides date and time information.

### 🌐 Browser Automation
- Opens websites through voice commands.
- Performs Google searches.
- Searches and plays YouTube videos.
- Supports Brave Browser integration.

---

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| SpeechRecognition | Speech recognition |
| PyAudio | Microphone input |
| pyttsx3 | Text-to-speech |
| OpenAI API | AI-powered responses |
| yt-dlp | YouTube search and playback |
| PyGetWindow | Window management |
| psutil | System information |
| PySide6 | Desktop interface |

---

## 📂 Project Structure

```text
Jarvis/
│
├── main.py
├── command.py
├── application.py
│
├── features/
│   ├── ai.py
│   ├── speech.py
│   ├── system.py
│   └── browser.py
│
├── config/
│
├── assets/
│
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

---

## ⚙️ Requirements

Before installing Jarvis, make sure you have:

- Windows 10 or Windows 11.
- Python 3.12 recommended.
- A working microphone.
- An active internet connection.
- Brave Browser installed.
- An OpenAI API key.

---

## 🚀 Installation Guide

Follow these steps to install and run Jarvis on your computer.

### 1. Clone the Repository

Open your terminal and execute:

```bash
git clone https://github.com/YOUR_USERNAME/Jarvis-Voice-Assistant.git
```

Navigate to the project directory:

```bash
cd Jarvis-Voice-Assistant
```

Alternatively, download the repository as a ZIP file and extract it.

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate the environment:

**Windows:**

```bash
venv\Scripts\activate
```

### 3. Install Dependencies

Install the required Python packages:

```bash
pip install -r requirements.txt
```

If PyAudio installation fails, install a compatible version for your Python environment before continuing.

### 4. Configure Your API Key

Jarvis uses the OpenAI API for AI-powered responses.

Create a `.env` file in the root project directory.

Add:

```env
OPENAI_API_KEY=your_openai_api_key
```

Replace the placeholder with your actual API key.

You can obtain an API key from:

https://platform.openai.com/api-keys

**Important:** Never share your API key or upload your `.env` file to GitHub.

### 5. Configure Applications

Open `application.py`.

Jarvis automatically detects common Brave Browser and VS Code installation locations.

Make sure the applications you want to use are installed on your computer.

### 6. Run Jarvis

Execute:

```bash
python main.py
```

Jarvis should now start and be ready for voice interaction.

---

## 🗣️ Example Voice Commands

Here are some examples of commands you can try:

| Voice Command | Expected Action |
|---|---|
| Hey Jarvis | Activate the assistant |
| Open YouTube | Opens YouTube |
| Open Google | Opens Google |
| Open GitHub | Opens GitHub |
| Open VS Code | Opens Visual Studio Code |
| Search Google for Python | Searches Google |
| Play music on YouTube | Searches and plays music |
| What time is it? | Provides current time |
| What is today's date? | Provides current date |
| Check battery | Provides battery information |
| Lock my computer | Locks the computer |

*Available commands depend on the implemented features and your system configuration.*

---

## 🔑 API Configuration

Jarvis requires an OpenAI API key for AI-powered responses.

1. Visit the OpenAI developer platform.
2. Sign in to your account.
3. Generate an API key.
4. Add the key to your `.env` file.
5. Restart Jarvis.

API usage may require billing or available API credits.

---

## 🔧 Troubleshooting

### Microphone Not Working
- Check your microphone connection.
- Allow microphone access in Windows settings.
- Verify that PyAudio is installed correctly.

### OpenAI API Error
- Verify your API key.
- Check your internet connection.
- Check your API account's billing and usage limits.

### Application Not Opening
- Check whether the application is installed.
- Verify the application configuration in `application.py`.

### YouTube Playback Not Working
- Check your internet connection.
- Make sure Brave Browser is installed.
- Update yt-dlp:

```bash
pip install --upgrade yt-dlp
```

### Missing Dependencies

Run:

```bash
pip install -r requirements.txt
```

---

## 🔒 Security

- Never upload your `.env` file.
- Never expose API keys or credentials.
- Keep personal computer paths out of public configuration files.
- Review system commands before executing them.

---

## 🚀 Future Improvements

Some planned improvements include:

- Improved speech recognition.
- Custom wake-word detection.
- Personal voice authentication.
- Better contextual conversations.
- Advanced desktop interface.
- More application integrations.

---

## 👨‍💻 About the Project

Jarvis is a personal project developed to explore Python programming, artificial intelligence, speech recognition, and desktop automation.

The project combines multiple technologies into one voice-controlled assistant.

**Built with Python, AI, and curiosity.**

---

## ⭐ Support

If you find this project interesting, consider giving the repository a star ⭐.

Contributions, suggestions, and bug reports are welcome!

Thanks for checking out Jarvis.
