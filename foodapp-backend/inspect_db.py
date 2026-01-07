import sqlite3
import os

def inspect_table():
    db_path = os.path.join(os.getcwd(), 'db.sqlite3')
    print(f"Inspecting DB at: {db_path}")
    
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    try:
        cursor.execute("PRAGMA table_info(users_userprofile)")
        columns = cursor.fetchall()
        print("Columns in users_userprofile:")
        for col in columns:
            print(col)
    except Exception as e:
        print(f"Error: {e}")
    finally:
        conn.close()

if __name__ == "__main__":
    inspect_table()
