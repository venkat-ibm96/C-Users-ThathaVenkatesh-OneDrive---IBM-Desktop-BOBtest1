import sqlite3
from datetime import datetime

# Connect to database
conn = sqlite3.connect('notifications.db')
cursor = conn.cursor()

# Get table schema
cursor.execute("PRAGMA table_info(notification_states)")
columns = cursor.fetchall()
print("Table schema:")
for col in columns:
    print(f"  Column: {col[1]} ({col[2]})")

# Get the latest state for timesheet
cursor.execute("SELECT * FROM notification_states WHERE notification_type='timesheet' ORDER BY id DESC LIMIT 1")
current_state = cursor.fetchone()
print(f"\nCurrent latest state:")
print(f"  ID: {current_state[0]}")
print(f"  Username: {current_state[1]}")
print(f"  Type: {current_state[2]}")
print(f"  State: {current_state[3]}")
print(f"  Week: {current_state[8]}")

# Delete the latest state to reset for retesting
print("\nDeleting the latest state to reset for retesting...")
cursor.execute("DELETE FROM notification_states WHERE id = (SELECT id FROM notification_states WHERE notification_type='timesheet' ORDER BY id DESC LIMIT 1)")
conn.commit()

# Insert a new IDLE state for retesting
print("Inserting new IDLE state for retesting...")
cursor.execute("""
    INSERT INTO notification_states
    (username, notification_type, current_state, last_shown, next_show, snooze_count, completed_at, week_number, data)
    VALUES (?, 'timesheet', 'IDLE', NULL, NULL, 0, NULL, NULL, NULL)
""", ('Venkatesh',))
conn.commit()

print("\n✓ Status reset to IDLE - ready for retesting!")
print("✓ The timesheet notification will show immediately on the next check.")
print("✓ You can now test the notification flow again from the beginning.")

conn.close()
print("\nDatabase update complete!")

# Made with Bob
