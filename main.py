import sqlite3
conn = sqlite3.connect("court.db")
cursor = conn.cursor()

cursor.execute("SELECT * FROM advocates")
print(cursor.fetchall())

conn.close()