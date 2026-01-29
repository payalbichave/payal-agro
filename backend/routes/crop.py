from fastapi import APIRouter, UploadFile, File

router = APIRouter()

@router.post("/crop/detect")
def detect_crop(image: UploadFile = File(...)):
    return {
        "filename": image.filename,
        "prediction": "Crop route is working"
    }
