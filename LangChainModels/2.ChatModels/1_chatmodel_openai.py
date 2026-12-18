from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()
# temperature it is creativity parameter
llm = ChatOpenAI(
    model="gpt-5.5",
    temperature=0,
    max_completion_tokens=10
)

result = llm.invoke("What is the capital of India?")
print(result.content)