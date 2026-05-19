"""
Employee Notification System - Demo Implementation
Phase 4: Timesheet Popup UI (Items 13-17)

This module implements the core infrastructure and UI for the notification system including:
- Configuration loading
- Database initialization
- Login delay mechanism
- Notification state management
- State update logic with weekly reset
- Timesheet popup UI with Tkinter
"""

import json
import sqlite3
import time
import os
import webbrowser
import tkinter as tk
from tkinter import font
from datetime import datetime, timedelta


class NotificationDemo:
    """
    Main class for the Employee Notification System Demo.
    Implements Phase 3: Core Infrastructure functionality.
    """

    def __init__(self):
        """Initialize the notification demo system."""
        self.config = None
        self.db_path = os.path.join(os.path.dirname(__file__), 'notifications.db')
        self.config_path = os.path.join(os.path.dirname(__file__), 'config.json')

        # Load configuration
        self.load_config()

        # Initialize database
        self.init_database()

        # Get username from config
        self.username = self.config['demo_settings']['username']

        print(f"\n[OK] NotificationDemo initialized for user: {self.username}")
        print(f"[OK] Database: {self.db_path}")
        print(f"[OK] Configuration loaded successfully\n")

    # =========================================================================
    # ITEM 8: Configuration Loading
    # =========================================================================
    def load_config(self):
        """
        Load configuration from config.json file.

        Implements Item 8: Configuration Loading
        - Reads and parses config.json file
        - Adds error handling for missing/invalid config
        - Stores config in instance variable

        Raises:
            FileNotFoundError: If config.json is not found
            json.JSONDecodeError: If config.json is invalid JSON
        """
        try:
            print(f"[INFO] Loading configuration from: {self.config_path}")

            if not os.path.exists(self.config_path):
                raise FileNotFoundError(f"Configuration file not found: {self.config_path}")

            with open(self.config_path, 'r') as f:
                self.config = json.load(f)

            # Validate required sections
            required_sections = ['demo_settings', 'timesheet_notification', 'training_notification']
            for section in required_sections:
                if section not in self.config:
                    raise ValueError(f"Missing required configuration section: {section}")

            print("[OK] Configuration loaded successfully")
            print(f"  - Username: {self.config['demo_settings']['username']}")
            print(f"  - Login delay: {self.config['demo_settings']['login_delay_minutes']} minutes")
            print(f"  - Snooze duration: {self.config['demo_settings']['snooze_duration_minutes']} minutes")
            print(f"  - Timesheet enabled: {self.config['timesheet_notification']['enabled']}")
            print(f"  - Training enabled: {self.config['training_notification']['enabled']}")

        except FileNotFoundError as e:
            print(f"[ERROR] Configuration file not found: {e}")
            raise
        except json.JSONDecodeError as e:
            print(f"[ERROR] Invalid JSON in configuration file: {e}")
            raise
        except Exception as e:
            print(f"[ERROR] Error loading configuration: {e}")
            raise

    # =========================================================================
    # ITEM 9: Database Initialization
    # =========================================================================
    def init_database(self):
        """
        Initialize the SQLite database connection and ensure tables exist.

        Implements Item 9: Database Initialization
        - Connects to SQLite database (notifications.db)
        - Creates notification_states table if not exists
        - Creates responses table if not exists
        - Commits changes and handles errors

        Note: Table creation is handled by init_database.py, but this method
        ensures the database is accessible and tables exist.
        """
        try:
            print(f"[INFO] Initializing database connection: {self.db_path}")

            # Check if database file exists
            if not os.path.exists(self.db_path):
                print("[WARNING] Database file not found. Creating new database...")
                # Create database with tables
                conn = sqlite3.connect(self.db_path)
                cursor = conn.cursor()

                # Create notification_states table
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

                # Create responses table
                cursor.execute("""
                    CREATE TABLE IF NOT EXISTS responses (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        username TEXT NOT NULL,
                        notification_type TEXT NOT NULL,
                        action TEXT NOT NULL,
                        timestamp TIMESTAMP NOT NULL
                    )
                """)

                conn.commit()
                conn.close()
                print("[OK] Database created with required tables")
            else:
                # Verify tables exist
                conn = sqlite3.connect(self.db_path)
                cursor = conn.cursor()

                cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
                tables = [table[0] for table in cursor.fetchall()]

                if 'notification_states' not in tables or 'responses' not in tables:
                    raise Exception("Required tables not found in database. Run init_database.py first.")

                conn.close()
                print("[OK] Database connection verified")
                print(f"  - Tables found: {', '.join(tables)}")

        except sqlite3.Error as e:
            print(f"[ERROR] Database error: {e}")
            raise
        except Exception as e:
            print(f"[ERROR] Database initialization error: {e}")
            raise

    # =========================================================================
    # ITEM 10: Login Delay Mechanism
    # =========================================================================
    def wait_for_login_delay(self):
        """
        Wait for the configured login delay before showing notifications.

        Implements Item 10: Login Delay Mechanism
        - Reads delay_minutes from config
        - Prints waiting message to console
        - Sleeps for configured duration (minutes * 60 seconds)

        This simulates the delay after user login before showing notifications.
        """
        delay_minutes = self.config['demo_settings']['login_delay_minutes']
        delay_seconds = delay_minutes * 60

        print("=" * 70)
        print("LOGIN DELAY")
        print("=" * 70)
        print(f"[INFO] Simulating post-login delay: {delay_minutes} minute(s)")
        print(f"[INFO] Waiting {delay_seconds} seconds before showing notifications...")
        print(f"[INFO] Start time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")

        # Show countdown for better user experience
        for remaining in range(delay_seconds, 0, -30):
            mins, secs = divmod(remaining, 60)
            print(f"  ⏳ Time remaining: {mins:02d}:{secs:02d}")
            time.sleep(min(30, remaining))

        print(f"[OK] Login delay complete at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print("=" * 70)
        print()

    # =========================================================================
    # ITEM 11: Get Notification State Method
    # =========================================================================
    def get_notification_state(self, notification_type):
        """
        Retrieve the current state of a notification for the user.

        Implements Item 11: get_notification_state Method
        - Queries notification_states table by username and type
        - Orders by id DESC and limits to 1 (most recent)
        - Returns dictionary with all state fields
        - Returns None if no state exists

        Args:
            notification_type (str): Type of notification ('timesheet' or 'training')

        Returns:
            dict: Dictionary containing state information, or None if no state exists
                Keys: id, username, notification_type, current_state, last_shown,
                      next_show, snooze_count, completed_at, week_number, data
        """
        try:
            conn = sqlite3.connect(self.db_path)
            conn.row_factory = sqlite3.Row  # Enable column access by name
            cursor = conn.cursor()

            cursor.execute("""
                SELECT * FROM notification_states
                WHERE username = ? AND notification_type = ?
                ORDER BY id DESC
                LIMIT 1
            """, (self.username, notification_type))

            row = cursor.fetchone()
            conn.close()

            if row:
                # Convert Row object to dictionary
                state = dict(row)
                print(f"[INFO] Retrieved state for {notification_type}: {state['current_state']}")
                return state
            else:
                print(f"[INFO] No existing state found for {notification_type}")
                return None

        except sqlite3.Error as e:
            print(f"[ERROR] Database error while retrieving state: {e}")
            return None

    # =========================================================================
    # ITEM 12: Update State Method
    # =========================================================================
    def update_state(self, notification_type, new_state, data=None):
        """
        Update the notification state in the database.

        Implements Item 12: update_state Method
        - Accepts notification_type and new_state parameters
        - Calculates current week number
        - Calculates next_show timestamp based on state:
          * SNOOZED: current time + snooze_duration_minutes
          * COMPLETED_FOR_WEEK: next Monday at 9:00 AM
        - Inserts new state record into database
        - Commits changes and prints confirmation

        Args:
            notification_type (str): Type of notification ('timesheet' or 'training')
            new_state (str): New state value (PENDING/SNOOZED/COMPLETED_FOR_WEEK)
            data (str, optional): Additional JSON data to store
        """
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()

            # Get current timestamp
            current_time = datetime.now()
            last_shown = current_time.isoformat()

            # Calculate current week number (ISO week)
            week_number = current_time.isocalendar()[1]

            # Calculate next_show based on state
            next_show = None
            completed_at = None

            if new_state == 'SNOOZED':
                # Snooze: show again after snooze_duration_minutes
                snooze_minutes = self.config['demo_settings']['snooze_duration_minutes']
                next_show_time = current_time + timedelta(minutes=snooze_minutes)
                next_show = next_show_time.isoformat()
                print(f"[INFO] Notification snoozed until: {next_show_time.strftime('%Y-%m-%d %H:%M:%S')}")

            elif new_state == 'COMPLETED_FOR_WEEK':
                # Completed: show again next Monday at 9:00 AM
                completed_at = current_time.isoformat()

                # Calculate days until next Monday
                days_until_monday = (7 - current_time.weekday()) % 7
                if days_until_monday == 0:
                    days_until_monday = 7  # If today is Monday, schedule for next Monday

                next_monday = current_time + timedelta(days=days_until_monday)
                next_show_time = next_monday.replace(hour=9, minute=0, second=0, microsecond=0)
                next_show = next_show_time.isoformat()
                print(f"[INFO] Notification completed for week {week_number}")
                print(f"[INFO] Will show again on: {next_show_time.strftime('%Y-%m-%d %H:%M:%S')}")

            # Get current snooze count
            current_state = self.get_notification_state(notification_type)
            snooze_count = 0
            if current_state and new_state == 'SNOOZED':
                snooze_count = current_state.get('snooze_count', 0) + 1

            # Insert new state record
            cursor.execute("""
                INSERT INTO notification_states
                (username, notification_type, current_state, last_shown, next_show,
                 snooze_count, completed_at, week_number, data)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, (self.username, notification_type, new_state, last_shown, next_show,
                  snooze_count, completed_at, week_number, data))

            conn.commit()
            conn.close()

            print(f"[OK] State updated: {notification_type} -> {new_state}")
            print(f"  - Week number: {week_number}")
            print(f"  - Snooze count: {snooze_count}")
            if next_show:
                print(f"  - Next show: {next_show}")

        except sqlite3.Error as e:
            print(f"[ERROR] Database error while updating state: {e}")
    # =========================================================================
    # PHASE 4: TIMESHEET POPUP UI (Items 13-17)
    # =========================================================================

    # =========================================================================
    # ITEM 13-17: Timesheet Popup Window with UI Elements
    # =========================================================================
    def show_timesheet_popup(self):
        """
        Display the timesheet notification popup window.

        Implements Items 13-17: Timesheet Popup UI
        - Item 13: Create popup window (500x300, centered, always on top)
        - Item 14: Add title and message labels
        - Item 15: Add "Completed" button (green)
        - Item 16: Add "Remind Me Later" button (orange)
        - Item 17: Add "Open Link" button (blue)

        The popup displays the timesheet reminder with three action buttons.
        Each button triggers appropriate response handling and closes the window.
        """
        print("\n" + "=" * 70)
        print("SHOWING TIMESHEET NOTIFICATION POPUP")
        print("=" * 70)

        # Get notification configuration
        notification_config = self.config['timesheet_notification']
        title_text = notification_config['title']
        message_text = notification_config['message']
        link_url = notification_config['link']

        # ITEM 13: Create Timesheet Popup Window
        root = tk.Tk()
        root.title("Timesheet Reminder")

        # Set window size: 600x250 pixels (wider for horizontal buttons)
        window_width = 600
        window_height = 250

        # Center window on screen
        screen_width = root.winfo_screenwidth()
        screen_height = root.winfo_screenheight()
        x_position = (screen_width - window_width) // 2
        y_position = (screen_height - window_height) // 2
        root.geometry(f"{window_width}x{window_height}+{x_position}+{y_position}")

        # Set window to always on top
        root.attributes('-topmost', True)

        print(f"[OK] Popup window created: {window_width}x{window_height}")
        print(f"[OK] Window position: ({x_position}, {y_position})")
        print(f"[OK] Window set to always on top")

        # ITEM 14: Add Popup Labels

        # Create title label
        title_font = font.Font(family="Arial", size=16, weight="bold")
        title_label = tk.Label(
            root,
            text=title_text,
            font=title_font,
            pady=20
        )
        title_label.pack()
        print(f"[OK] Title label added: '{title_text}'")

        # Create message label
        message_font = font.Font(family="Arial", size=12)
        message_label = tk.Label(
            root,
            text=message_text,
            font=message_font,
            wraplength=450,
            justify="center",
            pady=10
        )
        message_label.pack()
        print(f"[OK] Message label added with wraplength=450px")

        # Create button frame for better layout
        button_frame = tk.Frame(root)
        button_frame.pack(pady=20)

        # ITEM 15: Add "Completed" Button
        button_font = font.Font(family="Arial", size=10, weight="bold")

        def on_completed():
            """Handle Completed button click."""
            print("\n[USER ACTION] Clicked: Completed")
            self.handle_response('timesheet', 'Completed')
            root.destroy()

        completed_button = tk.Button(
            button_frame,
            text="Completed",
            width=15,
            height=2,
            bg="#4CAF50",  # Green
            fg="white",
            font=button_font,
            command=on_completed,
            cursor="hand2"
        )
        completed_button.grid(row=0, column=0, padx=10, pady=5)
        print("[OK] 'Completed' button added (green, 15x2)")

        # ITEM 16: Add "Remind Me Later" Button

        def on_remind_later():
            """Handle Remind Me Later button click."""
            print("\n[USER ACTION] Clicked: Remind Me Later")
            self.handle_response('timesheet', 'Remind Later')
            root.destroy()

        remind_button = tk.Button(
            button_frame,
            text="Remind Me Later",
            width=15,
            height=2,
            bg="#FF9800",  # Orange
            fg="white",
            font=button_font,
            command=on_remind_later,
            cursor="hand2"
        )
        remind_button.grid(row=0, column=1, padx=10, pady=5)
        print("[OK] 'Remind Me Later' button added (orange, 15x2)")

        # ITEM 17: Add "Open Link" Button

        def on_open_link():
            """Handle Open Link button click."""
            print("\n[USER ACTION] Clicked: Open Link")
            self.handle_response('timesheet', 'Open Link')

            # Open browser with timesheet link
            print(f"[INFO] Opening browser: {link_url}")
            webbrowser.open(link_url)

            root.destroy()

            # Show completion check after delay
            delay_seconds = self.config['demo_settings']['completion_check_delay_seconds']
            print(f"[INFO] Waiting {delay_seconds} seconds before showing completion check...")
            time.sleep(delay_seconds)
            self.show_completion_check()

        open_link_button = tk.Button(
            button_frame,
            text="Open Link",
            width=15,
            height=2,
            bg="#2196F3",  # Blue
            fg="white",
            font=button_font,
            command=on_open_link,
            cursor="hand2"
        )
        open_link_button.grid(row=0, column=2, padx=10, pady=5)
        print("[OK] 'Open Link' button added (blue, 15x2)")

        print("=" * 70)
        print("[OK] All UI elements created successfully")
        print("[INFO] Waiting for user interaction...")
        print("=" * 70)

        # Start the Tkinter event loop
        root.mainloop()

    # =========================================================================
    # PHASE 6: BUSINESS LOGIC (Items 21-25)
    # =========================================================================

    # =========================================================================
    # ITEM 21: Enhanced Handle Response Method
    # =========================================================================
    def handle_response(self, notification_type, action):
        """
        Handle user response to notification with full business logic.

        Implements Item 21: Enhanced handle_response Method
        - Logs all user responses (database + file)
        - Updates notification state based on action
        - Handles all action types: Completed, Remind Later, Open Link, Yes, No
        - Implements proper state transitions

        Args:
            notification_type (str): Type of notification ('timesheet' or 'training')
            action (str): User action (e.g., 'Completed', 'Remind Later', 'Open Link',
                         'Yes - Completed', 'No - Not Completed')
        """
        print(f"\n{'='*70}")
        print(f"HANDLING USER RESPONSE")
        print(f"{'='*70}")
        print(f"[INFO] Notification Type: {notification_type}")
        print(f"[INFO] User Action: {action}")
        print(f"[INFO] Timestamp: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")

        # Log the response first
        self.log_response(notification_type, action)

        # Update state based on action
        if action == 'Completed' or action == 'Yes - Completed':
            # User completed the task
            print("[INFO] Processing completion...")
            self.update_state(notification_type, 'COMPLETED_FOR_WEEK')
            print("[OK] Task marked as completed for this week")
            print("[INFO] Next reminder will be shown next Monday at 9:00 AM")

        elif action == 'Remind Later':
            # User wants to be reminded later
            print("[INFO] Processing snooze request...")
            self.update_state(notification_type, 'SNOOZED')
            snooze_minutes = self.config['demo_settings']['snooze_duration_minutes']
            print(f"[OK] Notification snoozed for {snooze_minutes} minutes")

        elif action == 'Open Link':
            # User opened the link - don't update state yet
            # State will be updated based on completion check response
            print("[INFO] Link opened - waiting for completion check response")
            print("[INFO] No state change at this time")

        elif action == 'No - Not Completed':
            # User opened link but didn't complete - reset to pending
            print("[INFO] Processing incomplete status...")
            self.update_state(notification_type, 'PENDING')
            print("[OK] Task marked as pending - will remind again")

        else:
            print(f"[WARNING] Unknown action: {action}")

        print(f"{'='*70}\n")

    # =========================================================================
    # ITEM 22: Log Response Method
    # =========================================================================
    def log_response(self, notification_type, action):
        """
        Log user response to both database and file.

        Implements Item 22: log_response Method
        - Inserts response record into responses table
        - Appends response to responses.log file
        - Includes timestamp, username, notification type, and action
        - Handles errors gracefully

        Args:
            notification_type (str): Type of notification ('timesheet' or 'training')
            action (str): User action taken
        """
        try:
            timestamp = datetime.now().isoformat()

            print(f"[INFO] Logging response to database and file...")

            # Log to database
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()

            cursor.execute("""
                INSERT INTO responses (username, notification_type, action, timestamp)
                VALUES (?, ?, ?, ?)
            """, (self.username, notification_type, action, timestamp))

            conn.commit()
            conn.close()
            print("[OK] Response logged to database")

            # Log to file
            log_path = os.path.join(os.path.dirname(__file__), 'responses.log')
            with open(log_path, 'a', encoding='utf-8') as f:
                log_entry = f"[{timestamp}] User: {self.username} | Type: {notification_type} | Action: {action}\n"
                f.write(log_entry)

            print(f"[OK] Response logged to file: {log_path}")

        except sqlite3.Error as e:
            print(f"[ERROR] Database logging error: {e}")
        except IOError as e:
            print(f"[ERROR] File logging error: {e}")
        except Exception as e:
            print(f"[ERROR] Unexpected logging error: {e}")

    # =========================================================================
    # ITEM 23: Check Timesheet Notification Method
    # =========================================================================
    def check_timesheet_notification(self):
        """
        Check if timesheet notification should be shown.

        Implements Item 23: check_timesheet_notification Method
        - Retrieves current notification state
        - Checks if notification is enabled in config
        - Verifies if already completed for current week
        - Checks if still in snooze period
        - Returns True if notification should be shown

        Returns:
            bool: True if notification should be shown, False otherwise
        """
        print(f"\n{'='*70}")
        print("CHECKING TIMESHEET NOTIFICATION STATUS")
        print(f"{'='*70}")

        # Check if timesheet notifications are enabled
        if not self.config['timesheet_notification']['enabled']:
            print("[INFO] Timesheet notifications are disabled in config")
            print(f"{'='*70}\n")
            return False

        print("[OK] Timesheet notifications are enabled")

        # Get current state
        state = self.get_notification_state('timesheet')

        if not state:
            # No previous state - first time showing notification
            print("[INFO] No previous state found - first time notification")
            print("[OK] Notification should be shown")
            print(f"{'='*70}\n")
            return True

        # Check current state
        current_state = state['current_state']
        print(f"[INFO] Current state: {current_state}")

        # Check if completed for current week
        if current_state == 'COMPLETED_FOR_WEEK':
            current_week = datetime.now().isocalendar()[1]
            state_week = state['week_number']

            print(f"[INFO] Current week: {current_week}")
            print(f"[INFO] Completed week: {state_week}")

            if state_week == current_week:
                print("[INFO] Already completed for this week")
                print("[INFO] Notification should NOT be shown")
                print(f"{'='*70}\n")
                return False
            else:
                print("[INFO] Completed in previous week - new week started")
                print("[OK] Notification should be shown")
                print(f"{'='*70}\n")
                return True

        # Check if in snooze period
        if state['next_show']:
            next_show_time = datetime.fromisoformat(state['next_show'])
            current_time = datetime.now()

            print(f"[INFO] Next show time: {next_show_time.strftime('%Y-%m-%d %H:%M:%S')}")
            print(f"[INFO] Current time: {current_time.strftime('%Y-%m-%d %H:%M:%S')}")

            if current_time < next_show_time:
                time_remaining = next_show_time - current_time
                minutes_remaining = int(time_remaining.total_seconds() / 60)
                print(f"[INFO] Still in snooze period ({minutes_remaining} minutes remaining)")
                print("[INFO] Notification should NOT be shown")
                print(f"{'='*70}\n")
                return False
            else:
                print("[INFO] Snooze period expired")
                print("[OK] Notification should be shown")
                print(f"{'='*70}\n")
                return True

        # Default: show notification
        print("[OK] Notification should be shown (default)")
        print(f"{'='*70}\n")
        return True


    # =========================================================================
    # ITEM 25: Training Notification Support
    # =========================================================================
    def check_training_notifications(self):
        """
        Check and process training notifications from simulated emails.

        Implements Item 25: Training Notification Support
        - Reads sample_emails.json for simulated training emails
        - Parses email content for training information
        - Creates notifications for mandatory training
        - Tracks training notification state
        - Displays training popup if needed

        This is a simplified implementation for demo purposes.
        Production version would integrate with Outlook API.
        """
        print(f"\n{'='*70}")
        print("CHECKING TRAINING NOTIFICATIONS")
        print(f"{'='*70}")

        try:
            # Load sample emails
            emails_path = os.path.join(os.path.dirname(__file__), 'sample_emails.json')

            if not os.path.exists(emails_path):
                print("[WARNING] sample_emails.json not found - skipping training notifications")
                print(f"{'='*70}\n")
                return

            with open(emails_path, 'r', encoding='utf-8') as f:
                email_data = json.load(f)

            emails = email_data.get('emails', [])
            print(f"[OK] Loaded {len(emails)} simulated emails")

            # Process each email
            training_found = False
            for email in emails:
                subject = email.get('subject', '')
                body = email.get('body', '')

                # Check if email contains training keywords
                if 'training' in subject.lower() or 'mandatory' in subject.lower():
                    print(f"\n[FOUND] Training email detected:")
                    print(f"  - Subject: {subject}")
                    print(f"  - From: {email.get('from', 'Unknown')}")
                    print(f"  - Received: {email.get('received', 'Unknown')}")

                    # Extract training details (simplified parsing)
                    if 'Training Name:' in body:
                        training_found = True
                        print(f"  - Contains training information")

            if training_found:
                print(f"\n[INFO] Training notifications found")
                print(f"[INFO] In production, would show training popup here")
                print(f"[INFO] For demo, training notifications are simulated only")
            else:
                print(f"\n[INFO] No new training notifications found")

            print(f"{'='*70}\n")

        except FileNotFoundError:
            print(f"[ERROR] sample_emails.json not found")
            print(f"{'='*70}\n")
        except json.JSONDecodeError as e:
            print(f"[ERROR] Invalid JSON in sample_emails.json: {e}")
            print(f"{'='*70}\n")
        except Exception as e:
            print(f"[ERROR] Error checking training notifications: {e}")
            print(f"{'='*70}\n")

    # =========================================================================
    # PHASE 5: COMPLETION CHECK UI (Items 18-20)
    # =========================================================================

    # =========================================================================
    # ITEM 18-20: Completion Check Popup Window with UI Elements
    # =========================================================================
    def show_completion_check(self):
        """
        Display the completion check popup after user opens the link.

        Implements Items 18-20: Completion Check UI
        - Item 18: Create completion check popup window (400x200, centered, always on top)
        - Item 19: Add completion check question label
        - Item 20: Add Yes/No buttons (green/red)

        This popup asks the user if they completed their timesheet submission
        after opening the link in the browser.
        """
        print("\n" + "=" * 70)
        print("SHOWING COMPLETION CHECK POPUP")
        print("=" * 70)

        # ITEM 18: Create Completion Check Popup Window
        root = tk.Tk()
        root.title("Completion Check")

        # Set window size: 400x200 pixels
        window_width = 400
        window_height = 200

        # Center window on screen
        screen_width = root.winfo_screenwidth()
        screen_height = root.winfo_screenheight()
        x_position = (screen_width - window_width) // 2
        y_position = (screen_height - window_height) // 2
        root.geometry(f"{window_width}x{window_height}+{x_position}+{y_position}")

        # Set window to always on top
        root.attributes('-topmost', True)

        print(f"[OK] Completion check window created: {window_width}x{window_height}")
        print(f"[OK] Window position: ({x_position}, {y_position})")
        print(f"[OK] Window set to always on top")

        # ITEM 19: Add Completion Check Question

        # Create question label
        question_font = font.Font(family="Arial", size=12)
        question_label = tk.Label(
            root,
            text="Did you complete your timesheet submission?",
            font=question_font,
            wraplength=350,
            justify="center",
            pady=30
        )
        question_label.pack()
        print("[OK] Question label added with wraplength=350px")

        # Create button frame for better layout
        button_frame = tk.Frame(root)
        button_frame.pack(pady=20)

        # ITEM 20: Add Yes/No Buttons

        button_font = font.Font(family="Arial", size=10, weight="bold")

        def on_yes():
            """Handle Yes button click."""
            print("\n[USER ACTION] Clicked: Yes - Completed")
            self.handle_response('timesheet', 'Yes - Completed')
            root.destroy()

        yes_button = tk.Button(
            button_frame,
            text="Yes",
            width=10,
            height=2,
            bg="#4CAF50",  # Green
            fg="white",
            font=button_font,
            command=on_yes,
            cursor="hand2"
        )
        yes_button.grid(row=0, column=0, padx=15, pady=5)
        print("[OK] 'Yes' button added (green, 10x2)")

        def on_no():
            """Handle No button click."""
            print("\n[USER ACTION] Clicked: No - Not Completed")
            self.handle_response('timesheet', 'No - Not Completed')
            root.destroy()

        no_button = tk.Button(
            button_frame,
            text="No",
            width=10,
            height=2,
            bg="#F44336",  # Red
            fg="white",
            font=button_font,
            command=on_no,
            cursor="hand2"
        )
        no_button.grid(row=0, column=1, padx=15, pady=5)
        print("[OK] 'No' button added (red, 10x2)")

        print("=" * 70)
        print("[OK] All completion check UI elements created successfully")
        print("[INFO] Waiting for user response...")
        print("=" * 70)

        # Start the Tkinter event loop
        root.mainloop()

    # =========================================================================
    # PHASE 7: CONTINUOUS MONITORING (Background Execution)
    # =========================================================================

    # =========================================================================
    # ITEM 26: Display Monitoring Status
    # =========================================================================
    def display_monitoring_status(self):
        """
        Display current monitoring status with notification states.

        Shows:
        - Current time
        - Notification states
        - Next scheduled checks
        - Snooze information
        """
        current_time = datetime.now()
        print(f"\n{'='*70}")
        print(f"MONITORING STATUS - {current_time.strftime('%Y-%m-%d %H:%M:%S')}")
        print(f"{'='*70}")

        # Timesheet notification status
        if self.config['timesheet_notification']['enabled']:
            state = self.get_notification_state('timesheet')
            print("\n[TIMESHEET NOTIFICATION]")
            if state:
                print(f"  Status: {state['current_state']}")
                print(f"  Week: {state['week_number']} (Current: {current_time.isocalendar()[1]})")
                if state['next_show']:
                    next_show = datetime.fromisoformat(state['next_show'])
                    if current_time < next_show:
                        time_remaining = next_show - current_time
                        minutes = int(time_remaining.total_seconds() / 60)
                        print(f"  Next Show: {next_show.strftime('%Y-%m-%d %H:%M:%S')} ({minutes} min)")
                    else:
                        print(f"  Next Show: DUE NOW")
                else:
                    print(f"  Next Show: Not scheduled")
                print(f"  Snooze Count: {state['snooze_count']}")
            else:
                print(f"  Status: No previous state (will show on next check)")
        else:
            print("\n[TIMESHEET NOTIFICATION] Disabled")

        # Training notification status
        if self.config['training_notification']['enabled']:
            print("\n[TRAINING NOTIFICATION]")
            print(f"  Status: Enabled (checking emails)")
        else:
            print("\n[TRAINING NOTIFICATION] Disabled")

        print(f"\n{'='*70}\n")

    # =========================================================================
    # ITEM 27: Cleanup Method
    # =========================================================================
    def cleanup(self):
        """
        Cleanup resources before shutdown.

        - Closes database connections
        - Logs shutdown event
        - Displays final statistics
        """
        print(f"\n{'='*70}")
        print("SHUTTING DOWN NOTIFICATION SYSTEM")
        print(f"{'='*70}")

        # Display final state
        state = self.get_notification_state('timesheet')
        if state:
            print(f"\n[FINAL STATE]")
            print(f"  Notification Type: timesheet")
            print(f"  Current State: {state['current_state']}")
            print(f"  Week Number: {state['week_number']}")
            if state['next_show']:
                next_show = datetime.fromisoformat(state['next_show'])
                print(f"  Next Show: {next_show.strftime('%Y-%m-%d %H:%M:%S')}")
            print(f"  Snooze Count: {state['snooze_count']}")

        print(f"\n[INFO] Shutdown complete")
        print(f"[INFO] Check responses.log for action history")
        print(f"{'='*70}\n")

    # =========================================================================
    # ITEM 28: Continuous Monitoring Loop
    # =========================================================================
    def run_continuous_monitoring(self):
        """
        Continuously monitor for notifications that need to be shown.

        Implements continuous background monitoring:
        - Checks every check_interval_seconds for due notifications
        - Shows popups when snooze periods expire
        - Handles timesheet and training notifications
        - Provides graceful shutdown with Ctrl+C

        This method runs indefinitely until interrupted.
        """
        check_interval = self.config['demo_settings']['check_interval_seconds']

        print(f"\n{'='*70}")
        print("CONTINUOUS MONITORING MODE STARTED")
        print(f"{'='*70}")
        print(f"[INFO] Monitoring interval: {check_interval} seconds")
        print(f"[INFO] Press Ctrl+C to stop monitoring")
        print(f"{'='*70}\n")

        try:
            iteration = 0
            while True:
                iteration += 1
                current_time = datetime.now()

                print(f"\n[CHECK #{iteration}] {current_time.strftime('%Y-%m-%d %H:%M:%S')}")
                print("-" * 70)

                # Check timesheet notification
                print("[CHECKING] Timesheet notification...")
                if self.check_timesheet_notification():
                    print("[ACTION] Showing timesheet popup...")
                    self.show_timesheet_popup()
                    print("[OK] Timesheet notification workflow completed")
                else:
                    print("[INFO] Timesheet notification not due")

                # Check training notifications (if enabled)
                if self.config['training_notification']['enabled']:
                    print("\n[CHECKING] Training notifications...")
                    # In production, this would check for new training emails
                    # For demo, we skip to avoid spam
                    print("[INFO] Training check skipped in continuous mode")

                # Display current status
                self.display_monitoring_status()

                # Wait for next check
                print(f"[WAITING] Next check in {check_interval} seconds...")
                print("-" * 70)
                time.sleep(check_interval)

        except KeyboardInterrupt:
            print("\n\n[INTERRUPT] Ctrl+C detected - initiating graceful shutdown...")
            self.cleanup()
        except Exception as e:
            print(f"\n[ERROR] Monitoring error: {e}")
            import traceback
            traceback.print_exc()
            self.cleanup()

    # =========================================================================
    # ITEM 29: Enhanced Run Demo Method
    # =========================================================================
    def run_demo(self, continuous_mode=False):
        """
        Main demo execution method with support for both modes.

        Parameters:
        - continuous_mode: If True, runs continuous monitoring loop
                          If False, runs one-time execution (original behavior)

        Continuous Mode:
        - Skips login delay simulation
        - Enters infinite monitoring loop
        - Shows popups when notifications are due
        - Runs until Ctrl+C

        One-Time Mode:
        - Simulates login delay
        - Checks and shows notifications once
        - Exits after completion
        """
        if continuous_mode:
            # Continuous monitoring mode
            print("\n" + "="*70)
            print("EMPLOYEE NOTIFICATION SYSTEM - CONTINUOUS MODE")
            print("="*70)
            print(f"Version: Phase 7 - Continuous Monitoring")
            print(f"User: {self.username}")
            print(f"Start Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
            print(f"Current Week: {datetime.now().isocalendar()[1]}")
            print("="*70)

            # Display configuration
            print("\n[CONFIG] System Configuration:")
            print(f"  - Check Interval: {self.config['demo_settings']['check_interval_seconds']} seconds")
            print(f"  - Snooze Duration: {self.config['demo_settings']['snooze_duration_minutes']} minutes")
            print(f"  - Timesheet Enabled: {self.config['timesheet_notification']['enabled']}")
            print(f"  - Training Enabled: {self.config['training_notification']['enabled']}")

            # Start continuous monitoring
            self.run_continuous_monitoring()

        else:
            # One-time execution mode (original behavior)
            print("\n" + "="*70)
            print("EMPLOYEE NOTIFICATION SYSTEM - ONE-TIME MODE")
            print("="*70)
            print(f"Version: Phase 6 - Business Logic Implementation")
            print(f"User: {self.username}")
            print(f"Start Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
            print(f"Current Week: {datetime.now().isocalendar()[1]}")
            print("="*70)

            # Display configuration summary
            print("\n[CONFIG] System Configuration:")
            print(f"  - Login Delay: {self.config['demo_settings']['login_delay_minutes']} minutes")
            print(f"  - Snooze Duration: {self.config['demo_settings']['snooze_duration_minutes']} minutes")
            print(f"  - Completion Check Delay: {self.config['demo_settings']['completion_check_delay_seconds']} seconds")
            print(f"  - Timesheet Enabled: {self.config['timesheet_notification']['enabled']}")
            print(f"  - Training Enabled: {self.config['training_notification']['enabled']}")

            # Simulate login delay
            print("\n[STEP 1] Simulating post-login delay...")
            self.wait_for_login_delay()

            # Check and show timesheet notification
            print("[STEP 2] Checking timesheet notification...")
            if self.check_timesheet_notification():
                print("[ACTION] Showing timesheet notification popup...")
                self.show_timesheet_popup()
                print("[OK] Timesheet notification workflow completed")
            else:
                print("[INFO] Timesheet notification not due at this time")

            # Check training notifications (if enabled)
            if self.config['training_notification']['enabled']:
                print("\n[STEP 3] Checking training notifications...")
                self.check_training_notifications()
            else:
                print("\n[STEP 3] Training notifications disabled - skipping")

            # Display completion summary
            print("\n" + "="*70)
            print("DEMO EXECUTION COMPLETE")
            print("="*70)
            print(f"End Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")

            # Show current state
            state = self.get_notification_state('timesheet')
            if state:
                print(f"\n[FINAL STATE]")
                print(f"  - Notification Type: timesheet")
                print(f"  - Current State: {state['current_state']}")
                print(f"  - Week Number: {state['week_number']}")
                if state['next_show']:
                    next_show = datetime.fromisoformat(state['next_show'])
                    print(f"  - Next Show: {next_show.strftime('%Y-%m-%d %H:%M:%S')}")
                print(f"  - Snooze Count: {state['snooze_count']}")

            print("\n[INFO] Check responses.log for detailed action history")
            print("="*70 + "\n")


# =========================================================================
# DEMO ENTRY POINT (Phase 7: Continuous Monitoring)
# =========================================================================
if __name__ == "__main__":
    """
    Main entry point for the Employee Notification System.

    Supports two modes:
    1. Continuous Mode (default): Runs in background, monitors for notifications
    2. One-Time Mode: Runs once and exits (for testing)

    Mode is controlled by 'run_continuously' setting in config.json
    """
    try:
        # Initialize the demo system
        demo = NotificationDemo()

        # Check if continuous mode is enabled in config
        continuous = demo.config['demo_settings'].get('run_continuously', False)

        if continuous:
            # Run in continuous monitoring mode
            print("\n[MODE] Starting in CONTINUOUS MONITORING mode")
            print("[INFO] Application will run in background and show notifications when due")
            print("[INFO] Press Ctrl+C to stop\n")
            demo.run_demo(continuous_mode=True)
        else:
            # Run in one-time execution mode (for testing)
            print("\n[MODE] Starting in ONE-TIME EXECUTION mode")
            print("[INFO] Application will run once and exit\n")
            demo.run_demo(continuous_mode=False)

    except KeyboardInterrupt:
        print("\n\n[INTERRUPT] Application stopped by user")
    except Exception as e:
        print(f"\n[ERROR] Application failed: {e}")
        import traceback
        traceback.print_exc()

# Made with Bob
