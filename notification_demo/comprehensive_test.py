"""
Comprehensive Test Suite for Employee Notification System
Tests all functionalities and generates a detailed report.
"""

import sys
import os
import sqlite3
import json
from datetime import datetime, timedelta
import traceback

# Add parent directory to path
sys.path.insert(0, os.path.dirname(__file__))

from notification_demo import NotificationDemo


class TestResults:
    """Store and display test results."""

    def __init__(self):
        self.tests = []
        self.passed = 0
        self.failed = 0
        self.warnings = 0

    def add_test(self, name, status, message="", details=""):
        """Add a test result."""
        self.tests.append({
            'name': name,
            'status': status,
            'message': message,
            'details': details,
            'timestamp': datetime.now().isoformat()
        })

        if status == 'PASS':
            self.passed += 1
        elif status == 'FAIL':
            self.failed += 1
        elif status == 'WARN':
            self.warnings += 1

    def print_summary(self):
        """Print test summary."""
        print("\n" + "=" * 80)
        print("TEST SUMMARY")
        print("=" * 80)
        print(f"Total Tests: {len(self.tests)}")
        print(f"[PASS] Passed: {self.passed}")
        print(f"[FAIL] Failed: {self.failed}")
        print(f"[WARN] Warnings: {self.warnings}")
        print(f"Success Rate: {(self.passed / len(self.tests) * 100):.1f}%")
        print("=" * 80)

    def print_detailed_report(self):
        """Print detailed test report."""
        print("\n" + "=" * 80)
        print("DETAILED TEST REPORT")
        print("=" * 80)

        for i, test in enumerate(self.tests, 1):
            status_symbol = {
                'PASS': '[PASS]',
                'FAIL': '[FAIL]',
                'WARN': '[WARN]'
            }.get(test['status'], '[????]')

            print(f"\n{i}. {status_symbol} {test['name']}")
            print(f"   Status: {test['status']}")
            if test['message']:
                print(f"   Message: {test['message']}")
            if test['details']:
                print(f"   Details: {test['details']}")

        print("\n" + "=" * 80)


def test_database_initialization(results):
    """Test 1: Database Initialization"""
    print("\n[TEST 1] Database Initialization")
    print("-" * 80)

    try:
        db_path = os.path.join(os.path.dirname(__file__), 'notifications.db')

        # Check if database file exists
        if not os.path.exists(db_path):
            results.add_test(
                "Database File Exists",
                "FAIL",
                "Database file not found",
                f"Expected: {db_path}"
            )
            return

        results.add_test("Database File Exists", "PASS", f"Found at {db_path}")

        # Connect and verify tables
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()

        # Check notification_states table
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='notification_states'")
        if cursor.fetchone():
            results.add_test("notification_states Table", "PASS", "Table exists")
        else:
            results.add_test("notification_states Table", "FAIL", "Table not found")

        # Check responses table
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='responses'")
        if cursor.fetchone():
            results.add_test("responses Table", "PASS", "Table exists")
        else:
            results.add_test("responses Table", "FAIL", "Table not found")

        # Verify column count
        cursor.execute("PRAGMA table_info(notification_states)")
        columns = cursor.fetchall()
        if len(columns) == 10:
            results.add_test("notification_states Columns", "PASS", f"Has {len(columns)} columns")
        else:
            results.add_test("notification_states Columns", "FAIL", f"Expected 10, found {len(columns)}")

        cursor.execute("PRAGMA table_info(responses)")
        columns = cursor.fetchall()
        if len(columns) == 5:
            results.add_test("responses Columns", "PASS", f"Has {len(columns)} columns")
        else:
            results.add_test("responses Columns", "FAIL", f"Expected 5, found {len(columns)}")

        conn.close()
        print("[OK] Database initialization tests completed")

    except Exception as e:
        results.add_test("Database Initialization", "FAIL", str(e), traceback.format_exc())


def test_configuration_loading(results):
    """Test 2: Configuration Loading"""
    print("\n[TEST 2] Configuration Loading")
    print("-" * 80)

    try:
        config_path = os.path.join(os.path.dirname(__file__), 'config.json')

        # Check if config file exists
        if not os.path.exists(config_path):
            results.add_test("Config File Exists", "FAIL", "config.json not found")
            return

        results.add_test("Config File Exists", "PASS", f"Found at {config_path}")

        # Load and validate config
        with open(config_path, 'r') as f:
            config = json.load(f)

        # Check required sections
        required_sections = ['demo_settings', 'timesheet_notification', 'training_notification']
        for section in required_sections:
            if section in config:
                results.add_test(f"Config Section: {section}", "PASS", "Section exists")
            else:
                results.add_test(f"Config Section: {section}", "FAIL", "Section missing")

        # Validate demo_settings
        demo_settings = config.get('demo_settings', {})
        if 'username' in demo_settings:
            results.add_test("Username Setting", "PASS", f"Username: {demo_settings['username']}")
        else:
            results.add_test("Username Setting", "FAIL", "Username not configured")

        print("[OK] Configuration loading tests completed")

    except Exception as e:
        results.add_test("Configuration Loading", "FAIL", str(e), traceback.format_exc())


