import sqlite3
import datetime

conn = sqlite3.connect("iot_learning.db")
cursor = conn.cursor()

now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

# USERS
cursor.execute("""
INSERT INTO users (username, email, age, is_active, created_at)
VALUES (?, ?, ?, ?, ?)
""", ("admin", "admin@example.com", 30, 1, now))

cursor.execute("""
INSERT INTO users (username, email, age, is_active, created_at)
VALUES (?, ?, ?, ?, ?)
""", ("john", "john@example.com", 25, 1, now))

# DEVICES
cursor.execute("""
INSERT INTO devices (device_name, location, device_type, status, power_level, install_date)
VALUES (?, ?, ?, ?, ?, ?)
""", ("Living Room Light", "Living Room", "Light", "ON", 75, now))

cursor.execute("""
INSERT INTO devices (device_name, location, device_type, status, power_level, install_date)
VALUES (?, ?, ?, ?, ?, ?)
""", ("Bedroom Fan", "Bedroom", "Fan", "OFF", 40, now))

# SENSOR DATA
cursor.execute("""
INSERT INTO sensor_readings (device_id, timestamp, temperature, humidity, light_level)
VALUES (?, ?, ?, ?, ?)
""", (1, now, 24.5, 60.2, 70))

cursor.execute("""
INSERT INTO sensor_readings (device_id, timestamp, temperature, humidity, light_level)
VALUES (?, ?, ?, ?, ?)
""", (2, now, 26.1, 55.0, 30))

# LOGS
cursor.execute("""
INSERT INTO activity_logs (timestamp, username, action)
VALUES (?, ?, ?)
""", (now, "admin", "Initial system setup"))

cursor.execute("""
INSERT INTO activity_logs (timestamp, username, action)
VALUES (?, ?, ?)
""", (now, "john", "User login"))

conn.commit()
conn.close()

print("Data inserted successfully!")