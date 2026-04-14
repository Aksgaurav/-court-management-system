import sqlite3
from datetime import datetime, timedelta

# ---------- ADD CASE ----------
def add_case():
    title = input("Enter case title: ")
    client = input("Enter client name: ")
    desc = input("Enter description: ")

    conn = sqlite3.connect("court.db")
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO cases (title, client, description) VALUES (?, ?, ?)",
        (title, client, desc)
    )

    conn.commit()
    conn.close()


# ---------- ADD ADVOCATE ----------
def add_advocate():
    name = input("Enter advocate name: ")
    specialization = input("Enter specialization: ")
    experience = int(input("Enter experience: "))
    fees = int(input("Enter fees: "))

    conn = sqlite3.connect("court.db")
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO advocates (name, specialization, experience, fees) VALUES (?, ?, ?, ?)",
        (name, specialization, experience, fees)
    )

    conn.commit()
    conn.close()


# ---------- SEARCH ADVOCATE ----------
def search_advocate():
    keyword = input("Enter specialization: ")

    conn = sqlite3.connect("court.db")
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM advocates WHERE LOWER(specialization) LIKE ?",
        ('%' + keyword.lower() + '%',)
    )

    results = cursor.fetchall()

    if not results:
        print("No advocates found")

    for row in results:
        print(f"Name: {row[0]} | Specialization: {row[1]} | Exp: {row[2]} yrs | Fees: ₹{row[3]}")

    conn.close()


# ---------- SIGNUP ----------
def signup():
    username = input("Enter username: ")
    password = input("Enter password: ")
    role = input("Enter role (client/advocate): ")

    conn = sqlite3.connect("court.db")
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO users (username, password, role, attempts, last_attempt) VALUES (?, ?, ?, 0, NULL)",
        (username, password, role)
    )

    conn.commit()
    conn.close()

    print("Signup successful")


# ---------- LOGIN ----------
def login():
    while True:
        username = input("Enter username: ")
        password = input("Enter password: ")

        conn = sqlite3.connect("court.db")
        cursor = conn.cursor()

        cursor.execute(
            "SELECT password, role, attempts, last_attempt FROM users WHERE username=?",
            (username,)
        )

        user = cursor.fetchone()

        if user:
            db_password, role, attempts, last_attempt = user

            if attempts >= 5 and last_attempt:
                last_time = datetime.strptime(last_attempt, "%Y-%m-%d %H:%M:%S")
                if datetime.now() < last_time + timedelta(hours=24):
                    print("Account locked for 24 hours")
                    conn.close()
                    return None

            if password == db_password:
                print("Login Successful")

                cursor.execute(
                    "UPDATE users SET attempts=0 WHERE username=?",
                    (username,)
                )

                conn.commit()
                conn.close()
                return role

            else:
                attempts += 1
                print(f"Wrong password! Attempts left: {5 - attempts}")

                cursor.execute(
                    "UPDATE users SET attempts=?, last_attempt=? WHERE username=?",
                    (attempts, datetime.now().strftime("%Y-%m-%d %H:%M:%S"), username)
                )

                conn.commit()

        else:
            print("User not found")

        conn.close()


# ---------- SEND REQUEST ----------
def send_request():
    case_id = input("Enter case ID: ")
    advocate_name = input("Enter your name: ")

    conn = sqlite3.connect("court.db")
    cursor = conn.cursor()

    # VALIDATION
    cursor.execute("SELECT * FROM cases WHERE id=?", (case_id,))
    case = cursor.fetchone()

    if not case:
        print("Invalid Case ID")
        conn.close()
        return

    cursor.execute(
        "INSERT INTO requests (case_id, advocate_name, status) VALUES (?, ?, ?)",
        (case_id, advocate_name, "pending")
    )

    conn.commit()
    conn.close()

    print("Request sent")


# ---------- VIEW REQUEST ----------
def view_requests():
    case_id = input("Enter case ID: ")

    conn = sqlite3.connect("court.db")
    cursor = conn.cursor()

    cursor.execute("""
        SELECT cases.id, cases.title, requests.advocate_name, requests.status
        FROM requests
        JOIN cases ON requests.case_id = cases.id
        WHERE cases.id = ?
    """, (case_id,))

    results = cursor.fetchall()

    if not results:
        print("No requests found")

    for row in results:
        print(f"Case ID: {row[0]} | Title: {row[1]} | Advocate: {row[2]} | Status: {row[3]}")

    conn.close()


# ---------- ACCEPT REQUEST ----------
def accept_request():
    case_id = input("Enter case ID: ")
    advocate_name = input("Enter advocate name: ")

    conn = sqlite3.connect("court.db")
    cursor = conn.cursor()

    cursor.execute(
        "UPDATE requests SET status='accepted' WHERE case_id=? AND advocate_name=?",
        (case_id, advocate_name)
    )

    conn.commit()
    conn.close()

    print("Request accepted")


# ---------- CLIENT MENU ----------
def client_menu():
    while True:
        print("\n--- Client Menu ---")
        print("1. Add Case")
        print("2. Search Advocate")
        print("3. View Requests")
        print("4. Accept Advocate")
        print("5. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            add_case()
        elif choice == "2":
            search_advocate()
        elif choice == "3":
            view_requests()
        elif choice == "4":
            accept_request()
        elif choice == "5":
            break
        else:
            print("Invalid choice")


# ---------- ADVOCATE MENU ----------
def advocate_menu():
    while True:
        print("\n--- Advocate Menu ---")
        print("1. View Cases")
        print("2. Send Request")
        print("3. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            conn = sqlite3.connect("court.db")
            cursor = conn.cursor()

            cursor.execute("SELECT * FROM cases")
            results = cursor.fetchall()

            for row in results:
                print(f"ID: {row[0]} | Title: {row[1]} | Client: {row[2]} | Desc: {row[3]}")

            conn.close()

        elif choice == "2":
            send_request()
        elif choice == "3":
            break
        else:
            print("Invalid choice")


# ---------- MAIN ----------
choice = input("1. Signup  2. Login: ")

if choice == "1":
    signup()

elif choice == "2":
    role = login()

    if role == "client":
        client_menu()
    elif role == "advocate":
        advocate_menu()