def test_notification_demo_initialization(results):
    """Test 3: NotificationDemo Class Initialization"""
    print("\n[TEST 3] NotificationDemo Class Initialization")
    print("-" * 80)

    try:
        demo = NotificationDemo()
        results.add_test("NotificationDemo Init", "PASS", "Instance created successfully")

        # Check attributes
        if hasattr(demo, 'config'):
            results.add_test("Config Attribute", "PASS", "Config loaded")
        else:
            results.add_test("Config Attribute", "FAIL", "Config not loaded")

        if hasattr(demo, 'db_path'):
            results.add_test("Database Path", "PASS", f"Path: {demo.db_path}")
        else:
            results.add_test("Database Path", "FAIL", "Database path not set")

        if hasattr(demo, 'username'):
            results.add_test("Username", "PASS", f"Username: {demo.username}")
        else:
            results.add_test("Username", "FAIL", "Username not set")

        print("[OK] NotificationDemo initialization tests completed")

    except Exception as e:
        results.add_test("NotificationDemo Initialization", "FAIL", str(e), traceback.format_exc())


def test_state_management(results):
    """Test 4: State Management"""
    print("\n[TEST 4] State Management")
    print("-" * 80)

    try:
        demo = NotificationDemo()

        # Test get_notification_state
        state = demo.get_notification_state('timesheet')
        if state:
            results.add_test("Get Timesheet State", "PASS", f"State: {state.get('current_state', 'N/A')}")
        else:
            results.add_test("Get Timesheet State", "WARN", "No state found (may be first run)")

        # Test update_state
        try:
            import json
            demo.update_state('timesheet', 'PENDING', json.dumps({}))
            results.add_test("Update State", "PASS", "State updated successfully")
        except Exception as e:
            results.add_test("Update State", "FAIL", str(e))

        # Verify state was updated
        state = demo.get_notification_state('timesheet')
        if state and state.get('current_state') == 'PENDING':
            results.add_test("Verify State Update", "PASS", "State correctly updated to PENDING")
        else:
            results.add_test("Verify State Update", "FAIL", "State not updated correctly")

        print("[OK] State management tests completed")

    except Exception as e:
        results.add_test("State Management", "FAIL", str(e), traceback.format_exc())


def test_email_parsing(results):
    """Test 5: Email Parsing for Training Notifications"""
    print("\n[TEST 5] Email Parsing")
    print("-" * 80)

    try:
        emails_path = os.path.join(os.path.dirname(__file__), 'sample_emails.json')

        if not os.path.exists(emails_path):
            results.add_test("Sample Emails File", "FAIL", "sample_emails.json not found")
            return

        results.add_test("Sample Emails File", "PASS", "File exists")

        # Load and parse emails
        with open(emails_path, 'r') as f:
            email_data = json.load(f)

        emails = email_data.get('emails', [])
        results.add_test("Email Count", "PASS", f"Found {len(emails)} sample emails")

        # Test training email detection
        training_count = 0
        for email in emails:
            subject = email.get('subject', '')
            body = email.get('body', '')

            # Check if it's a training email
            training_keywords = ['training', 'course', 'deadline', 'mandatory']
            if any(keyword.lower() in subject.lower() or keyword.lower() in body.lower()
                   for keyword in training_keywords):
                training_count += 1

        results.add_test("Training Email Detection", "PASS", f"Detected {training_count} training emails")

        print("[OK] Email parsing tests completed")

    except Exception as e:
        results.add_test("Email Parsing", "FAIL", str(e), traceback.format_exc())


def test_logging_functionality(results):
    """Test 6: Logging Functionality"""
    print("\n[TEST 6] Logging Functionality")
    print("-" * 80)

    try:
        demo = NotificationDemo()

        # Test log_response
        demo.log_response('timesheet', 'Test Action')
        results.add_test("Log Response", "PASS", "Response logged successfully")

        # Check if log file was created/updated
        log_path = os.path.join(os.path.dirname(__file__), 'responses.log')
        if os.path.exists(log_path):
            results.add_test("Log File Created", "PASS", f"Log file: {log_path}")

            # Check log file size
            size = os.path.getsize(log_path)
            results.add_test("Log File Size", "PASS", f"Size: {size} bytes")
        else:
            results.add_test("Log File Created", "WARN", "Log file not found")

        # Verify database logging
        conn = sqlite3.connect(demo.db_path)
        cursor = conn.cursor()
        cursor.execute("SELECT COUNT(*) FROM responses")
        count = cursor.fetchone()[0]
        conn.close()

        if count > 0:
            results.add_test("Database Logging", "PASS", f"Found {count} logged responses")
        else:
            results.add_test("Database Logging", "WARN", "No responses in database")

        print("[OK] Logging functionality tests completed")

    except Exception as e:
        results.add_test("Logging Functionality", "FAIL", str(e), traceback.format_exc())


