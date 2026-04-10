from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.weather import router as weather_router

app = FastAPI(title="Weather App API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {"message": "Weather API is running"}

app.include_router(weather_router, prefix="/api")