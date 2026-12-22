import sqlite3
import os

DB_NAME = "sensor.db"

def get_connection():
    conn = sqlite3.connect(DB_NAME)
    conn.execute("""
        CREATE TABLE IF NOT EXISTS sensor_data (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            temperature REAL,
            humidity REAL,
            vibration REAL,
            status TEXT,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    """)
    conn.commit()
    return conn

def insert_sensor_data(temp, humidity, vibration, status):
    conn = get_connection()
    conn.execute(
        "INSERT INTO sensor_data (temperature, humidity, vibration, status) VALUES (?, ?, ?, ?)",
        (temp, humidity, vibration, status)
    )
    conn.commit()
    conn.close()

def get_all_data(limit=10):
    conn = get_connection()
    cursor = conn.execute(
        "SELECT id, temperature, humidity, vibration, status, timestamp FROM sensor_data ORDER BY id DESC LIMIT ?",
        (limit,)
    )
    rows = cursor.fetchall()
    conn.close()
    return rows