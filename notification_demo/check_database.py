"""
Quick script to check database contents
"""
import sqlite3
import os

db_path = os.path.join(os.path.dirname(__file__), 'notifications.db')
conn = sqlite3.connect(db_path)
cursor = conn.cursor()

print("=" * 80)
print("DATABASE CONTENTS CHECK")
print("=" * 80)

# Check notification states
print("\n=== NOTIFICATION STATES ===")
cursor.execute("SELECT * FROM notification_states")
rows = cursor.fetchall()
if rows:
    for row in rows:
        print(f"\nID: {row[0]}")
        print(f"  Username: {row[1]}")
        print(f"  Type: {row[2]}")
        print(f"  State: {row[3]}")
        print(f"  Last Shown: {row[4]}")
        print(f"  Next Show: {row[5]}")
        print(f"  Snooze Count: {row[6]}")
        print(f"  Completed At: {row[7]}")
else:
    print("No notification states found")

# Check responses
print("\n=== RECENT RESPONSES (Last 10) ===")
cursor.execute("SELECT * FROM responses ORDER BY timestamp DESC LIMIT 10")
rows = cursor.fetchall()
if rows:
    for row in rows:
        print(f"\n{row[4]}")
        print(f"  User: {row[1]}")
        print(f"  Type: {row[2]}")
        print(f"  Action: {row[3]}")
else:
    print("No responses found")

# Statistics
print("\n=== STATISTICS ===")
cursor.execute("SELECT COUNT(*) FROM notification_states")
print(f"Total notification states: {cursor.fetchone()[0]}")

cursor.execute("SELECT COUNT(*) FROM responses")
print(f"Total responses logged: {cursor.fetchone()[0]}")

cursor.execute("SELECT notification_type, COUNT(*) FROM responses GROUP BY notification_type")
print("\nResponses by type:")
for row in cursor.fetchall():
    print(f"  {row[0]}: {row[1]}")

conn.close()
print("\n" + "=" * 80)

# Made with Bob
