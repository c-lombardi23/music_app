import sqlite3

conn = sqlite3.connect("music.db")
c = conn.cursor()

c.execute("SELECT name FROM sqlite_master WHERE type='table';")
print("Tables:", c.fetchall())

# Check rows in your table
c.execute("SELECT * FROM new_albums ORDER BY release_date ASC;")
rows = c.fetchall()
for row in rows:
    print(row)

conn.close()