import google.generativeai as genai
import os

genai.configure(api_key=os.getenv("AIzaSyAdGyVu_ugp0is-ogl4RwT-ePfXnLTjYoE"))

model = genai.GenerativeModel(
    model_name="gemini-1.5-flash",
    system_instruction=(
        "You are an agricultural AI assistant for farmers. "
        "Answer in simple, clear language. "
        "Give practical farming advice. "
        "If the question is vague, ask for location, crop, or season. "
        "Do not give medical advice."
    )
)

def general_agent(query: str) -> str:
    response = model.generate_content(query)
    return response.text.strip()
