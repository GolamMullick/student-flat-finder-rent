import requests
from bs4 import BeautifulSoup

def fetch_listings(university, budget):
    suburb = university_to_suburb(university)
    url = f"https://www.realestate.com.au/rent/in-{suburb}/list-1"
    response = requests.get(url, headers={"User-Agent": "Mozilla/5.0"})
    soup = BeautifulSoup(response.text, "html.parser")
    flats = []
    for listing in soup.select(".results-card"):
        title = listing.select_one(".details").get_text(strip=True) if listing.select_one(".details") else "No Title"
        price = parse_price(listing.select_one(".property-price").text if listing.select_one(".property-price") else "")
        link = listing.select_one("a")["href"] if listing.select_one("a") else ""
        flats.append({
            "title": title,
            "price": price,
            "url": "https://www.realestate.com.au" + link if link.startswith("/") else link
        })
    return [f for f in flats if f["price"] <= budget]

def university_to_suburb(university):
    mapping = {
        "University of Wollongong": "Wollongong",
        "UNSW": "Kensington",
        "University of Sydney": "Camperdown",
    }
    return mapping.get(university, university.replace(" ", "-"))

def parse_price(price_str):
    try:
        digits = "".join(c for c in price_str if c.isdigit())
        return int(digits) if digits else 0
    except:
        return 0
