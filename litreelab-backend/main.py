from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import random

app = FastAPI(title="HomeBase 3.0 API")

# Enable CORS for the Astro frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:4321"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Agent responses for demo
AGENT_RESPONSES = [
    "I'm here to help! What would you like to know about HomeBase?",
    "That's an interesting question. Let me think about that for you.",
    "I can help you navigate the platform. What feature are you looking for?",
    "Great question! HomeBase 3.0 has many features including Agent Chat, Friends, Messages, and more.",
    "I'm still learning, but I'll do my best to assist you!",
    "You can explore the Dashboard to see analytics, or try the AI Studio for creative tools.",
    "The Metaverse feature is coming soon - stay tuned for virtual world experiences!",
    "Is there anything specific about HomeBase you'd like to learn more about?",
]


class AgentChatRequest(BaseModel):
    message: str


class AgentChatResponse(BaseModel):
    reply: str


class StatusResponse(BaseModel):
    status: str
    database: str
    version: str


@app.get("/")
async def root():
    return {"message": "HomeBase 3.0 Backend is running!"}


@app.get("/status", response_model=StatusResponse)
async def status():
    return StatusResponse(
        status="healthy",
        database="connected",
        version="3.0.0"
    )


@app.post("/api/agent/chat", response_model=AgentChatResponse)
async def agent_chat(request: AgentChatRequest):
    """
    Chat with the HomeBase AI Agent.
    For demo purposes, returns random responses.
    In production, this would integrate with an actual LLM.
    """
    # Simple keyword-based responses for demo
    message_lower = request.message.lower()
    
    if "hello" in message_lower or "hi" in message_lower:
        reply = "Hello! Welcome to HomeBase 3.0! How can I assist you today?"
    elif "help" in message_lower:
        reply = "I can help you with: navigating the platform, finding features, or answering questions about HomeBase. What do you need?"
    elif "feature" in message_lower or "features" in message_lower:
        reply = "HomeBase 3.0 includes: Friends, Messages, Groups, Events, Marketplace, Agent Chat, Dashboard, AI Studio, Metaverse, and Trading!"
    elif "friend" in message_lower:
        reply = "You can manage friends in the Friends section. You can add friends, see their activity, and chat with them!"
    elif "message" in message_lower:
        reply = "The Messages feature lets you chat in real-time with your friends. Check it out in the Messages section!"
    elif "dashboard" in message_lower:
        reply = "The Dashboard shows analytics about your activity, friends, and interactions on the platform."
    elif "studio" in message_lower or "ai" in message_lower:
        reply = "AI Studio is where you can create content using AI tools. It's perfect for generating images, text, and more!"
    elif "metaverse" in message_lower:
        reply = "The Metaverse feature is coming soon! It will allow you to explore virtual worlds and interact with others in 3D spaces."
    elif "trade" in message_lower or "marketplace" in message_lower:
        reply = "The Marketplace and Trading features let you buy, sell, and trade digital assets with other users."
    elif "bye" in message_lower or "goodbye" in message_lower:
        reply = "Goodbye! Feel free to come back anytime you need assistance. Have a great day!"
    else:
        # Return a random response
        reply = random.choice(AGENT_RESPONSES)
    
    return AgentChatResponse(reply=reply)


# Friends API (placeholder)
@app.get("/api/friends")
async def get_friends():
    return {
        "friends": [
            {"id": 1, "name": "Alice", "status": "online", "avatar": "👩"},
            {"id": 2, "name": "Bob", "status": "offline", "avatar": "👨"},
            {"id": 3, "name": "Carol", "status": "online", "avatar": "👩‍🦰"},
        ]
    }


# Messages API (placeholder)
@app.get("/api/messages")
async def get_messages():
    return {
        "conversations": [
            {"id": 1, "with": "Alice", "last_message": "Hey! How are you?", "unread": 2},
            {"id": 2, "with": "Bob", "last_message": "See you tomorrow!", "unread": 0},
        ]
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
