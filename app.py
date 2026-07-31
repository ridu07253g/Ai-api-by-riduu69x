import os
from openai import OpenAI
from fastapi import FastAPI, HTTPException, Query
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Initialize Groq client using OpenAI SDK
client = OpenAI(
    api_key=os.getenv("GROQ_API_KEY"),
    base_url="https://api.groq.com/openai/v1",
)

app = FastAPI(
    title="RIDUU69X AI API",
    version="1.0.0",
    description="AI Chat API powered by Groq"
)

@app.get("/")
async def root():
    return {
        "status": "online",
        "message": "RIDUU69X AI API is running!",
        "endpoint": "/api/ai/gpt?q=Hello"
    }

@app.get("/api/ai/gpt")
async def gpt_endpoint(
    q: str = Query(..., description="Your question or prompt")
):
    try:
        response = client.chat.completions.create(
            model="openai/gpt-oss-20b",
            messages=[
                {
                    "role": "system",
                    "content": "You are a helpful AI assistant. Always reply in the same language as the user."
                },
                {
                    "role": "user",
                    "content": q
                }
            ],
            temperature=0.7,
            max_tokens=1024,
        )

        reply = response.choices[0].message.content.strip()

        return {
            "creator": "riduu69x",
            "status": True,
            "question": q,
            "reply": f"I'm riduu69x's Ai, {reply}"
        }

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )