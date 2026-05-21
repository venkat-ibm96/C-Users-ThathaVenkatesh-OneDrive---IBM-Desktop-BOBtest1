"""
Interactive Test Script for All Popup Functionalities
Tests timesheet popup, training popup, and completion checks.
"""

import sys
import os
from datetime import datetime

# Add parent directory to path
sys.path.insert(0, os.path.dirname(__file__))

from notification_demo import NotificationDemo


def print_header(title):
    """Print a formatted header."""
    print("\n" + "=" * 80)
    print(title.center(80))
    print("=" * 80)


def print_section(title):
    """Print a section header."""
    print("\n" + "-" * 80)
    print(title)
    print("-" * 80)


def test_timesheet_popup():
    """Test 1: Timesheet Notification Popup"""
    print_header("TEST 1: TIMESHEET NOTIFICATION POPUP")

    print("\n[INFO] This test will show the timesheet reminder popup")
    print("[INFO] You can test all three buttons:")
    print("  1. 'I've Completed It' - Marks as completed")
    print("  2. 'Remind Me Later' - Snoozes for configured duration")
    print("  3. 'Open Timesheet Link' - Opens link and closes popup")

    input("\nPress Enter to show the timesheet popup...")

    try:
        demo = NotificationDemo()
        demo.show_timesheet_popup()
        print("\n[OK] Timesheet popup test completed!")
        return True
    except Exception as e:
        print(f"\n[ERROR] Timesheet popup test failed: {e}")
        return False


def test_training_popup():
    """Test 2: Training Notification Popup"""
    print_header("TEST 2: TRAINING NOTIFICATION POPUP")

    print("\n[INFO] This test will show a training notification popup")
    print("[INFO] You can test all three buttons:")
    print("  1. 'I've Completed It' - Marks training as completed")
    print("  2. 'Remind Me Later' - Snoozes the notification")
    print("  3. 'Open Training Portal' - Opens portal and closes popup")

    input("\nPress Enter to show the training popup...")

    try:
        demo = NotificationDemo()

        # Create sample training info
        training_info = {
            'subject': 'URGENT: Cybersecurity Awareness Training - Deadline May 31',
            'from': 'training@ibm.com',
            'received': '2026-05-15T10:30:00Z',
            'body': 'Dear Employee,\n\nThis is a mandatory reminder...',
            'training_name': 'Cybersecurity Awareness Training',
            'deadline': 'May 31, 2026'
        }

        demo.show_training_popup(training_info)
        print("\n[OK] Training popup test completed!")
        return True
    except Exception as e:
        print(f"\n[ERROR] Training popup test failed: {e}")
        return False


def test_completion_check():
    """Test 3: Completion Check Popup"""
    print_header("TEST 3: COMPLETION CHECK POPUP")

    print("\n[INFO] This test shows the completion verification popup")
    print("[INFO] This appears after clicking 'Open Link' to verify completion")
    print("[INFO] You can test:")
    print("  1. 'Yes' - Marks as completed")
    print("  2. 'No' - Keeps as pending, will remind again")

    input("\nPress Enter to show the completion check popup...")

    try:
        demo = NotificationDemo()
        demo.show_completion_check()
        print("\n[OK] Completion check test completed!")
        return True
    except Exception as e:
        print(f"\n[ERROR] Completion check test failed: {e}")
        return False


def test_training_completion_check():
    """Test 4: Training Completion Check Popup"""
    print_header("TEST 4: TRAINING COMPLETION CHECK POPUP")

    print("\n[INFO] This test shows the training completion verification popup")
    print("[INFO] Similar to completion check but for training notifications")

    input("\nPress Enter to show the training completion check popup...")

    try:
        demo = NotificationDemo()

        training_info = {
            'subject': 'Leadership Skills Development Program',
            'training_name': 'Leadership Skills Development',
            'deadline': 'June 15, 2026'
        }

        demo.show_training_completion_check('training_1', training_info)
        print("\n[OK] Training completion check test completed!")
        return True
    except Exception as e:
        print(f"\n[ERROR] Training completion check test failed: {e}")
        return False


