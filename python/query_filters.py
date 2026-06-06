import sqlite3

conn = sqlite3.connect("iot_learning.db")
cursor = conn.cursor()

print("\n=== ACTIVE USERS ===\n")
cursor.execute("SELECT * FROM users WHERE is_active = 1")
for row in cursor.fetchall():
    print(row)

print("\n=== DEVICES THAT ARE ON ===\n")
cursor.execute("SELECT * FROM devices WHERE status = 'ON'")
for row in cursor.fetchall():
    print(row)

print("\n=== HIGH POWER DEVICES (>50) ===\n")
cursor.execute("SELECT * FROM devices WHERE power_level > 50")
for row in cursor.fetchall():
    print(row)

print("\n=== LATEST SENSOR READING ===\n")
cursor.execute("""
SELECT * FROM sensor_readings
ORDER BY timestamp DESC
LIMIT 1
""")
print(cursor.fetchone())

print("\n=== HIGH TEMPERATURE READINGS (>25) ===\n")
cursor.execute("SELECT * FROM sensor_readings WHERE temperature > 25")
for row in cursor.fetchall():
    print(row)

conn.close()