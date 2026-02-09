from litellm import completion

class Chatbot:
    def __init__(self, model_name, api_key, name="Alice") -> None:
        self.name=name
        self.conversation_history = []
        self.model_name = model_name
        self.api_key = api_key

    def getModelName(self, model_name) -> str:
        return self.model_name
        
    def greet(self) -> str:
        return (f"Hello! I am {self.name}, how can I help you today? ")

    def addToHistory(self, msg, sender) -> None:
        if msg is None or msg.strip()=="":
            raise ValueError("Message can not be empty")

        self.conversation_history.append(
            {'role': sender, 'content':msg}
        )
    
    def getConversationHistory(self) -> list:
        return self.conversation_history
    
    def getAiResponse(self, user_input):

        self.addToHistory(user_input, 'user')
        response = completion(
            model=self.model_name,
            messages=self.conversation_history,
            api_key=self.api_key
        )

        output = response.choices[0].message.content
        self.addToHistory(output, 'assistant')
        return (output)