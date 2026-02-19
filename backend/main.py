from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from langchain_ollama import OllamaLLM
from langchain_core.prompts import ChatPromptTemplate

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], 
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

model = OllamaLLM(model="qwen2.5-coder:1.5b")
template = "You are Sozuki, a helpful assistant.\nUser: {question}\nSozuki:"
prompt = ChatPromptTemplate.from_template(template)
chain = prompt | model

class ChatRequest(BaseModel):
    question: str

@app.post("/api/chat")
async def chat_endpoint(req: ChatRequest):
    result = chain.invoke({"context": "", "question": req.question})
    return {"answer": result}