import sys
import requests
import os

from dotenv import load_dotenv
load_dotenv()
API_KEY = os.getenv('API_KEY')


BASE_URL = "https://api.themoviedb.org/3"



if len(sys.argv) < 3 or sys.argv[1] != "--type":
    print("Usage: python main.py --type [playing|popular|top|upcoming]")
    sys.exit()


movie_type = sys.argv[2]

endpoints = {
    "playing": "movie/now_playing",
    "popular": "movie/popular",
    "top": "movie/top_rated",
    "upcoming": "movie/upcoming"
}


if movie_type not in endpoints:
    print("Invalid type! Choose from: playing, popular, top, upcoming")
    sys.exit()


url = f"{BASE_URL}/{endpoints[movie_type]}?api_key={API_KEY}&language=en-US&page=1"
response = requests.get(url)


if response.status_code != 200:
    print("Error fetching data:", response.status_code)
    sys.exit()

data = response.json()
for movie in data['results'][:10]:
    print(f"{movie['title']} ({movie['release_date']}) - Rating: {movie['vote_average']}")
