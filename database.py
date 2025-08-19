import sqlite3
from datetime import datetime


def create_db():

    conn = sqlite3.connect("music.db")
    c = conn.cursor()
    c.execute("""
    CREATE TABLE IF NOT EXISTS new_albums(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        artist TEXT,
        title TEXT,
        genre TEXT,
        release_date DATE,
        UNIQUE(artist, title))
    """)
    c.execute("""
    CREATE TABLE IF NOT EXISTS new_tracks(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        artist TEXT,
        title TEXT,
        genre TEXT,
        release_date DATE,
        UNIQUE(artist, title))
    """)
    c.execute("""
    CREATE TABLE IF NOT EXISTS new_reissues(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        artist TEXT,
        title TEXT,
        genre TEXT,
        release_date DATE,
        UNIQUE(artist, title))
    """)
    conn.commit()
    conn.close()

def insert_data(data, type):
    conn = sqlite3.connect("music.db")
    c = conn.cursor()
    for i in data:
        artist = i['artist']
        title = i['title']
        genre = i['genre']
        release_date = i['release_date']

        iso_date = datetime.strptime(release_date, "%B %d, %Y").strftime("%Y-%m-%d")
        c.execute(f"""
        INSERT INTO {type} (artist, title, genre, release_date)
        SELECT ?, ?, ?, ?
        WHERE NOT EXISTS (
        SELECT 1 FROM {type} 
        WHERE artist = ? AND title = ?
    )
        """, (artist, title, genre, iso_date, artist, title))
    
    conn.commit()
    conn.close()