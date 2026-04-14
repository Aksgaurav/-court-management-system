import sqlite3
conn = sqlite3.connect ("court.db")
cursor = conn.cursor()

cursor.execute ("CREATE TABLE IF NOT EXISTS cases (title TEXT,client TEXT, description TEXT)")

# ---------- CASES ----------
cursor.execute("DROP TABLE IF EXISTS cases")

cursor.execute("""
CREATE TABLE cases (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT,
    client TEXT,
    description TEXT
)
""")

#-----------ADVOCATE---------------
cursor.execute("""
  CREATE TABLE IF NOT EXISTS advocates (name TEXT,
  specialization TEXT,
  experience INTEGER,
  fee INTEGER
  )""")
#----------USER------------------
cursor.execute("DROP TABLE IF EXISTS users")
# ✅ naya create
cursor.execute("""
CREATE TABLE users (
    username TEXT,
    password TEXT,
    role TEXT,
    attempts INTEGER DEFAULT 0,
    last_attempt TEXT
)
""")

#------REQUESTS------
cursor.execute("DROP TABLE IF EXISTS requests")

cursor.execute("""
CREATE TABLE requests (
    case_id INTEGER,
    advocate_name TEXT,
    status TEXT
)
""")
conn.commit()
conn.close()