from fastapi import APIRouter

router = APIRouter()

@router.get("/weather")
def get_weather(city: str):
    return {
        "city": city,
        "advice": "Weather route is working"
    }
