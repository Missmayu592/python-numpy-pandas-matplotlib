LangChain

LangChain is an open-source framework for developing applications powered by large language models (LLMs)

LlamaIndex, Haystack is also framework used for developing application.

LangChain is an open source framework that helps in building LLM based applications. It provides modular components and end-to-end tools that help developers build complex AI application, such as chatbots, question answering system, retrieval-augmented generation (RAG), autonomous agents, and more.

Understand the concept of NLP, make small chatbot project (NLU, correct reply, context aware text generation)

Why we need LangChain?


Semantic Search?
-> Semantic Search is a search techniques that understands the meaning and intent behind a user's query rather than just matching exact keywords
It uses NLP and Embeddings to convert text into numerical vectors and find the most relevant results based on sematic similarity

Embedding - Converts text into numerical vectors
Vector - A numerical representation of text.
Vector Database - Stores and searches vector embeddings.
Similarity Search - Find vectors with similar meanings.
Cosine Similarity - Measures similarity based on the angle between vectors.

System Design of PDF reader and ask query about it

Document ingestion process
Load PDF document
Extract text from PDF
Split text into smaller chunks
Convert each chunk into embeddings (vectors)
Store vectors and associated text in a vector database

User query process
User asks a question
Convert the query into an embedding
Find similar vectors in the vector database
Retrieve relevant text chunks
Send the retrieved context and question to the LLM
LLM generates an answer using the provided context.

challenges face
Natural Language Understanding
2. computation / manage cost ( already solve through api )
3. orchestrate the systems

5 moving components
AWS S3 - store file
Text Splitter - split based on the document
Embedding
Database - store embedding
LLM

Task perform
Load document
split text
embedding
DBMS
retrieval
LLM

Benefits

Concept of chains ( structure or pipeline forms of different task like splitting , embedding, retrying )
Model Agnostic Development ( used multiple LLM tools just by changing few code )
Complete ecosystem
Memory and state handling


What can you build?
Conversational chatbots
AI Knowledge Assistants
AI Agents
Workflow Automation
Summarization/Research Helpers


6 different component
Models
Prompts
Chains
Memory
Indexes
Agents



Models
The Model Component in LangChain is a crucial part of the framework, designed to facilitate interactions with various language models and embedding models.
It abstracts the complexity of working directly with different LLMs, chat models, and embedding models, providing a uniform interface to communicate with them. This makes it easier to build applications that rely on AI-generated text, text embeddings for similarity search, and retrieval-augmented generation (RAG).
In LangChain, "models" are the core interfaces through which you interact with AI models
LLM model - used to send the request as text and return response as text
Embedding model - used to convert text into vector , mainly for semantic search (vectors - set of numbers)

Language Model
closed source - paid OpenAI, Cloaude, Gemini
open source - Hanging face library

Embedding
close source - OpenAI
open source - Hugging Face library

Language Models
-> Language Models are AI systems designed to process, generate, and understand natural language text.
Language models has two type - LLMs, Chat Models


LLMS - General-purpose models that is used for raw text generation. They take a string (or plain text) as input and returns a string (plain text). These are traditionally older models and are not used much now.
It has purpose is free-form text generation, no built-in memory, no understanding of "user" and "assistant" roles, ex models are GPT-3, Llama-2-7B, Mistral-7B, OPT-1.3B.
USE CASE - Text generation, summarization, translation, creative writing, code generation

Chat Models - Language models that are specialized for conversational tasks. They take a sequence of messages as input and return chat message as outputs ( as opposed to using plain text). These are traditionally newer models and used more in comparison to the LLMs.
It has purpose for optimized for multi-turn conversations, It trained on fine-tuned on chat dataset, It supports structured conversation history. and understands "system" , "user" and "assistant" roles. ex models are GPT-4, GPT-3.5-turbo, Llama-2-chat, mistral-Instruct, Claude
USE CASE - Conversational AI, chatbots, virtual assistants, customer support, AI tutors.

LLM: Takes a plain text string as input and returns text.
Chat Model: Takes structured messages as input and returns an AI message.

python -m venv venv
venv\Scripts\Activate



used library
#LangChain Core
langchain
langchain-core

# OpenAI Integration
langchain-openai
openai

# Anthropic Integration
langchain-anthropic

# Google Gemini (PaLM) Integration
langchain-google-genai
google-generativeai

# Hugging Face Integration
langchain-huggingface
transformers
huggingface-hub

# Environment Variable Management
python-dotenv


installation of this library
pip install -r requirements.txt


import langchain

print(langchain.__version__) #1.7.0

# Machine Learning Utilities
numpy
scikit-learn

