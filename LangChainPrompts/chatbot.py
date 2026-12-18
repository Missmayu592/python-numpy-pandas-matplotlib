from dotenv import load_dotenv
from langchain_core.prompts import load_prompt
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
from langchain_google_genai import ChatGoogleGenerativeAI
import streamlit as st


load_dotenv()


model = ChatGoogleGenerativeAI(model="Gemini 3 Flash")

chat_history = [
    SystemMessage(content='You are a helful AI assistant')
]
while True:
    user_input = input('You: ')
    chat_history.append(HumanMessage(content=user_input))
    if user_input == 'exit':
        break
    result = model.invoke(chat_history)
    chat_history.append(AIMessage(content=result.text))
    print("AI: ",result.text)


