"""
Clean and reset the database for fresh testing.
Removes all old records and resets to initial state.
"""
import sqlite3
import os

db_path = os.path.join(os.path.dirname(__file__), 'notifications.db')

print("=" * 70)
print("DATABASE CLEANUP")
print("=" * 70)

conn = sqlite3.connect(db_path)
cursor = conn.cursor()

# Count existing records
cursor.execute("SELECT COUNT(*) FROM notification_states")
count = cursor.fetchone()[0]
print(f"[INFO] Found {count} existing records")

# Delete all records
print("[ACTION] Deleting all records...")
cursor.execute("DELETE FROM notification_states")
cursor.execute("DELETE FROM responses")
conn.commit()
print("[OK] All records deleted")

# Verify cleanup
cursor.execute("SELECT COUNT(*) FROM notification_states")
count = cursor.fetchone()[0]
print(f"[OK] Database now has {count} records")

print("\n[SUCCESS] Database cleaned successfully!")
print("[INFO] The system will create fresh records on next run")
print("=" * 70)

conn.close()

# Made with Bob