temperature - It is a parameter that controls the randomness of a language model's output. It affects how creative or deterministic the response are.
Lower values (0.0 - 0.3) -> more deterministic and predictable responses.
Higher values (0.7 - 1.5) -> more random, creative and diverse/ more varied and creative responses.

LLM Program
from langchain_openai import OpenAI
# loads environment variable from a local .env file
from dotenv import load_dotenv


load_dotenv()

# creates the LLM client configured to used gpt-3.5-turbo-instruct
llm = OpenAI(model='gpt-3.5-turbo-instruct')


# Sends the prompt to the API and return the generated text response
result = llm.invoke("What is the captial of India")
print(result)


Open Source Models
Open-source language models are freely available AI models that can be downloaded, modified, fine-tuned, deployed without restrictions from a central provider. Unlike closed-source models such as OpenAI's GPT-4, Anthropic's Claude, or Google's Gemini, open-source models allow full control and customization.
Licenses vary. Some allow commercial use; others have restrictions.
Famous open-source language models : Llama (Llama 3.1 / 3.2 / 3.3 / Llama 4), Mistral / Devstral (e.g., Devstral Small 2, Mistral Large 4):
HuggingFace - The largest repository of open-source LLMs , huggingface.co

Ways to use Open-source Models
Running Locally
Using HF Interface API ( api calls )

Disadvantages:
High Hardware Requirements - Running large models (e.g. LLaMA-2-708) requires expensive GPUs
Setup Complexity - Requires installation of dependencies like PyTorch, CUDA, transformers
Lack of RLHF - Many open-weight models are instruction-tuned or use preference optimization.
Limited Multimodal Abilities - Some modern open-weight models support text, images, audio and other modalities.



For Locally Run
install -> pip install transformers torch accelerate langchain-huggingface
install -> pip install langchain-huggingface sentence-transformers torch



Groq API is a service that allows you to access and run Large Language Models (LLMs) through API calls, with very fast inference speeds.

pip install langchain-groq python-dotenv

GROQ_API_KEY=your_groq_api_key

2. Prompts
Prompts are the input instructions or queries given to a model to guide its output.
Static Prompt: Instructions are fixed and do not change at runtime.
Dynamic prompt: Contains variables that are filled with user inputs or application data at runtime.

Streamlit - Streamlit is an open-source Python framework used to create interactive web applications, especially for Data Science, Machine Learning, and Generative AI projects, without requiring extensive knowledge of HTML, CSS, or JavaScript.

It allows Python developers to convert their Python scripts into web applications with minimal code.

Install -> pip install streamlit
version -> streamlit --version



here  i used google api key

Install -> pip install -U langchain-google-genai python-dotenv streamlit
2. Set secrete key in .env file -> GOOGLE_API_KEY=your_gemini_api_key 



dynamic prompt create by using Prompt Template
Prompt Template - A Prompt Template is Langchain is a structured way to create prompts dynamically by inserting variables into a predefined template. Instead of hardcoding prompts, PromptTemplate allows you to define placeholders that can be filled in at runtime with different inputs.

Why use PromptTemplate over f strings?
Default validation
Reusable
Langchain Ecosystem


ChatBot Project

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




Three types of messages in LangChain
SystemMessage: Defines the assistant's behaviour and instructions.
HumanMessage: Contains the user's input or question.
AIMessage: Contains the assistant's response
Human Msg
AI Msg

[Model has invoke function which is divided into two part single message(single turn stand alone queries like upload research paper or generate summary) , list of message (multi-turn conversation). A single message has two part i.e static message , Dynamic message (Prompt Template). The list of messages has two part i.e, Static message (System,human,AI message), dynamic Message (Chat prompt Template) ]


Input type	   Meaning	                               Example
Single string	   One standalone input	                  "What is Python?"
List of message    Conversation containing multiple messages	System + Human + AI messages
PromptTemplate	   Dynamically creates a formatted prompt	{question}
ChatPromptTemplate Dynamically creates a structured list of messages	System + Human templates

3. Chains
To build the pipelines
to make complex pipelines ( parallel chain )
conditional chains

4. Indexes
Indexes connect your application to external knowledge - such as PDFs, websites or database
It works Doc Loader, Text splitter , vector store, retrieval

5. Memory
LLM API calls are stateless
Types of memory:
ConversationBufferMemory: Stores a transcript of recent messages. Great for short chats but can grow large quickly.
ConversationBufferWindowMemory: Only keeps the last N interations to avoid excessive token usage
Summarized-Based Memory: Periodically summarizes older chat segments to keep a condensed memory footprint.
Custom Memory: For advanced use cases, you can store specialized state (e.g., the user's preferences or key facts about them) in a custom memory class.

6. Agents
LLMS ( NLU + Text generation )-> chatbot
It has reasoning capability
It has tool access like email, payments, instagram