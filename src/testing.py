import os
from dotenv import find_dotenv, dotenv_values, load_dotenv

path = find_dotenv()
vals = dotenv_values(path)
print("Path:", path)
print("Keys:", [repr(k) for k in vals.keys()])
print("GROQ value is None:", vals.get("GROQ_API_KEY") is None)
print("GROQ value empty:", vals.get("GROQ_API_KEY") == "")
print("Loaded:", load_dotenv(path, override=True))
print("GROQ in environment:", bool(os.getenv("GROQ_API_KEY")))