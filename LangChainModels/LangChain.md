**LangChain**



**LangChain is an open-source framework for developing applications powered by large language models (LLMs)**



LlamaIndex, Haystack is also framework used for developing application.



LangChain is an open source framework that helps in building LLM based applications. It provides modular components and end-to-end tools that help developers build complex AI application, such as chatbots, question answering system, retrieval-augmented generation (RAG), autonomous agents, and more.



Understand the concept of NLP, make small chatbot project (NLU, correct reply, context aware text generation)



Why we need LangChain?





**Semantic Search?**

**-> Semantic Search is a search techniques that understands the meaning and intent behind a user's query rather than just matching exact keywords**

**It uses NLP and Embeddings to convert text into numerical vectors and find the most relevant results based on sematic similarity**



Embedding - Converts text into numerical vectors

Vector - A numerical representation of text.

Vector Database - Stores and searches vector embeddings.

Similarity Search - Find vectors with similar meanings.

Cosine Similarity - Measures similarity based on the angle between vectors.



System Design of PDF reader and ask query about it



**Document ingestion process**

1. **Load PDF document**
2. **Extract text from PDF**
3. **Split text into smaller chunks**
4. **Convert each chunk into embeddings (vectors)**
5. **Store vectors and associated text in a vector database**



**User query process**

1. **User asks a question**
2. **Convert the query into an embedding**
3. **Find similar vectors in the vector database**
4. **Retrieve relevant text chunks**
5. **Send the retrieved context and question to the LLM**
6. **LLM generates an answer using the provided context.**



challenges face

1. Natural Language Understanding

2\. computation / manage cost ( already solve through api )

3\. orchestrate the systems



5 moving components

1. AWS S3 - store file
2. Text Splitter - split based on the document
3. Embedding
4. Database - store embedding
5. LLM



Task perform

* Load document
* split text
* embedding
* DBMS
* retrieval
* LLM



Benefits



* Concept of chains ( structure or pipeline forms of different task like splitting , embedding, retrying )
* Model Agnostic Development ( used multiple LLM tools just by changing few code )
* Complete ecosystem
* Memory and state handling





What can you build?

1. Conversational chatbots
2. AI Knowledge Assistants
3. AI Agents
4. Workflow Automation
5. Summarization/Research Helpers





6 different component

1. Models
2. Prompts
3. Chains
4. Memory
5. Indexes
6. Agents





1. Models
* The Model Component in LangChain is a crucial part of the framework, designed to facilitate interactions with various language models and embedding models.
* It abstracts the complexity of working directly with different LLMs, chat models, and embedding models, providing a uniform interface to communicate with them. This makes it easier to build applications that rely on AI-generated text, text embeddings for similarity search, and retrieval-augmented generation (RAG).
* In LangChain, "models" are the core interfaces through which you interact with AI models
* LLM model - used to send the request as text and return response as text
* Embedding model - used to convert text into vector , mainly for semantic search (vectors - set of numbers)



Language Model

closed source - paid OpenAI, Cloaude, Gemini

open source - Hanging face library



Embedding

close source - OpenAI

open source - Hugging Face library



Language Models

\-> Language Models are AI systems designed to process, generate, and understand natural language text.

Language models has two type - LLMs, Chat Models





LLMS - General-purpose models that is used for raw text generation. They take a string (or plain text) as input and returns a string (plain text). These are traditionally older models and are not used much now.

It has purpose is free-form text generation, no built-in memory, no understanding of "user" and "assistant" roles, ex models are GPT-3, Llama-2-7B, Mistral-7B, OPT-1.3B.

**USE CASE - Text generation, summarization, translation, creative writing, code generation**



Chat Models - Language models that are specialized for conversational tasks. They take a sequence of messages as input and return chat message as outputs ( as opposed to using plain text). These are traditionally newer models and used more in comparison to the LLMs.

It has purpose for optimized for multi-turn conversations, It trained on fine-tuned on chat dataset, It supports structured conversation history. and understands "system" , "user" and "assistant" roles. ex models are GPT-4, GPT-3.5-turbo, Llama-2-chat, mistral-Instruct, Claude

