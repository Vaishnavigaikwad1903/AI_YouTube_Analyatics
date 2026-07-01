import requests

API_KEY = "YOUTUBE_API_KEY"

url = "https://www.googleapis.com/youtube/v3/search"

params = {
    "part": "snippet",
    "q": "MrBeast",
    "type": "channel",
    "maxResults": 1,
    "key": API_KEY
}

r = requests.get(url, params=params)

print(r.status_code)
print(r.text)