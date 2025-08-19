from fastapi import FastAPI, HTTPException
from query_db import *
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv
import os
import requests

load_dotenv()

CLIENT_ID = os.getenv("SPOTIFY_CLIENT_ID")
CLIENT_SECRET = os.getenv("SPOTIFY_CLIENT_SECRET")

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

def get_spotify_token():
    url = "https://accounts.spotify.com/api/token"
    response = requests.post(
        url,
        data={"grant_type": "client_credentials"},
        auth=(CLIENT_ID, CLIENT_SECRET)
    )
    if response.status_code != 200:
        raise HTTPException(status_code=500, detail="Failed to authenticate with Spotify!")
    return response.json()["access_token"]

@app.get("/")
async def root():
    return {"message": "Hello World!"}

@app.get("/spotify/search")
async def search_spotify(query:str, type: str = "track"):
    token = get_spotify_token()
    search_url = "https://api.spotify.com/v1/search"
    headers = {"Authorization": f"Bearer {token}"}
    params = {"q": query, "type": type, "limit": 5}
    response = requests.get(search_url, headers=headers, params=params)
    if response.status_code != 200:
        raise HTTPException(status_code=response.status_code, detail=response.json())
    
    return response.json()

@app.get("/new_albums")
async def new_music(limit: int = 10):
    return {"new_albums": get_new_albums(limit)}

@app.get("/new_tracks")
async def new_tracks(limit: int = 10):
    return {"new_tracks": get_new_tracks(limit)}

@app.get("/new_reissues")
async def new_reissues(limit: int = 10):
    return {"new_reissues": get_new_reissues(limit)}