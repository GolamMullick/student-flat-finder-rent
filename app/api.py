from fastapi import APIRouter, Form
from app.fetch import fetch_listings
from app.rank import rank_listings

router = APIRouter()

@router.post("/find_flats")
def find_flats(
    university: str = Form(...),
    budget: int = Form(...),
    preferences: str = Form("")
):
    listings = fetch_listings(university, budget)
    ranked = rank_listings(listings, university, budget, preferences)
    return {"results": ranked[:5]}
