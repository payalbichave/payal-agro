from fastapi import APIRouter
from pydantic import BaseModel

from agents.nlp_agent import nlp_agent
from agents.general_agent import general_agent

router = APIRouter()

class ChatRequest(BaseModel):
    message: str

@router.post("/chat")
def chat(request: ChatRequest):
    # Step 1: NLP Agent analysis
    analysis = nlp_agent(request.message)

    intent = analysis["intent"]
    entities = analysis["entities"]

    # Step 2: Agentic decision logic
    if intent == "weather_query":
        response = f"I detected a weather-related query for {entities.get('city') or 'your location'}."
    elif intent == "market_query":
        response = f"I detected a market price query for {entities.get('crop') or 'a crop'}."
    elif intent == "disease_query":
        response = f"I detected a crop disease issue related to {entities.get('crop') or 'your crop'}."
    else:
        # 🔥 Fallback General Agent (THIS IS IMPORTANT)
        response = general_agent(request.message)

    return {
        "intent": intent,
        "entities": entities,
        "response": response
    }
