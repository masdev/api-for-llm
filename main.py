from fastapi import FastAPI, Depends, HTTPException, Header, Path, Query
import ollama
import os
from dotenv import load_dotenv

load_dotenv()

app = FastAPI()
API_KEY_CREDITS = {os.getenv("API_KEY"): 5}


def verify_api_key(x_api_key: str = Header(None)):
    credits = API_KEY_CREDITS.get(x_api_key, 0)
    if credits <= 0:
        raise HTTPException(
            status_code=401, detail="Invalid API key, or not enough credits/tokens balance")
    return x_api_key


@app.post("/generate")
def generate(prompt: str, x_api_keys: str = Depends(verify_api_key)):
    API_KEY_CREDITS[x_api_keys] -= 1
    response = ollama.chat(model="devstral", messages=[
                           {"role": "user", "content": prompt}])
    return {"response": response["message"]["content"]}
