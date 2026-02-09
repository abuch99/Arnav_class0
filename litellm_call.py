from litellm import completion
import os
from dotenv import load_dotenv

load_dotenv()

GEMINI_API_KEY = os.getenv('GEMINI_API_KEY')



user_query = input("Please input your query: ")

def responseMessage(user_query, messages):
    messages.append({'role':'user', 'content':user_query})
    # print(messages)

    response = completion(
        model='gemini/gemini-2.5-flash-lite',
        messages=messages,
        api_key=GEMINI_API_KEY
    )

    output = response.choices[0].message.content

    print("AI Response: ", output)

    return (output)