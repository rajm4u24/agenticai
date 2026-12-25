# Hello, Agentic AI: one LangChain call to a local model.
#
# Needs Ollama running with the qwen3 model (no API key):
#   ollama pull qwen3:8b

from langchain_ollama import ChatOllama
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_openai import ChatOpenAI

import os
from dotenv import load_dotenv
from openai import OpenAI

# Step 1: load .env (it searches this folder, then the folders above it)
# override=True: the .env value wins over an old value already set in the terminal
load_dotenv(override=True)

llm = ChatOllama(model="qwen3:8b", reasoning=False)  # reasoning=False: answer only, no <think> text
# llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash-lite")
# llm = ChatOpenAI(model="gpt-4o")


response = llm.invoke("Give me a simple Java program that "
                      " accepts a number from the user and prints "
                      " its factorial")

print(response.content)
