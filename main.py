from fastapi import FastAPI
from pydantic import BaseModel
from gradio_client import Client
from fastapi.middleware.cors import CORSMiddleware
import requests

# Initialize FastAPI
app = FastAPI()

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],  # Next.js dev server
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Connect to your Gradio app
client = Client("https://1512e5885332deaf69.gradio.live/")

# Request schema
class UserInput(BaseModel):
    text: str

@app.post("/generate")
def generate_response(user_input: UserInput):
    try:
        result = client.predict(
            user_input=user_input.text,
            api_name="/generate_response"
        )
        return {"response": result}
    except Exception as e:
        return {"error": str(e)}

# Run with: uvicorn main:app --reload
