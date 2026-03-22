import sqlite3

conn = sqlite3.connect('budget.db')
try:
    cursor = conn.cursor()
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
    tables = cursor.fetchall()
    print("Tables:", tables)
    if ('users',) in tables:
        cursor.execute("SELECT * FROM users;")
        users = cursor.fetchall()
        print("\nUsers:")
        for user in users:
            print(user)
    else:
        print("\nTable 'users' does not exist!")
except Exception as e:
    print("Error:", e)
finally:
    conn.close()
