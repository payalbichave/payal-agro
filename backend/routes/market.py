from fastapi import APIRouter

router = APIRouter()

@router.get("/market/price")
def predict_price(crop: str):
    return {
        "crop": crop,
        "predicted_price": "Market route is working"
    }
