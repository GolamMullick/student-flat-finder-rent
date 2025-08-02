from fastapi import FastAPI
from app.api import router

app = FastAPI(
    title="Student Flat Finder AI API",
    description="Find student-friendly flats from realestate.com.au using GenAI",
    version="1.0"
)
app.include_router(router)
