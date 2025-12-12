from transformers import pipeline
from fastapi import FastAPI, Request

import openai

nlp = pipeline("text-classification", model="tabularisai/multilingual-sentiment-analysis")
app = FastAPI()

@app.get("/")
async def root():
    return { 'text': 'hello!' }

@app.post("/nlp")
async def root(request: Request):
    try:
        data: dict = await request.json()
        text = data['text']
        sentiment = nlp(text)
        return sentiment
    except Exception as e:
        return {"error": str(e)}

