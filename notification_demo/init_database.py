"""
Database Initialization Script for Employee Notification System Demo
Creates the SQLite database with required tables for notification state management
"""

import sqlite3
import os
import sys
from datetime import datetime

def init_database():
    """
    Initialize the SQLite database with notification_states and responses tables.
    This implements Phase 2: Database Implementation (Items 6-7) from DEMO_TODO_LIST.md
    """

    # Database file path
    db_path = os.path.join(os.path.dirname(__file__), 'notifications.db')

    print("=" * 60)
    print("DATABASE INITIALIZATION")
    print("=" * 60)
    print(f"Database Path: {db_path}")
    print(f"Timestamp: {datetime.now().isoformat()}")
    print()

    try:
        # Connect to SQLite database (creates file if it doesn't exist)
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()

        print("[OK] Database connection established")
        print()

        # ===================================================================
        # ITEM 6: Create notification_states table
        # ===================================================================
        print("Creating notification_states table...")

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS notification_states (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT NOT NULL,
                notification_type TEXT NOT NULL,
                current_state TEXT NOT NULL,
                last_shown TIMESTAMP,
                next_show TIMESTAMP,
                snooze_count INTEGER DEFAULT 0,
                completed_at TIMESTAMP,
                week_number INTEGER,
                data TEXT
            )
        """)

        print("[OK] notification_states table created successfully")
        print("  Columns:")
        print("    - id: INTEGER PRIMARY KEY AUTOINCREMENT")
        print("    - username: TEXT NOT NULL")
        print("    - notification_type: TEXT NOT NULL (training/timesheet)")
        print("    - current_state: TEXT NOT NULL (PENDING/SNOOZED/COMPLETED)")
        print("    - last_shown: TIMESTAMP")
        print("    - next_show: TIMESTAMP")
        print("    - snooze_count: INTEGER DEFAULT 0")
        print("    - completed_at: TIMESTAMP")
        print("    - week_number: INTEGER")
        print("    - data: TEXT (for JSON extra data)")
        print()

        # ===================================================================
        # ITEM 7: Create responses table
        # ===================================================================
        print("Creating responses table...")

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS responses (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT NOT NULL,
                notification_type TEXT NOT NULL,
                action TEXT NOT NULL,
                timestamp TIMESTAMP NOT NULL
            )
        """)

        print("[OK] responses table created successfully")
        print("  Columns:")
        print("    - id: INTEGER PRIMARY KEY AUTOINCREMENT")
        print("    - username: TEXT NOT NULL")
        print("    - notification_type: TEXT NOT NULL")
        print("    - action: TEXT NOT NULL (Completed/Remind Later/Open Link/Yes/No)")
        print("    - timestamp: TIMESTAMP NOT NULL")
        print()

        # Commit changes
        conn.commit()
        print("[OK] Database changes committed")
        print()

        # Verify tables were created
        print("Verifying table creation...")
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
        tables = cursor.fetchall()

        print(f"[OK] Found {len(tables)} table(s):")
        for table in tables:
            print(f"  - {table[0]}")
        print()

        # Get table info for verification
        print("Table Structure Verification:")
        print("-" * 60)

        # notification_states structure
        cursor.execute("PRAGMA table_info(notification_states)")
        columns = cursor.fetchall()
        print("\nnotification_states table:")
        for col in columns:
            print(f"  {col[1]:20} {col[2]:15} {'NOT NULL' if col[3] else ''} {'DEFAULT ' + str(col[4]) if col[4] else ''}")

        # responses structure
        cursor.execute("PRAGMA table_info(responses)")
        columns = cursor.fetchall()
        print("\nresponses table:")
        for col in columns:
            print(f"  {col[1]:20} {col[2]:15} {'NOT NULL' if col[3] else ''}")

        print()
        print("=" * 60)
        print("DATABASE INITIALIZATION COMPLETE")
        print("=" * 60)
        print(f"[OK] Database file: {db_path}")
        print("[OK] notification_states table: 10 columns")
        print("[OK] responses table: 5 columns")
        print("[OK] Ready for use by notification_demo.py")
        print()

        # Close connection
        conn.close()

        return True

    except sqlite3.Error as e:
        print(f"[ERROR] Database error: {e}")
        return False
    except Exception as e:
        print(f"[ERROR] Unexpected error: {e}")
        return False


def verify_database():
    """
    Verify the database exists and has the correct structure.
    """
    db_path = os.path.join(os.path.dirname(__file__), 'notifications.db')

    if not os.path.exists(db_path):
        print(f"[ERROR] Database file not found: {db_path}")
        return False

    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()

        # Check notification_states table
        cursor.execute("SELECT COUNT(*) FROM sqlite_master WHERE type='table' AND name='notification_states'")
        if cursor.fetchone()[0] == 0:
            print("[ERROR] notification_states table not found")
            return False

        # Check responses table
        cursor.execute("SELECT COUNT(*) FROM sqlite_master WHERE type='table' AND name='responses'")
        if cursor.fetchone()[0] == 0:
            print("[ERROR] responses table not found")
            return False

        # Verify column count
        cursor.execute("PRAGMA table_info(notification_states)")
        if len(cursor.fetchall()) != 10:
            print("[ERROR] notification_states table has incorrect number of columns")
            return False

        cursor.execute("PRAGMA table_info(responses)")
        if len(cursor.fetchall()) != 5:
            print("[ERROR] responses table has incorrect number of columns")
            return False

        conn.close()

        print("[OK] Database verification successful")
        return True

    except Exception as e:
        print(f"[ERROR] Verification error: {e}")
        return False


if __name__ == "__main__":
    """
    Main entry point for database initialization.
    Run this script to create the database and tables.
    """
    print("\n")
    success = init_database()

    if success:
        print("\nRunning verification...")
        verify_database()
        print("\n[OK] Database is ready for use!")
        print("\nNext steps:")
        print("  1. Run 'python notification_demo.py' to start the demo")
        print("  2. Check notifications.db with DB Browser for SQLite")
        print()
    else:
        print("\n[ERROR] Database initialization failed!")
        print("Please check the error messages above.")
        print()

# Made with Bob