def test_modal_behavior():
    """Test 5: Modal Popup Behavior"""
    print_header("TEST 5: MODAL POPUP BEHAVIOR")

    print("\n[INFO] This test verifies that popups are truly modal")
    print("[INFO] When a popup appears:")
    print("  - You cannot click outside it")
    print("  - You cannot close it with X button")
    print("  - You must respond via buttons")
    print("  - It blocks all other operations")

    input("\nPress Enter to test modal behavior with a timesheet popup...")

    try:
        demo = NotificationDemo()
        print("\n[ACTION] Try to:")
        print("  1. Click outside the popup (won't work)")
        print("  2. Press the X button (disabled)")
        print("  3. Switch to another window (blocked)")
        print("  4. You MUST click a button to continue")

        demo.show_timesheet_popup()
        print("\n[OK] Modal behavior test completed!")
        return True
    except Exception as e:
        print(f"\n[ERROR] Modal behavior test failed: {e}")
        return False


def check_database_state():
    """Check current database state"""
    print_header("DATABASE STATE CHECK")

    try:
        import sqlite3
        demo = NotificationDemo()

        conn = sqlite3.connect(demo.db_path)
        cursor = conn.cursor()

        # Check notification states
        print_section("Notification States")
        cursor.execute("""
            SELECT notification_type, current_state, last_shown, next_show, snooze_count
            FROM notification_states
            WHERE username = ?
        """, (demo.username,))

        rows = cursor.fetchall()
        if rows:
            for row in rows:
                print(f"\nType: {row[0]}")
                print(f"  State: {row[1]}")
                print(f"  Last Shown: {row[2]}")
                print(f"  Next Show: {row[3]}")
                print(f"  Snooze Count: {row[4]}")
        else:
            print("\n[INFO] No notification states found")

        # Check responses
        print_section("Recent Responses (Last 5)")
        cursor.execute("""
            SELECT notification_type, action, timestamp
            FROM responses
            WHERE username = ?
            ORDER BY timestamp DESC
            LIMIT 5
        """, (demo.username,))

        rows = cursor.fetchall()
        if rows:
            for row in rows:
                print(f"\n{row[2]}")
                print(f"  Type: {row[0]}")
                print(f"  Action: {row[1]}")
        else:
            print("\n[INFO] No responses logged yet")

        conn.close()
        print("\n[OK] Database state check completed!")
        return True

    except Exception as e:
        print(f"\n[ERROR] Database state check failed: {e}")
        return False


def run_all_popup_tests():
    """Run all popup tests interactively."""
    print_header("INTERACTIVE POPUP TEST SUITE")
    print(f"Start Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")

    results = {
        'passed': 0,
        'failed': 0,
        'total': 0
    }

    tests = [
        ("Timesheet Popup", test_timesheet_popup),
        ("Training Popup", test_training_popup),
        ("Completion Check", test_completion_check),
        ("Training Completion Check", test_training_completion_check),
        ("Modal Behavior", test_modal_behavior)
    ]

    print("\n[INFO] This test suite will show various popups")
    print("[INFO] Please interact with each popup to test functionality")
    print("[INFO] Press Ctrl+C at any time to stop")

    input("\nPress Enter to begin tests...")

    for test_name, test_func in tests:
        results['total'] += 1
        try:
            if test_func():
                results['passed'] += 1
            else:
                results['failed'] += 1
        except KeyboardInterrupt:
            print("\n\n[INFO] Tests interrupted by user")
            break
        except Exception as e:
            print(f"\n[ERROR] Unexpected error in {test_name}: {e}")
            results['failed'] += 1

    # Check database state
    print("\n")
    check_database_state()

    # Print summary
    print_header("TEST SUMMARY")
    print(f"\nTotal Tests: {results['total']}")
    print(f"Passed: {results['passed']}")
    print(f"Failed: {results['failed']}")

    if results['failed'] == 0:
        print("\n[SUCCESS] All popup tests passed!")
    else:
        print(f"\n[WARNING] {results['failed']} test(s) failed")

    print("\n" + "=" * 80)


if __name__ == "__main__":
    try:
        run_all_popup_tests()
    except KeyboardInterrupt:
        print("\n\n[INFO] Tests interrupted by user")
    except Exception as e:
        print(f"\n[ERROR] Test suite failed: {e}")
        import traceback
        traceback.print_exc()

# Made with Bob
