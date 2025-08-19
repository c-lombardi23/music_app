from fastapi import FastAPI
from query_db import *

app = FastAPI()

@app.get("/")
async def root():
    return {"message": "Hello World!"}

@app.get("/new_albums")
async def new_music(limit: int = 10):
    return {"new_albums": get_new_albums(limit)}

@app.get("/new_tracks")
async def new_tracks(limit: int = 10):
    return {"new_tracks": get_new_tracks(limit)}

@app.get("/new_reissues")
async def new_reisusses(limit: int = 10):
    return {"new_reissues": get_new_reissues(limit)}