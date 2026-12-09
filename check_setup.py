import os
import sys
import numpy as np
import pandas as pd
import sklearn
from dotenv import load_dotenv
from google import genai

load_dotenv()

print("Python:", sys.version.split()[0])
print("numpy:", np.__version__, "| pandas:", pd.__version__, "| sklearn:", sklearn.__version__)

model_name = os.getenv("GEMINI_MODEL", "gemini-3.8-flash")
print("Model:", model_name)

client = genai.Client()
response = client.models.generate_content(
    model=model_name,
    contents="Reply with exactly: Lab is ready.",
)
print("Gemini says:", response.text)