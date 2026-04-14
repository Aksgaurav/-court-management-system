import sqlite3

conn = sqlite3.connect("court.db")
cursor = conn.cursor()

# dummy advocates insert
cursor.executemany(
    "INSERT INTO advocates (name, specialization, experience, fee) VALUES (?, ?, ?, ?)",
    [
        ("Rahul", "criminal", 5, 5000),
        ("Amit", "civil", 3, 3000),
        ("Priya", "family", 7, 7000)
    ]
)

conn.commit()

# check
cursor.execute("SELECT * FROM advocates")
print(cursor.fetchall())

conn.close()