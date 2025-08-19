import sqlite3
from pitchfork_scrape import get_music_info
from database import create_db, insert_data


create_db()
album_info, track_info, reissue_info = get_music_info()

try:
    insert_data(album_info, "new_albums")
    insert_data(track_info, "new_tracks")
    insert_data(reissue_info, "new_reissues")
    print("All data inserted successfully!")
except sqlite3.Error as e:
    print(f"SQLite error: {e}")



