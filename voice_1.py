import openai
import sounddevice as sd
import speech_recognition as sr
import pyttsx3


class SpeechChatGPTBot:
    """
    A chatbot class with speech capabilities to interact with OpenAI's ChatGPT model.
    """

    def __init__(self, api_key, model="gpt-3.5-turbo"):
        """
        Initializes the chatbot with the API key and model.

        Parameters:
            api_key (str): OpenAI API key.
            model (str): Model to use. Default is 'gpt-3.5-turbo'.
        """
        if not api_key:
            raise ValueError("API key is missing. Set the OPENAI_API_KEY environment variable.")
        self.client = openai.OpenAI(api_key=api_key)
        self.model = model
        self.tts_engine = pyttsx3.init()

        # Configure text-to-speech
        self.tts_engine.setProperty('rate', 150)
        voices = self.tts_engine.getProperty('voices')
        if len(voices) > 1:
            self.tts_engine.setProperty('voice', voices[1].id)  # Female voice

    def speak(self, text):
        """
        Converts text to speech and speaks it out loud.

        Parameters:
            text (str): Text to speak.
        """
        self.tts_engine.say(text)
        self.tts_engine.runAndWait()

    def listen(self, duration=5, samplerate=16000):
        """
        Listens to the user's speech and converts it to text.

        Parameters:
            duration (int): Recording duration in seconds. Default is 5.
            samplerate (int): Audio sample rate. Default is 16000.

        Returns:
            str: Transcribed text from the user's speech.
        """
        try:
            audio_data = sd.rec(int(samplerate * duration), samplerate=samplerate, channels=1, dtype='int16')
            sd.wait()
            recognizer = sr.Recognizer()
            audio = sr.AudioData(audio_data.tobytes(), samplerate, 2)
            user_input = recognizer.recognize_google(audio)
            print(f"You said: {user_input}")
            return user_input
        except sr.WaitTimeoutError:
            return "Sorry, I didn't hear anything. Please try again."
        except sr.UnknownValueError:
            return "Sorry, I couldn't understand what you said."
        except sr.RequestError as e:
            return f"Error with speech recognition service: {e}"

    def chat_with_bot(self, prompt):
        """
        Sends a user query to ChatGPT and returns the response.

        Parameters:
            prompt (str): The user's input query.

        Returns:
            str: The ChatGPT response.
        """
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": "You are a helpful pharmacy assistant. Provide accurate and responsible pharmaceutical information."},
                    {"role": "user", "content": prompt}
                ]
            )
            return response.choices[0].message.content.strip()
        except Exception as e:
            return f"An error occurred: {e}"

    def run(self):
        """
        Starts an interactive voice session.
        """
        print("ChatGPT Speech-Enabled Chatbot (say 'exit' to quit)")
        self.speak("Hello! I am your speech-enabled pharmacy assistant. How can I help you?")
        while True:
            user_input = self.listen()
            if user_input.lower() in ['exit', 'quit']:
                self.speak("Goodbye!")
                print("Goodbye!")
                break
            response = self.chat_with_bot(user_input)
            print(f"ChatGPT: {response}")
            self.speak(response)
