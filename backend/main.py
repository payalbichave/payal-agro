from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from routes.chat import router as chat_router
from routes.crop import router as crop_router
from routes.weather import router as weather_router
from routes.market import router as market_router

app = FastAPI()

# 🔐 CORS CONFIG
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
    "http://localhost:5173",
    "http://localhost:8080"
],

    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(chat_router)
app.include_router(crop_router)
app.include_router(weather_router)
app.include_router(market_router)

@app.get("/")
def root():
    return {"message": "Backend working"}
