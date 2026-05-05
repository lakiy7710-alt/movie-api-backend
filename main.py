from fastapi import FastAPI
import cloudscraper
from bs4 import BeautifulSoup

app = FastAPI()

# Cloudscraper Cloudflare bypass karne mein madad karta hai
scraper = cloudscraper.create_scraper(
    browser={
        'browser': 'chrome',
        'platform': 'windows',
        'desktop': True
    }
)

@app.get("/")
def home():
    return {"message": "Movie API is Running Successfully!"}

@app.get("/search")
def search_movie(name: str):
    # Vegamovies ka naya working domain (NZ)
    base_url = "https://vegamovies.nz"
    search_url = f"{base_url}/?s={name.replace(' ', '+')}"
    
    try:
        response = scraper.get(search_url)
        soup = BeautifulSoup(response.text, 'html.parser')
        
        results = []
        # Vegamovies ke naye structure ke hisaab se scraping
        for post in soup.find_all('article'):
            title_tag = post.find('h3') or post.find('h2')
            link_tag = post.find('a')
            img_tag = post.find('img')

            if title_tag and link_tag:
                results.append({
                    "title": title_tag.text.strip(),
                    "link": link_tag['href'],
                    "poster": img_tag['src'] if img_tag else "No Image"
                })
        
        return {
            "status": "success",
            "count": len(results),
            "movies": results
        }
    except Exception as e:
        return {"status": "error", "message": str(e)}
