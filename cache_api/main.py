# import requests
# from bs4 import BeautifulSoup

# url = "https://www.example.com"
# response = requests.get(url)
# soup = BeautifulSoup(response.text, "html.parser")
# print(soup.title.text)

import time

import requests
from bs4 import BeautifulSoup
from fastapi import FastAPI

app = FastAPI()

# Cache storage 
cache_data = []
last_fetch = 0

@app.get("/news")
def get_news():
    global cache_data, last_fetch
    start = time.time()
    if time.time() - last_fetch > 60: # 1 minute cache expiry
        print("Fetching new data...")
        url = "https://news.ycombinator.com/"
        response = requests.get(url)
        soup = BeautifulSoup(response.text, "html.parser")
        cache_data = [
            item.text for item in soup.find_all("span", class_="titleline")
        ]
        last_fetch = time.time()
    else:
        print("Returning cached data...")
    end = time.time()
    time_taken = round(end - start, 4)
    print(f"Time taken: {time_taken} seconds")    
    
    return {
        "time_taken": time_taken,
        "data": cache_data[:5]
    }