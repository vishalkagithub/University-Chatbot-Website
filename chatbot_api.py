from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import re

app = FastAPI(title="University Chatbot API")

# Configure CORS to allow requests from the Django frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://127.0.0.1:8000", "http://localhost:8000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class ChatRequest(BaseModel):
    message: str

class ChatResponse(BaseModel):
    reply: str

def get_bot_response(user_message: str) -> str:
    msg = user_message.lower()
    
    if re.search(r'\b(hi|hello|hey|greetings)\b', msg):
        return "Hello! I am the Babu Banarasi Das University assistant. How can I help you today?"
    
    if re.search(r'\b(course|courses|programs|degrees)\b', msg):
        return "We offer a variety of courses across different departments. You can view them all by clicking on the 'Courses' link in the navigation menu."
    
    if re.search(r'\b(admission|apply|join)\b', msg):
        return "Admissions are currently open! Please visit the Admissions section or contact our administration office for detailed procedures."
    
    if re.search(r'\b(fee|fees|cost|tuition)\b', msg):
        return "Fee structures depend on the specific course. Please check the individual course pages or contact the finance department for exact details."
    
    if re.search(r'\b(contact|phone|email)\b', msg):
        return "You can reach us at vishalkaverma811@gmail.com or visit the 'Contact' page to send us a message directly."
    
    if re.search(r'\b(principal|faculty|teachers)\b', msg):
        return "We have an experienced and dedicated faculty. You can learn more about our Principal and teachers in the 'About us' and 'Faculty' sections."
        
    if re.search(r'\b(bye|goodbye|quit|exit)\b', msg):
        return "Thank you for visiting! Have a great day ahead."

    return "I'm still learning. Could you please rephrase your question, or visit our Contact page for more specific inquiries?"

@app.get("/")
async def root():
    return {"message": "FastAPI Chatbot Backend is running! Access the chatbot via the UI on the Django site."}

@app.post("/chat", response_model=ChatResponse)
async def chat_endpoint(request: ChatRequest):
    reply = get_bot_response(request.message)
    return ChatResponse(reply=reply)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8001)
