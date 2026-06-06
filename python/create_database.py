import sqlite3

# Create or open database
conn = sqlite3.connect("iot_learning.db")

cursor = conn.cursor()

# -------------------------
# USERS TABLE
# -------------------------
cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT NOT NULL,
    email TEXT UNIQUE,
    age INTEGER,
    is_active INTEGER,
    created_at TEXT
)
""")

# -------------------------
# DEVICES TABLE
# -------------------------
cursor.execute("""
CREATE TABLE IF NOT EXISTS devices (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    device_name TEXT NOT NULL,
    location TEXT,
    device_type TEXT,
    status TEXT,
    power_level INTEGER,
    install_date TEXT
)
""")

# -------------------------
# SENSOR READINGS TABLE
# -------------------------
cursor.execute("""
CREATE TABLE IF NOT EXISTS sensor_readings (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    device_id INTEGER,
    timestamp TEXT,
    temperature REAL,
    humidity REAL,
    light_level INTEGER
)
""")

# -------------------------
# ACTIVITY LOGS TABLE
# -------------------------
cursor.execute("""
CREATE TABLE IF NOT EXISTS activity_logs (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    timestamp TEXT,
    username TEXT,
    action TEXT
)
""")

conn.commit()

print("Database created successfully.")
print("Tables created:")
print("- users")
print("- devices")
print("- sensor_readings")
print("- activity_logs")

conn.close()