**USE CASE - Conversational AI, chatbots, virtual assistants, customer support, AI tutors.**



* **LLM: Takes a plain text string as input and returns text.**
* **Chat Model: Takes structured messages as input and returns an AI message.**



python -m venv venv

venv\\Scripts\\Activate







used library

\#LangChain Core

langchain

langchain-core



\# OpenAI Integration

langchain-openai

openai



\# Anthropic Integration

langchain-anthropic



\# Google Gemini (PaLM) Integration

langchain-google-genai

google-generativeai



\# Hugging Face Integration

langchain-huggingface

transformers

huggingface-hub



\# Environment Variable Management

python-dotenv





installation of this library

pip install -r requirements.txt





import langchain



print(langchain.\_\_version\_\_) #1.7.0



\# Machine Learning Utilities

numpy

scikit-learn



**temperature - It is a parameter that controls the randomness of a language model's output. It affects how creative or deterministic the response are.**

**Lower values (0.0 - 0.3) -> more deterministic and predictable responses.**

**Higher values (0.7 - 1.5) -> more random, creative and diverse/ more varied and creative responses.**



**LLM Program**

from langchain\_openai import OpenAI

\# loads environment variable from a local .env file

from dotenv import load\_dotenv





load\_dotenv()



\# creates the LLM client configured to used gpt-3.5-turbo-instruct

llm = OpenAI(model='gpt-3.5-turbo-instruct')





\# Sends the prompt to the API and return the generated text response

result = llm.invoke("What is the captial of India")

print(result)





Open Source Models

* Open-source language models are freely available AI models that can be downloaded, modified, fine-tuned, deployed without restrictions from a central provider. Unlike closed-source models such as OpenAI's GPT-4, Anthropic's Claude, or Google's Gemini, open-source models allow full control and customization.
* Licenses vary. Some allow commercial use; others have restrictions.
* Famous open-source language models : Llama (Llama 3.1 / 3.2 / 3.3 / Llama 4), Mistral / Devstral (e.g., Devstral Small 2, Mistral Large 4):
* **HuggingFace - The largest repository of open-source LLMs** , huggingface.co



Ways to use Open-source Models

1. Running Locally
2. Using HF Interface API ( api calls )



Disadvantages:

1. **High Hardware Requirements** - Running large models (e.g. LLaMA-2-708) requires expensive GPUs
2. **Setup Complexity** - Requires installation of dependencies like PyTorch, CUDA, transformers
3. **Lack of RLHF** - Many open-weight models are instruction-tuned or use preference optimization.
4. **Limited Multimodal Abilities** - Some modern open-weight models support text, images, audio and other modalities.







For Locally Run

install -> pip install transformers torch accelerate langchain-huggingface

install -> pip install langchain-huggingface sentence-transformers torch







Groq API is a service that allows you to access and run Large Language Models (LLMs) through API calls, with very fast inference speeds.



pip install langchain-groq python-dotenv



GROQ\_API\_KEY=your\_groq\_api\_key



2\. Prompts

* Inputs provided to LLM
* Dynamic \& Reusable Prompts
* Role-Based Prompts
* Few Shot Prompting



3\. Chains

* To build the pipelines
* to make complex pipelines ( parallel chain )
* conditional chains



4\. Indexes

* Indexes connect your application to external knowledge - such as PDFs, websites or database
* It works Doc Loader, Text splitter , vector store, retrieval



5\. Memory

* **LLM API calls are stateless**

**Types of memory:**

* **ConversationBufferMemory**: Stores a transcript of recent messages. Great for short chats but can grow large quickly.
* **ConversationBufferWindowMemory**: Only keeps the last N interations to avoid excessive token usage
* **Summarized-Based Memory**: Periodically summarizes older chat segments to keep a condensed memory footprint.
* **Custom Memory**: For advanced use cases, you can store specialized state (e.g., the user's preferences or key facts about them) in a custom memory class.



6\. Agents

* LLMS ( NLU + Text generation )-> chatbot
* It has reasoning capability
* It has tool access like email, payments, instagram