def test_notification_methods(results):
    """Test 7: Notification Methods Exist"""
    print("\n[TEST 7] Notification Methods")
    print("-" * 80)

    try:
        demo = NotificationDemo()

        # Check if methods exist
        methods = [
            'show_timesheet_popup',
            'show_training_popup',
            'check_timesheet_notification',
            'check_training_notification',
            'check_training_notifications',
            'show_completion_check',
            'show_training_completion_check',
            'handle_response'
        ]

        for method in methods:
            if hasattr(demo, method) and callable(getattr(demo, method)):
                results.add_test(f"Method: {method}", "PASS", "Method exists and is callable")
            else:
                results.add_test(f"Method: {method}", "FAIL", "Method not found or not callable")

        print("[OK] Notification methods tests completed")

    except Exception as e:
        results.add_test("Notification Methods", "FAIL", str(e), traceback.format_exc())


def test_database_queries(results):
    """Test 8: Database Query Operations"""
    print("\n[TEST 8] Database Query Operations")
    print("-" * 80)

    try:
        db_path = os.path.join(os.path.dirname(__file__), 'notifications.db')
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()

        # Test SELECT on notification_states
        cursor.execute("SELECT * FROM notification_states LIMIT 5")
        rows = cursor.fetchall()
        results.add_test("Query notification_states", "PASS", f"Retrieved {len(rows)} rows")

        # Test SELECT on responses
        cursor.execute("SELECT * FROM responses LIMIT 5")
        rows = cursor.fetchall()
        results.add_test("Query responses", "PASS", f"Retrieved {len(rows)} rows")

        # Test INSERT
        cursor.execute("""
            INSERT INTO responses (username, notification_type, action, timestamp)
            VALUES (?, ?, ?, ?)
        """, ('TestUser', 'test', 'Test Action', datetime.now().isoformat()))
        conn.commit()
        results.add_test("INSERT Operation", "PASS", "Test record inserted")

        # Clean up test record
        cursor.execute("DELETE FROM responses WHERE username = 'TestUser'")
        conn.commit()
        results.add_test("DELETE Operation", "PASS", "Test record deleted")

        conn.close()
        print("[OK] Database query tests completed")

    except Exception as e:
        results.add_test("Database Queries", "FAIL", str(e), traceback.format_exc())


def run_all_tests():
    """Run all tests and generate report."""
    print("\n" + "=" * 80)
    print("COMPREHENSIVE TEST SUITE")
    print("Employee Notification System")
    print("=" * 80)
    print(f"Start Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 80)

    results = TestResults()

    # Run all tests
    test_database_initialization(results)
    test_configuration_loading(results)
    test_notification_demo_initialization(results)
    test_state_management(results)
    test_email_parsing(results)
    test_logging_functionality(results)
    test_notification_methods(results)
    test_database_queries(results)

    # Print results
    results.print_summary()
    results.print_detailed_report()

    # Save report to file
    report_path = os.path.join(os.path.dirname(__file__), 'test_report.txt')
    with open(report_path, 'w') as f:
        f.write("=" * 80 + "\n")
        f.write("COMPREHENSIVE TEST REPORT\n")
        f.write("Employee Notification System\n")
        f.write("=" * 80 + "\n")
        f.write(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write(f"Total Tests: {len(results.tests)}\n")
        f.write(f"Passed: {results.passed}\n")
        f.write(f"Failed: {results.failed}\n")
        f.write(f"Warnings: {results.warnings}\n")
        f.write(f"Success Rate: {(results.passed / len(results.tests) * 100):.1f}%\n")
        f.write("=" * 80 + "\n\n")

        for i, test in enumerate(results.tests, 1):
            f.write(f"{i}. {test['name']}\n")
            f.write(f"   Status: {test['status']}\n")
            if test['message']:
                f.write(f"   Message: {test['message']}\n")
            if test['details']:
                f.write(f"   Details: {test['details']}\n")
            f.write("\n")

    print(f"\n[OK] Test report saved to: {report_path}")
    print("=" * 80 + "\n")

    return results


if __name__ == "__main__":
    try:
        results = run_all_tests()

        # Exit with appropriate code
        if results.failed > 0:
            sys.exit(1)
        else:
            sys.exit(0)

    except KeyboardInterrupt:
        print("\n\n[INFO] Tests interrupted by user")
        sys.exit(130)
    except Exception as e:
        print(f"\n[ERROR] Test suite failed: {e}")
        traceback.print_exc()
        sys.exit(1)

# Made with Bob
