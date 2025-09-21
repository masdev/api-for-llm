import requests
import os
from dotenv import load_dotenv

load_dotenv()

url = "http://127.0.0.1:8000/generate?prompt='Tell me about Python'"
header = {"x-api-key": os.getenv("API_KEY"),
          "Content-Type": "application/json"}

response = requests.post(url, headers=header)
print(response.json())
