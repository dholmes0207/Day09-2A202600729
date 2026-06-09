"""Shared LLM factory for all agents.

Uses OpenRouter as an OpenAI-compatible API, so any provider's model
can be selected via the OPENROUTER_MODEL env var.
"""

import os

from langchain_openai import ChatOpenAI
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_ollama import ChatOllama

from google import genai


# def get_llm() -> ChatOpenAI:
#     """Return a ChatOpenAI client pointed at OpenRouter."""
#     return ChatOpenAI(
#         model=os.getenv("OPENROUTER_MODEL", "google/gemma-4-31b-it:free"),
#         openai_api_key=os.getenv("OPENROUTER_API_KEY"),
#         openai_api_base="https://openrouter.ai/api/v1",
#         temperature=0.3,
#     )
    
# def get_llm() -> ChatGoogleGenerativeAI:
#     """Return a ChatGoogleGenerativeAI client."""
#     # genai.config.api_key = os.getenv("GEMINI_API_KEY")
#     return ChatGoogleGenerativeAI(
#         model="gemini-3.1-flash-lite",
#         temperature=0.3,
#         api_key=os.getenv("GEMINI_API_KEY"),
#     )
    

def get_llm() -> ChatOllama:
    return ChatOllama(
        model="llama3.2",
        temperature=0.3,
    )