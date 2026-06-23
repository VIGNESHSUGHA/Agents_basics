from fastapi import FastAPI
from ollama import chat
from datetime import datetime

app= FastAPI()

def agent_func(input:str):

    response = chat ( model= 'llama3:latest',
                    messages=[
                    {'role':"system",
                     'content':'you are a helpful AI assistant'
                     },

                    {'role': 'user',
                     'content': input
                     }
                    ]
                     )
    return response['message']['content']


output= agent_func("what is AI?")

start_time=datetime.now()
print("start_time", start_time)
print("=="*20)
print(output)
print("=="*20)
print("end_time_time", datetime.now())