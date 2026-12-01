from dotenv import load_dotenv,find_dotenv
load_dotenv()
from src.config import config
from langchain_groq import ChatGroq
import os
import getpass
from dotenv import load_dotenv,find_dotenv
load_dotenv()
from src.config import config
# Ensure the Groq API key is set in your environment

llm = ChatGroq(
    model="openai/gpt-oss-120b",
    max_tokens=config.Max_tokens,
    temperature=config.Temperature,
    api_key=config.GROQ_API_KEY,
)