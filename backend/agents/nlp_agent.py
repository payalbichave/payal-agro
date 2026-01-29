import spacy

# Load English NLP model
nlp = spacy.load("en_core_web_sm")

# Supported intents
INTENTS = {
    "weather_query": ["weather", "rain", "temperature", "forecast", "climate"],
    "market_query": ["price", "market", "rate", "sell", "buy"],
    "disease_query": ["disease", "spots", "yellow", "fungus", "infection", "leaf"],
    "general_advice": ["how", "increase", "improve", "best", "tips"]
}

def detect_intent(text: str) -> str:
    text_lower = text.lower()
    for intent, keywords in INTENTS.items():
        for keyword in keywords:
            if keyword in text_lower:
                return intent
    return "general_advice"

def extract_entities(text: str) -> dict:
    doc = nlp(text)
    entities = {
        "crop": None,
        "city": None,
        "symptom": None
    }

    for ent in doc.ents:
        if ent.label_ == "GPE":   # City / Location
            entities["city"] = ent.text

    # Simple crop & symptom detection (rule-based)
    crops = ["rice", "wheat", "tomato", "potato", "corn", "cotton"]
    symptoms = ["yellow", "spots", "brown", "dry", "wilting", "fungus"]

    for token in doc:
        if token.text.lower() in crops:
            entities["crop"] = token.text
        if token.text.lower() in symptoms:
            entities["symptom"] = token.text

    return entities

def nlp_agent(text: str) -> dict:
    return {
        "intent": detect_intent(text),
        "entities": extract_entities(text)
    }
