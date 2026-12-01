import os

from dotenv import load_dotenv
from pathlib import Path
from dotenv import load_dotenv
env_path = Path(__file__).resolve().parent.parent / ".env"
load_dotenv(env_path, override=True)
if not os.getenv("GROQ_API_KEY"):
    raise RuntimeError(f"GROQ_API_KEY not loaded from {env_path}")

from types import SimpleNamespace

llm_model = os.getenv("llm_model", "openai/gpt-oss-120b")
Max_tokens = 4096
Max_steps = 80
Temperature = 0.1

config = SimpleNamespace(
    llm_model=llm_model,
    Max_tokens=Max_tokens,
    Max_steps=Max_steps,
    Temperature=Temperature,
    GROQ_API_KEY=os.getenv("GROQ_API_KEY"),
    TAVILY_API_KEY=os.getenv("TAVILY_API_KEY"))