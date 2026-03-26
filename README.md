# 💊 FBI Pharmabot

An AI-powered pharmacy chatbot built with Python, featuring both **text** and **voice** interaction modes through a clean Tkinter GUI.

> **Built for:** CP-II (MCT243L) — Problem Based Learning  
> **Team:** Fida Hussain (2023-MC-42), Basil Iftekhar (2023-MC-66), Syed Irtaza Abbas (2023-MC-70)  
> **Submitted to:** Ms. Maryam Saleem

---

## 📸 Preview

The chatbot features a dark-themed GUI with color-coded messages:
- 🟢 **Green** — User messages  
- 🟡 **Yellow** — Bot responses  

---

## ✨ Features

- 💬 **Text Chat** — Type questions and get instant AI-powered responses
- 🎙️ **Voice Mode** — Speak your query; the bot listens, responds, and speaks back
- 🖥️ **Tkinter GUI** — Clean, scrollable dark-themed interface
- 🤖 **GPT-3.5 Turbo** — Powered by OpenAI's language model
- 🔊 **Text-to-Speech** — Bot responses are spoken aloud via `pyttsx3`
- 👂 **Speech-to-Text** — Uses Google Speech Recognition via `SpeechRecognition`

---

## 📁 Project Structure

```
fbi-pharmabot/
├── gui.py              # Main application — Tkinter GUI
├── text_1.py           # ChatGPTBot class — text interaction
├── voice_1.py          # SpeechChatGPTBot class — voice interaction
├── docs/
│   ├── mic_icon.png        # Microphone button icon
│   └── Project_Report.pdf  # Full project report
├── requirements.txt    # Python dependencies
├── .env.example        # API key template
└── .gitignore
```

---

## 🚀 Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/fida-121/chatbot_using_openai.git
cd fbi-pharmabot
```

### 2. Create and activate a virtual environment

```bash
python -m venv venv
source venv/bin/activate        # Linux/macOS
venv\Scripts\activate           # Windows
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Set your OpenAI API key

```bash
# Linux/macOS
export OPENAI_API_KEY="your-api-key-here"

# Windows (Command Prompt)
set OPENAI_API_KEY=your-api-key-here
```

> ⚠️ **Never hardcode your API key in the source code.** Use environment variables.

### 5. Run the app

```bash
python gui.py
```

---

## 🛠️ Dependencies

| Package | Purpose |
|---|---|
| `openai` | GPT-3.5 Turbo API |
| `Pillow` | Mic icon image handling |
| `sounddevice` | Audio recording |
| `SpeechRecognition` | Speech-to-text |
| `pyttsx3` | Text-to-speech |
| `numpy` | Audio data processing |

Install all with:
```bash
pip install -r requirements.txt
```

---

## ⚠️ Notes

- Voice mode requires a working **microphone**.
- Speech recognition requires an **internet connection** (uses Google's API).
- Text-to-speech (`pyttsx3`) works **offline**.
- On Linux, you may need to install PortAudio: `sudo apt install portaudio19-dev`

---

## 📄 License

This project was created for academic purposes. Feel free to use and modify it.
