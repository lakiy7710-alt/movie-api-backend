from fastapi import FastAPI
import cloudscraper
from bs4 import BeautifulSoup

app = FastAPI()
scraper = cloudscraper.create_scraper()

@app.get("/")
def home():
    return {"message": "Movie API is Running!"}

@app.get("/search")
def search_movie(name: str):
    # Vegamovies ka search URL
    url = f"https://vegamovies.ngo{name.replace(' ', '+')}"
    response = scraper.get(url)
    soup = BeautifulSoup(response.text, 'html.parser')
    
    results = []
    # Movies ke titles aur links nikalna
    for post in soup.find_all('div', class_='content-area'):
        title = post.find('h2').text if post.find('h2') else "No Title"
        link = post.find('a')['href'] if post.find('a') else "No Link"
        results.append({"title": title, "link": link})
        
    return {"movies": results}
