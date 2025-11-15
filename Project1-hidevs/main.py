import os
from fastapi import FastAPI, Request
from pydantic import BaseModel
from fastapi.responses import JSONResponse
from dotenv import load_dotenv

import openai

# Load API key from .env
load_dotenv()
openai.api_key = os.getenv("OPENAI_API_KEY")

app = FastAPI(title="Multilingual Support AI")

class Query(BaseModel):
    query: str

def translate_to_english(text: str) -> str:
    # Uses OpenAI GPT model for translation
    prompt = (
        f"Translate the following text to English. If already in English, return it as is:\n\n{text}"
    )
    try:
        response = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",
            messages=[{"role": "user", "content": prompt}],
            temperature=0.2,
            max_tokens=256
        )
        return response.choices[0].message.content.strip()
    except Exception as e:
        return f"Error during translation: {str(e)}"

@app.post("/translate")
async def translate(query: Query):
    translated = translate_to_english(query.query)
    # Optionally generate a predefined (canned) response
    response_text = f"Received: {translated}"
    return JSONResponse({
        "original": query.query,
        "translated": translated,
        "response": response_text
    })

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
