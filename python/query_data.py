import sqlite3

conn = sqlite3.connect("iot_learning.db")
cursor = conn.cursor()

print("\n================ USERS ================\n")
cursor.execute("SELECT * FROM users")
for row in cursor.fetchall():
    print(row)

print("\n================ DEVICES ================\n")
cursor.execute("SELECT * FROM devices")
for row in cursor.fetchall():
    print(row)

print("\n================ SENSOR READINGS (LATEST FIRST) ================\n")
cursor.execute("""
SELECT * FROM sensor_readings
ORDER BY timestamp DESC
""")
for row in cursor.fetchall():
    print(row)

print("\n================ ACTIVITY LOGS ================\n")
cursor.execute("SELECT * FROM activity_logs")
for row in cursor.fetchall():
    print(row)

conn.close()