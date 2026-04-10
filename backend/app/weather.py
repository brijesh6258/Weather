

from fastapi import APIRouter, HTTPException
from app.weather_service import fetch_weather

router = APIRouter()

@router.get("/weather")
def get_weather(city: str):
    try:
        return fetch_weather(city)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))