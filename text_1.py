import openai


class ChatGPTBot:
    """
    A chatbot class to interact with OpenAI's ChatGPT model.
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

    def chat_with_gpt(self, prompt):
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
        except openai.OpenAIError as e:
            return f"OpenAI error occurred: {e}"
        except Exception as e:
            return f"An error occurred: {e}"

    def start_chat(self):
        """
        Starts the chatbot in interactive terminal mode.
        """
        print("ChatGPT Chatbot (type 'exit' to quit)")
        while True:
            user_input = input("You: ")
            if user_input.lower() in ['exit', 'quit']:
                print("Goodbye!")
                break
            response = self.chat_with_gpt(user_input)
            print(f"ChatGPT: {response}")
