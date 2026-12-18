from langchain_openai import OpenAI
# loads environment variable from a local .env file 
from dotenv import load_dotenv


load_dotenv()

# creates the LLM client configured to used gpt-3.5-turbo-instruct
llm = OpenAI(model='gpt-3.5-turbo-instruct')


# Sends the prompt to the API and return the generated text response 
result = llm.invoke("What is the captial of India")
print(result)