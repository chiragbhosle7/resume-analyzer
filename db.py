import mysql.connector
from config import DB_CONFIG

def get_connection():
    return mysql.connector.connect(**DB_CONFIG)

def init_db():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS candidates (
            id INT AUTO_INCREMENT PRIMARY KEY,
            name VARCHAR(100),
            skills TEXT
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS jobs (
            id INT AUTO_INCREMENT PRIMARY KEY,
            role VARCHAR(100),
            skills TEXT
        )
    """)

    conn.commit()
    conn.close()

def insert_candidate(name, skills):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO candidates (name, skills) VALUES (%s, %s)",
        (name, ",".join(skills))
    )

    conn.commit()
    conn.close()
