# from fastapi import FastAPI
# from fastapi.middleware.cors import CORSMiddleware
# from app.weather import router as weather_router

# app = FastAPI(title="Weather App API")

# app.add_middleware(
#     CORSMiddleware,
#     allow_origins=["http://localhost:5173/"],  # frontend URL later can be added
#     allow_credentials=True,
#     allow_methods=["*"],
#     allow_headers=["*"],
# )
# python -m uvicorn main:app --reload
# app.include_router(weather_router, prefix="/api")
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.weather import router as weather_router

app = FastAPI(title="Weather App API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],  # React frontend URL
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {"message": "Weather API is running"}

app.include_router(weather_router, prefix="/api")