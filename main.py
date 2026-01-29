from fastapi import FastAPI, HTTPException
import os

from google import genai
from dotenv import load_dotenv

from pydantic import BaseModel


load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

app = FastAPI()
class QuestionRequest(BaseModel):
    question:str

class AnswerResponse(BaseModel):
    response:str

@app.get("/carol")
async def root():
    return {"message": "hi"}

@app.get("/lucca")
async def root():
    return {"message": "Hello World"}

@app.get("/joilza")
async def root():
    return {"message": "oi"}


@app.post("/question",response_model=AnswerResponse)
async def question(data:QuestionRequest):
    try: 
        prompt=( 
            "Voce é um assistente de vendas de um ecommerce de animais"
            "Responda de maneira clara e objetiva"
            "Se não souber a resposta, seja honesto"
            f"Pergunta do usuário:{data.question}"
            )
        

        response = client.models.generate_content(
             model="gemini-2.5-flash-preview-09-2025", contents=prompt
        )
        return {"response":response.text}
    
    except Exception as e: 
        raise HTTPException(status_code=500,detail=str(e))

   
    
    
