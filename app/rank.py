import openai
import os

openai.api_key = os.getenv("OPENAI_API_KEY")

def rank_listings(listings, university, budget, preferences):
    results = []
    for flat in listings:
        prompt = (
            f"Is this flat suitable for a university student? "
            f"Listing: {flat['title']}, price: {flat['price']} per week, "
            f"distance to {university}, preferences: {preferences}. "
            "Rate suitability (0-10) and give a short explanation."
        )
        response = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",
            messages=[{"role": "user", "content": prompt}]
        )
        output = response["choices"][0]["message"]["content"]
        # Try to extract score; fallback to 0
        import re
        score_search = re.search(r"(?:score|rate)[^\d]*(\d{1,2})", output, re.IGNORECASE)
        score = int(score_search.group(1)) if score_search else 0
        results.append({
            "title": flat["title"],
            "price": flat["price"],
            "url": flat["url"],
            "score": score,
            "explanation": output
        })
    results.sort(key=lambda x: -x["score"])
    return results
