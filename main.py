from chatbot import Chatbot
import os
from dotenv import load_dotenv

def main():
    load_dotenv()
    api_key = os.getenv('GEMINI_API_KEY')

    chat_bot = Chatbot('gemini/gemini-2.5-flash-lite', api_key)
    print(chat_bot.greet())

    system_prompt = 'You are a helpful assistant'
    chat_bot.addToHistory(system_prompt, 'system')

    while True:  
        print() 
        user_query= input('User Response: ')
        print()
 
        if user_query.lower() in ('exit', 'quit'):
            print("Thanks for talking to me, have a nice day!")
            print()
            break
        
        response = chat_bot.getAiResponse(user_query)
        print("AI Response: ", response)

if __name__ == "__main__":
    main()

