import os
import tkinter as tk
from tkinter import scrolledtext
from PIL import Image, ImageTk
from text_1 import ChatGPTBot
from voice_1 import SpeechChatGPTBot


# Load API key from environment variable
API_KEY = os.environ.get("OPENAI_API_KEY", "")

if not API_KEY:
    raise EnvironmentError(
        "OPENAI_API_KEY environment variable not set.\n"
        "Please set it before running the application:\n"
        "  export OPENAI_API_KEY='your-key-here'   (Linux/macOS)\n"
        "  set OPENAI_API_KEY=your-key-here        (Windows)"
    )

chatbot = ChatGPTBot(API_KEY)
speechbot = SpeechChatGPTBot(API_KEY)


class ChatBotGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("FBI Pharmabot")
        self.root.geometry("500x700")
        self.root.config(bg="black")

        self.create_header()
        self.create_chat_area()
        self.create_input_area()

    def create_header(self):
        """Create the header section."""
        header = tk.Label(
            self.root, text="FBI Pharmabot", bg="grey", fg="white",
            font=("Helvetica", 16, "bold"), pady=10
        )
        header.pack(fill=tk.X)

    def create_chat_area(self):
        """Create the chat display area."""
        self.chat_box = scrolledtext.ScrolledText(
            self.root, wrap=tk.WORD, state=tk.DISABLED,
            bg="#1E1E1E", fg="white", font=("Arial", 12)
        )
        self.chat_box.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)
        self.chat_box.tag_config("user", foreground="#0F9D58", font=("Arial", 12, "bold"))
        self.chat_box.tag_config("bot", foreground="#F4B400", font=("Arial", 12))

    def create_input_area(self):
        """Create the user input section with Send and Voice buttons."""
        input_frame = tk.Frame(self.root, bg="black")
        input_frame.pack(padx=10, pady=10, fill=tk.X)

        # User Input Box
        self.user_input = tk.Entry(
            input_frame, font=("Arial", 14), bg="#333333",
            fg="white", relief="solid", bd=2
        )
        self.user_input.pack(side=tk.LEFT, padx=5, pady=5, ipady=8, fill=tk.BOTH, expand=True)
        self.user_input.bind("<Return>", lambda event: self.send_message())

        # Send Button
        send_button = tk.Button(
            input_frame, text="Send", bg="white", fg="black",
            font=("Arial", 12, "bold"), relief="flat",
            padx=15, pady=5, command=self.send_message
        )
        send_button.pack(side=tk.LEFT, padx=5, pady=5)

        # Microphone Button
        mic_icon = None
        try:
            mic_image = Image.open(r"docs//mic_icon.png")
            mic_image = mic_image.resize((35, 35))
            mic_icon = ImageTk.PhotoImage(mic_image)
        except Exception as e:
            print(f"Error loading microphone icon: {e}")

        voice_button = tk.Button(
            input_frame, image=mic_icon, bg="white",
            relief="flat", command=self.voice_recognition
        )
        if mic_icon:
            voice_button.image = mic_icon  # Prevent garbage collection
        else:
            voice_button.config(text="🎙")
        voice_button.pack(side=tk.RIGHT, padx=5, pady=5)

    def chatbot_response(self, user_message):
        """Generate a chatbot response for the given user message."""
        if user_message.lower() in ['exit', 'quit']:
            return "Goodbye! It was nice chatting with you."
        return chatbot.chat_with_gpt(user_message)

    def send_message(self):
        """Handle sending messages."""
        user_message = self.user_input.get()
        if user_message.strip():
            self.display_message("You", user_message, "user")
            response = self.chatbot_response(user_message)
            self.display_message("Bot", response, "bot")
            self.user_input.delete(0, tk.END)

    def voice_recognition(self):
        """Handle voice-based interaction."""
        self.display_message("Bot", "Voice mode activated. Listening...", "bot")
        speechbot.speak("Hello! I am your speech-enabled assistant. How can I help you?")
        user_input = speechbot.listen()
        self.display_message("You", user_input, "user")
        response = speechbot.chat_with_bot(user_input)
        self.display_message("Bot", response, "bot")
        speechbot.speak(response)

    def display_message(self, sender, message, tag):
        """Display a message in the chat area."""
        self.chat_box.config(state=tk.NORMAL)
        self.chat_box.insert(tk.END, f"{sender}: {message}\n\n", tag)
        self.chat_box.config(state=tk.DISABLED)
        self.chat_box.yview(tk.END)


# Main Application
if __name__ == "__main__":
    root = tk.Tk()
    app = ChatBotGUI(root)
    root.mainloop()
