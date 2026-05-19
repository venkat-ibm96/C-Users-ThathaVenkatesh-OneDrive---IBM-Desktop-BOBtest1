# Training Pop-up Notification - Detailed Implementation Plan

**Project:** Employee Notification System - Training Feature  
**Created:** 2026-05-18  
**Status:** Planning Phase  
**Estimated Time:** 6-8 hours

---

## 📋 Executive Summary

This plan details the implementation of a complete training notification pop-up system that:
- Detects training emails immediately when received
- Shows individual pop-ups for each training course
- Tracks completion per training with deadline awareness
- Reminds users every 24 hours until completed
- Follows the same response tracking pattern as timesheet notifications

---

## 🎯 Requirements Summary

Based on user specifications:

1. **Trigger:** Immediate detection when training email arrives (separate from timesheet flow)
2. **Actions:** Three buttons - "Completed", "Remind Later", "Open Training Link"
3. **Multiple Trainings:** One pop-up per training course
4. **State Tracking:** Per-course tracking with deadlines
5. **Reminder Frequency:** Every 24 hours until completed
6. **Response Tracking:** Same pattern as timesheet (database + log file)

---

## 🏗️ Architecture Overview

```mermaid
graph TB
    A[Email Detection] -->|Parse Training Email| B[Extract Training Info]
    B -->|Training ID, Name, Deadline, Link| C[Check Training State]
    C -->|Not Completed| D[Show Training Popup]
    C -->|Completed| E[Skip Notification]
    D -->|User Action| F{Action Type?}
    F -->|Completed| G[Mark Complete in DB]
    F -->|Remind Later| H[Set 24hr Reminder]
    F -->|Open Link| I[Launch Browser]
    I --> J[Show Completion Check]
    J -->|Yes| G
    J -->|No| H
    G --> K[Log Response]
    H --> K
```

---

## 📊 Database Schema Extensions

### Existing Table: `notification_states`
Current structure already supports training notifications:
- `notification_type` TEXT - Will use 'training_{training_id}'
- `current_state` TEXT - PENDING/SNOOZED/COMPLETED
- `data` TEXT - JSON field for training-specific data

### New JSON Data Structure in `data` field:
```json
{
  "training_id": "cyber-2026",
  "training_name": "Cybersecurity Awareness 2026",
  "deadline": "2026-05-31T23:59:59",
  "training_link": "https://training.company.com/course/cyber-2026",
  "email_subject": "Mandatory Training: Cybersecurity Awareness 2026",
  "email_from": "hr@company.com",
  "email_received": "2026-05-18T08:00:00"
}
```

### No Schema Changes Required!
The existing database structure is flexible enough to support training notifications.

---

## 🔧 Implementation Tasks Breakdown

### **Task 1: Analyze Existing Timesheet Popup** ⏱️ 30 minutes

**Objective:** Understand the pattern to replicate for training

**Files to Review:**
- [`show_timesheet_popup()`](notification_demo/notification_demo.py:349-509)
- [`show_completion_check()`](notification_demo/notification_demo.py:866-973)
- [`handle_response()`](notification_demo/notification_demo.py:518-573)

**Key Patterns to Extract:**
1. Window creation and positioning (500x300, centered, topmost)
2. Button layout and styling (3 buttons in frame)
3. Response handling flow
4. State update logic
5. Completion check trigger mechanism

**Deliverable:** Pattern documentation for reuse

---

### **Task 2: Design Training Database Schema** ⏱️ 45 minutes

**Objective:** Define how training data will be stored and queried

**Design Decisions:**

1. **Notification Type Naming:**
   - Format: `training_{training_id}`
   - Example: `training_cyber-2026`, `training_leadership-101`
   - Allows unique tracking per training course

2. **State Values:**
   - `PENDING` - Training not started
   - `SNOOZED` - User clicked "Remind Later"
   - `COMPLETED` - Training marked as complete
   - `LINK_OPENED` - User opened training link (awaiting completion check)

3. **Timestamp Fields:**
   - `last_shown` - Last time popup was displayed
   - `next_show` - Next scheduled reminder (24 hours from last_shown)
   - `completed_at` - When user marked training complete

4. **Data Field JSON Structure:**
   ```json
   {
     "training_id": "string",
     "training_name": "string",
     "deadline": "ISO timestamp",
     "training_link": "URL",
     "email_subject": "string",
     "email_from": "string",
     "email_received": "ISO timestamp",
     "reminder_count": 0
   }
   ```

**Deliverable:** Schema documentation and sample queries

---

### **Task 3: Create Training Popup UI Method** ⏱️ 2 hours

**Objective:** Build `show_training_popup()` method with Tkinter

**Method Signature:**
```python
def show_training_popup(self, training_data):
    """
    Display training notification popup.
    
    Args:
        training_data (dict): Training information including:
            - training_id: Unique identifier
            - training_name: Display name
            - deadline: Due date
            - training_link: URL to training portal
    """
```

**UI Specifications:**

1. **Window Properties:**
   - Title: "Training Notification"
   - Size: 550x350 pixels (slightly larger than timesheet)
   - Position: Centered on screen
   - Always on top: True
   - Background: White

2. **Content Layout:**
   ```
   ┌─────────────────────────────────────────┐
   │  🎓 Training Notification               │
   │                                         │
   │  Training Name: [Cybersecurity...]      │
   │  Deadline: May 31, 2026                 │
   │                                         │
   │  You have been assigned mandatory       │
   │  training. Please complete before       │
   │  the deadline.                          │
   │                                         │
   │  [Completed] [Remind Later] [Open Link] │
   └─────────────────────────────────────────┘
   ```

3. **UI Elements:**

   **Title Label:**
   - Text: "🎓 Training Notification"
   - Font: Arial 16pt bold
   - Padding: 20px top

   **Training Name Label:**
   - Text: "Training: {training_name}"
   - Font: Arial 14pt bold
   - Color: #1976D2 (blue)
   - Padding: 10px

   **Deadline Label:**
   - Text: "Deadline: {formatted_deadline}"
   - Font: Arial 12pt
   - Color: #D32F2F (red) if < 7 days, else #666666
   - Padding: 5px

   **Message Label:**
   - Text: Configurable message from config
   - Font: Arial 11pt
   - Wraplength: 500px
   - Justify: center
   - Padding: 20px

   **Button Frame:**
   - Layout: Horizontal, centered
   - Spacing: 15px between buttons

4. **Buttons:**

   **"Completed" Button:**
   - Size: 15 width, 2 height
   - Colors: bg=#4CAF50 (green), fg=white
   - Font: Arial 10pt bold
   - Action: Mark training complete, close window
   - Cursor: hand2

   **"Remind Later" Button:**
   - Size: 15 width, 2 height
   - Colors: bg=#FF9800 (orange), fg=white
   - Font: Arial 10pt bold
   - Action: Snooze for 24 hours, close window
   - Cursor: hand2

   **"Open Training Link" Button:**
   - Size: 15 width, 2 height
   - Colors: bg=#2196F3 (blue), fg=white
   - Font: Arial 10pt bold
   - Action: Open browser, close window, show completion check
   - Cursor: hand2

**Implementation Steps:**
1. Create Tkinter root window with specifications
2. Add title label with emoji icon
3. Add training name label (dynamic)
4. Add deadline label with color logic
5. Add message label
6. Create button frame
7. Add three action buttons with handlers
8. Implement button click handlers
9. Start mainloop

**Deliverable:** Working `show_training_popup()` method

---

### **Task 4: Implement Training State Management** ⏱️ 1.5 hours

**Objective:** Create methods to manage training notification states

**Methods to Implement:**

#### 4.1 `get_training_state(training_id)`
```python
def get_training_state(self, training_id):
    """
    Get current state for a specific training.
    
    Args:
        training_id (str): Unique training identifier
        
    Returns:
        dict: State information or None if not found
    """
    notification_type = f'training_{training_id}'
    return self.get_notification_state(notification_type)
```

#### 4.2 `update_training_state(training_id, new_state, training_data)`
```python
def update_training_state(self, training_id, new_state, training_data=None):
    """
    Update state for a specific training.
    
    Args:
        training_id (str): Unique training identifier
        new_state (str): New state (PENDING/SNOOZED/COMPLETED)
        training_data (dict): Training information to store
    """
    notification_type = f'training_{training_id}'
    
    # Calculate next_show based on state
    if new_state == 'SNOOZED':
        # 24 hours from now
        next_show = (datetime.now() + timedelta(hours=24)).isoformat()
    elif new_state == 'COMPLETED':
        next_show = None  # No more reminders
    else:
        next_show = datetime.now().isoformat()
    
    # Store training data in JSON format
    data_json = json.dumps(training_data) if training_data else None
    
    self.update_state(notification_type, new_state, {'data': data_json})
```

#### 4.3 `check_training_due(training_id)`
```python
def check_training_due(self, training_id):
    """
    Check if training notification should be shown.
    
    Args:
        training_id (str): Unique training identifier
        
    Returns:
        bool: True if notification should be shown
    """
    state = self.get_training_state(training_id)
    
    if not state:
        return True  # First time, show notification
    
    if state['current_state'] == 'COMPLETED':
        return False  # Already completed
    
    if state['next_show']:
        next_show_time = datetime.fromisoformat(state['next_show'])
        if datetime.now() < next_show_time:
            return False  # Still in snooze period
    
    return True  # Show notification
```

**Deliverable:** Three state management methods

---

### **Task 5: Enhanced Training Email Parsing** ⏱️ 1 hour

**Objective:** Extract structured training data from emails

**Current Implementation Issues:**
- [`check_training_notifications()`](notification_demo/notification_demo.py:789-857) only detects emails
- Doesn't extract training details
- Doesn't create structured data

**Enhanced Implementation:**

```python
def parse_training_email(self, email):
    """
    Parse training email and extract structured data.
    
    Args:
        email (dict): Email data from sample_emails.json
        
    Returns:
        dict: Structured training data or None if not training email
    """
    subject = email.get('subject', '')
    body = email.get('body', '')
    
    # Check if training email
    if not ('training' in subject.lower() or 'mandatory' in subject.lower()):
        return None
    
    # Extract training ID (simplified - use email ID for demo)
    training_id = f"training-{email.get('id')}"
    
    # Extract training name from subject
    training_name = subject
    
    # Extract deadline from body (look for "Deadline:" pattern)
    deadline = None
    for line in body.split('\n'):
        if 'deadline:' in line.lower():
            # Parse deadline (simplified)
            deadline_str = line.split(':', 1)[1].strip()
            try:
                deadline = datetime.strptime(deadline_str, '%B %d, %Y').isoformat()
            except:
                deadline = (datetime.now() + timedelta(days=30)).isoformat()
            break
    
    if not deadline:
        deadline = (datetime.now() + timedelta(days=30)).isoformat()
    
    # Extract training link from body
    training_link = None
    for line in body.split('\n'):
        if 'http' in line:
            # Extract URL (simplified)
            words = line.split()
            for word in words:
                if word.startswith('http'):
                    training_link = word
                    break
            if training_link:
                break
    
    if not training_link:
        training_link = "https://training.company.com"
    
    return {
        'training_id': training_id,
        'training_name': training_name,
        'deadline': deadline,
        'training_link': training_link,
        'email_subject': subject,
        'email_from': email.get('from', 'Unknown'),
        'email_received': email.get('received', datetime.now().isoformat())
    }
```

**Enhanced `check_training_notifications()`:**
```python
def check_training_notifications(self):
    """
    Check and process training notifications from simulated emails.
    Shows popup for each pending training.
    """
    print(f"\n{'='*70}")
    print("CHECKING TRAINING NOTIFICATIONS")
    print(f"{'='*70}")
    
    try:
        # Load sample emails
        emails_path = os.path.join(os.path.dirname(__file__), 'sample_emails.json')
        
        if not os.path.exists(emails_path):
            print("[WARNING] sample_emails.json not found")
            return
        
        with open(emails_path, 'r', encoding='utf-8') as f:
            email_data = json.load(f)
        
        emails = email_data.get('emails', [])
        print(f"[OK] Loaded {len(emails)} simulated emails")
        
        # Process each email
        trainings_to_show = []
        for email in emails:
            training_data = self.parse_training_email(email)
            
            if training_data:
                print(f"\n[FOUND] Training: {training_data['training_name']}")
                print(f"  - Deadline: {training_data['deadline']}")
                
                # Check if should show notification
                if self.check_training_due(training_data['training_id']):
                    trainings_to_show.append(training_data)
                    print(f"  - Status: DUE - Will show popup")
                else:
                    print(f"  - Status: Already handled or snoozed")
        
        # Show popup for each due training
        for training_data in trainings_to_show:
            print(f"\n[ACTION] Showing popup for: {training_data['training_name']}")
            self.show_training_popup(training_data)
        
        if not trainings_to_show:
            print(f"\n[INFO] No training notifications due at this time")
        
        print(f"{'='*70}\n")
        
    except Exception as e:
        print(f"[ERROR] Error checking training notifications: {e}")
        print(f"{'='*70}\n")
```

**Deliverable:** Enhanced email parsing and notification checking

---

### **Task 6: Integrate Training into Main Flow** ⏱️ 30 minutes

**Objective:** Add training notifications to demo execution

**Current Flow in [`run_demo()`](notification_demo/notification_demo.py:716-784):**
1. Wait for login delay
2. Check timesheet notification
3. Check training notifications (but no popup)

**Enhanced Flow:**
```python
def run_demo(self):
    """Main demo loop with training support."""
    print("\n" + "="*70)
    print("EMPLOYEE NOTIFICATION SYSTEM - DEMO")
    print("="*70)
    # ... existing code ...
    
    # Step 1: Login delay
    print("\n[STEP 1] Simulating post-login delay...")
    self.wait_for_login_delay()
    
    # Step 2: Timesheet notification
    print("[STEP 2] Checking timesheet notification...")
    if self.check_timesheet_notification():
        print("[ACTION] Showing timesheet notification popup...")
        self.show_timesheet_popup()
        print("[OK] Timesheet notification workflow completed")
    else:
        print("[INFO] Timesheet notification not due at this time")
    
    # Step 3: Training notifications (ENHANCED)
    if self.config['training_notification']['enabled']:
        print("\n[STEP 3] Checking training notifications...")
        self.check_training_notifications()  # Now shows popups!
    else:
        print("\n[STEP 3] Training notifications disabled - skipping")
    
    # ... rest of existing code ...
```

**Key Changes:**
- Training notifications now trigger popups
- Each training gets its own popup (sequential)
- Training flow is independent of timesheet flow

**Deliverable:** Updated `run_demo()` method

---

### **Task 7: Implement 24-Hour Reminder Logic** ⏱️ 45 minutes

**Objective:** Ensure reminders appear every 24 hours until completed

**Implementation in `update_training_state()`:**

```python
def update_training_state(self, training_id, new_state, training_data=None):
    """Update training state with 24-hour reminder logic."""
    
    notification_type = f'training_{training_id}'
    current_time = datetime.now()
    
    # Get existing state to track reminder count
    existing_state = self.get_training_state(training_id)
    reminder_count = 0
    if existing_state and existing_state.get('data'):
        try:
            data = json.loads(existing_state['data'])
            reminder_count = data.get('reminder_count', 0)
        except:
            pass
    
    # Calculate next_show based on state
    next_show = None
    if new_state == 'SNOOZED':
        # 24 hours from now
        next_show = (current_time + timedelta(hours=24)).isoformat()
        reminder_count += 1
        print(f"[INFO] Training reminder #{reminder_count} scheduled for 24 hours")
    elif new_state == 'COMPLETED':
        next_show = None
        print(f"[INFO] Training completed - no more reminders")
    elif new_state == 'PENDING':
        # Check immediately
        next_show = current_time.isoformat()
    
    # Update training data with reminder count
    if training_data:
        training_data['reminder_count'] = reminder_count
        data_json = json.dumps(training_data)
    else:
        data_json = None
    
    # Store in database
    conn = sqlite3.connect(self.db_path)
    cursor = conn.cursor()
    
    cursor.execute('''
        INSERT INTO notification_states 
        (username, notification_type, current_state, last_shown, next_show, data)
        VALUES (?, ?, ?, ?, ?, ?)
    ''', (self.username, notification_type, new_state, 
          current_time.isoformat(), next_show, data_json))
    
    conn.commit()
    conn.close()
    
    print(f"[OK] Training state updated: {new_state}")
```

**Testing Scenarios:**
1. User clicks "Remind Later" → Next popup in 24 hours
2. User clicks "Completed" → No more popups
3. User clicks "Open Link" then "No" → Next popup in 24 hours
4. User clicks "Open Link" then "Yes" → No more popups

**Deliverable:** 24-hour reminder logic implementation

---

### **Task 8: Training Completion Check Popup** ⏱️ 1 hour

**Objective:** Create completion check for training (similar to timesheet)

**Method Implementation:**

```python
def show_training_completion_check(self, training_data):
    """
    Display completion check popup after user opens training link.
    
    Args:
        training_data (dict): Training information
    """
    print("\n" + "=" * 70)
    print("SHOWING TRAINING COMPLETION CHECK POPUP")
    print("=" * 70)
    
    # Create window
    root = tk.Tk()
    root.title("Training Completion Check")
    
    # Window size: 450x250 pixels
    window_width = 450
    window_height = 250
    
    # Center window
    screen_width = root.winfo_screenwidth()
    screen_height = root.winfo_screenheight()
    x_position = (screen_width - window_width) // 2
    y_position = (screen_height - window_height) // 2
    root.geometry(f"{window_width}x{window_height}+{x_position}+{y_position}")
    
    # Always on top
    root.attributes('-topmost', True)
    
    print(f"[OK] Completion check window created: {window_width}x{window_height}")
    
    # Training name label
    training_label = tk.Label(
        root,
        text=f"Training: {training_data['training_name']}",
        font=font.Font(family="Arial", size=11, weight="bold"),
        wraplength=400,
        justify="center",
        pady=15
    )
    training_label.pack()
    
    # Question label
    question_font = font.Font(family="Arial", size=12)
    question_label = tk.Label(
        root,
        text="Did you complete this training?",
        font=question_font,
        wraplength=400,
        justify="center",
        pady=20
    )
    question_label.pack()
    
    # Button frame
    button_frame = tk.Frame(root)
    button_frame.pack(pady=20)
    
    button_font = font.Font(family="Arial", size=10, weight="bold")
    
    def on_yes():
        """Handle Yes - training completed."""
        print("\n[USER ACTION] Clicked: Yes - Training Completed")
        self.handle_training_response(
            training_data['training_id'],
            'Yes - Completed',
            training_data
        )
        root.destroy()
    
    def on_no():
        """Handle No - training not completed."""
        print("\n[USER ACTION] Clicked: No - Training Not Completed")
        self.handle_training_response(
            training_data['training_id'],
            'No - Not Completed',
            training_data
        )
        root.destroy()
    
    # Yes button (green)
    yes_button = tk.Button(
        button_frame,
        text="Yes",
        width=12,
        height=2,
        bg="#4CAF50",
        fg="white",
        font=button_font,
        command=on_yes,
        cursor="hand2"
    )
    yes_button.grid(row=0, column=0, padx=20, pady=5)
    print("[OK] 'Yes' button added (green)")
    
    # No button (red)
    no_button = tk.Button(
        button_frame,
        text="No",
        width=12,
        height=2,
        bg="#F44336",
        fg="white",
        font=button_font,
        command=on_no,
        cursor="hand2"
    )
    no_button.grid(row=0, column=1, padx=20, pady=5)
    print("[OK] 'No' button added (red)")
    
    print("=" * 70)
    print("[INFO] Waiting for user response...")
    print("=" * 70)
    
    # Start event loop
    root.mainloop()
```

**Integration in "Open Link" Button:**
```python
def on_open_link():
    """Handle Open Training Link button click."""
    print(f"\n[USER ACTION] Clicked: Open Training Link")
    self.handle_training_response(
        training_data['training_id'],
        'Open Link',
        training_data
    )
    
    # Open browser
    webbrowser.open(training_data['training_link'])
    root.destroy()
    
    # Wait configured delay
    delay_seconds = self.config['demo_settings']['completion_check_delay_seconds']
    print(f"[INFO] Waiting {delay_seconds} seconds before completion check...")
    time.sleep(delay_seconds)
    
    # Show completion check
    self.show_training_completion_check(training_data)
```

**Deliverable:** Training completion check popup

---

### **Task 9: Training Response Handlers** ⏱️ 45 minutes

**Objective:** Handle and log all training user actions

**Method Implementation:**

```python
def handle_training_response(self, training_id, action, training_data):
    """
    Handle user response for training notification.
    
    Args:
        training_id (str): Unique training identifier
        action (str): User action (Completed/Remind Later/Open Link/Yes/No)
        training_data (dict): Training information
    """
    print(f"\n[RESPONSE] Training: {training_id} | Action: {action}")
    
    # Log response
    self.log_training_response(training_id, action, training_data)
    
    # Update state based on action
    if action == 'Completed' or action == 'Yes - Completed':
        self.update_training_state(training_id, 'COMPLETED', training_data)
        print(f"[OK] Training marked as completed")
        
    elif action == 'Remind Later' or action == 'No - Not Completed':
        self.update_training_state(training_id, 'SNOOZED', training_data)
        print(f"[OK] Training reminder set for 24 hours")
        
    elif action == 'Open Link':
        # Don't change state yet - wait for completion check
        print(f"[INFO] Training link opened - awaiting completion check")

def log_training_response(self, training_id, action, training_data):
    """
    Log training response to database and file.
    
    Args:
        training_id (str): Unique training identifier
        action (str): User action
        training_data (dict): Training information
    """
    timestamp = datetime.now().isoformat()
    notification_type = f'training_{training_id}'
    
    # Log to database
    conn = sqlite3.connect(self.db_path)
    cursor = conn.cursor()
    
    cursor.execute('''
        INSERT INTO responses (username, notification_type, action, timestamp)
        VALUES (?, ?, ?, ?)
    ''', (self.username, notification_type, action, timestamp))
    
    conn.commit()
    conn.close()
    
    # Log to file
    log_path = os.path.join(os.path.dirname(__file__), 'responses.log')
    with open(log_path, 'a', encoding='utf-8') as f:
        log_entry = (
            f"[{timestamp}] "
            f"User: {self.username} | "
            f"Type: {notification_type} | "
            f"Training: {training_data['training_name']} | "
            f"Action: {action}\n"
        )
        f.write(log_entry)
    
    print(f"[OK] Response logged: {action}")
```

**Response Flow:**
1. User clicks button → `handle_training_response()` called
2. Response logged to database and file
3. State updated based on action
4. Console confirmation printed

**Deliverable:** Complete response handling system

---

### **Task 10: End-to-End Testing** ⏱️ 1.5 hours

**Objective:** Verify complete training notification workflow

**Test Scenarios:**

#### Test 1: First Training Notification
**Steps:**
1. Run demo with fresh database
2. Wait for login delay
3. Verify training popup appears
4. Check popup displays correct training info
5. Verify all 3 buttons are present

**Expected Results:**
- ✅ Popup appears after timesheet notification
- ✅ Training name and deadline displayed
- ✅ All buttons functional
- ✅ Window centered and on top

#### Test 2: "Completed" Action
**Steps:**
1. Show training popup
2. Click "Completed" button
3. Check database state
4. Run demo again
5. Verify no popup for completed training

**Expected Results:**
- ✅ State = COMPLETED in database
- ✅ Response logged
- ✅ No popup on second run
- ✅ Console shows "Already completed"

#### Test 3: "Remind Later" - 24 Hour Cycle
**Steps:**
1. Show training popup
2. Click "Remind Later"
3. Check database next_show timestamp
4. Verify it's 24 hours in future
5. Manually set next_show to past
6. Run demo again
7. Verify popup appears again

**Expected Results:**
- ✅ State = SNOOZED
- ✅ next_show = current_time + 24 hours
- ✅ Popup appears when next_show is past
- ✅ reminder_count incremented

#### Test 4: "Open Link" → Completion Check
**Steps:**
1. Show training popup
2. Click "Open Link"
3. Verify browser opens
4. Wait 30 seconds
5. Verify completion check popup appears
6. Click "Yes"
7. Check final state

**Expected Results:**
- ✅ Browser opens to training link
- ✅ Completion check appears after delay
- ✅ "Yes" marks training complete
- ✅ State = COMPLETED
- ✅ Both actions logged

#### Test 5: "Open Link" → "No" → Reminder
**Steps:**
1. Show training popup
2. Click "Open Link"
3. Wait for completion check
4. Click "No"
5. Check database state
6. Verify next reminder scheduled

**Expected Results:**
- ✅ State = SNOOZED
- ✅ next_show = current_time + 24 hours
- ✅ Response logged as "No - Not Completed"

#### Test 6: Multiple Trainings
**Steps:**
1. Ensure sample_emails.json has 2 trainings
2. Run demo
3. Verify first training popup appears
4. Complete first training
5. Verify second training popup appears
6. Complete second training

**Expected Results:**
- ✅ Both popups appear sequentially
- ✅ Each training tracked separately
- ✅ Both responses logged
- ✅ Both marked complete

#### Test 7: Deadline Color Logic
**Steps:**
1. Modify training deadline to < 7 days
2. Show training popup
3. Verify deadline text is red
4. Modify deadline to > 7 days
5. Show training popup
6. Verify deadline text is gray

**Expected Results:**
- ✅ Red color for urgent deadlines
- ✅ Gray color for normal deadlines

**Deliverable:** Test report with all scenarios passed

---

### **Task 11: Configuration Updates** ⏱️ 30 minutes

**Objective:** Add training-specific configuration options

**Enhanced [`config.json`](notification_demo/config.json:1):**

```json
{
  "demo_settings": {
    "username": "Venkatesh",
    "login_delay_minutes": 5,
    "snooze_duration_minutes": 5,
    "completion_check_delay_seconds": 30
  },
  "timesheet_notification": {
    "enabled": true,
    "title": "Timesheet Submission Reminder",
    "message": "Please submit your timesheet. Timely submission helps ensure accurate payroll processing.",
    "link": "https://time.ibm.com/week",
    "schedule": {
      "day": "Monday",
      "time": "09:00"
    }
  },
  "training_notification": {
    "enabled": true,
    "check_emails": true,
    "email_check_interval_minutes": 15,
    "reminder_frequency_hours": 24,
    "urgent_deadline_days": 7,
    "popup_title": "🎓 Training Notification",
    "popup_message": "You have been assigned mandatory training. Please complete before the deadline.",
    "completion_check_message": "Did you complete this training?"
  }
}
```

**New Configuration Fields:**
- `reminder_frequency_hours`: 24 (how often to remind)
- `urgent_deadline_days`: 7 (threshold for red deadline color)
- `popup_title`: Customizable title
- `popup_message`: Customizable message
- `completion_check_message`: Customizable completion question

**Usage in Code:**
```python
# In show_training_popup()
config = self.config['training_notification']
title_text = config.get('popup_title', '🎓 Training Notification')
message_text = config.get('popup_message', 'Please complete your training.')

# In update_training_state()
reminder_hours = self.config['training_notification']['reminder_frequency_hours']
next_show = (current_time + timedelta(hours=reminder_hours)).isoformat()

# In show_training_popup() - deadline color
urgent_days = self.config['training_notification']['urgent_deadline_days']
deadline_date = datetime.fromisoformat(training_data['deadline'])
days_until = (deadline_date - datetime.now()).days
deadline_color = "#D32F2F" if days_until < urgent_days else "#666666"
```

**Deliverable:** Updated configuration file and usage

---

### **Task 12: Documentation** ⏱️ 45 minutes

**Objective:** Document the training notification feature

**Documentation Files to Create/Update:**

#### 12.1 Update README.md
Add section:
```markdown
## Training Notifications

### Overview
The system automatically detects training emails and displays pop-up notifications for each mandatory training course.

### Features
- ✅ Immediate notification when training email detected
- ✅ Individual popup for each training
- ✅ Three action options: Completed, Remind Later, Open Link
- ✅ 24-hour reminder frequency
- ✅ Per-course completion tracking
- ✅ Deadline awareness with visual indicators
- ✅ Completion verification after opening training link

### Workflow
1. System detects training email
2. Popup appears with training details
3. User can:
   - Mark as completed (no more reminders)
   - Remind later (popup in 24 hours)
   - Open training link (browser opens, completion check follows)
4. All actions logged to database and file

### Configuration
Edit `config.json` to customize:
- `reminder_frequency_hours`: How often to remind (default: 24)
- `urgent_deadline_days`: Deadline threshold for red color (default: 7)
- `popup_message`: Custom message text
```

#### 12.2 Create TRAINING_FEATURE.md
Detailed technical documentation:
```markdown
# Training Notification Feature - Technical Documentation

## Architecture
[Diagram and explanation]

## Database Schema
[Table structure and queries]

## API Methods
[Method signatures and usage]

## Configuration Options
[All config parameters]

## Testing Guide
[How to test the feature]

## Troubleshooting
[Common issues and solutions]
```

#### 12.3 Update Code Comments
Add comprehensive docstrings to all new methods:
- `show_training_popup()`
- `parse_training_email()`
- `get_training_state()`
- `update_training_state()`
- `check_training_due()`
- `handle_training_response()`
- `log_training_response()`
- `show_training_completion_check()`

**Deliverable:** Complete documentation package

---

## 📈 Implementation Timeline

### Phase 1: Foundation (2 hours)
- Task 1: Analyze existing patterns
- Task 2: Design database schema
- Task 5: Enhanced email parsing

### Phase 2: Core UI (2.5 hours)
- Task 3: Create training popup
- Task 8: Completion check popup

### Phase 3: Business Logic (2 hours)
- Task 4: State management
- Task 7: 24-hour reminder logic
- Task 9: Response handlers

### Phase 4: Integration & Testing (2.5 hours)
- Task 6: Main flow integration
- Task 10: End-to-end testing

### Phase 5: Polish (1 hour)
- Task 11: Configuration updates
- Task 12: Documentation

**Total Estimated Time: 10 hours**

---

## 🎯 Success Criteria

The training notification feature is complete when:

1. ✅ Training emails are detected and parsed correctly
2. ✅ Individual popup appears for each training
3. ✅ All three buttons work as expected
4. ✅ 24-hour reminder cycle functions properly
5. ✅ Completion check appears after opening link
6. ✅ All actions are logged to database and file
7. ✅ State persists across demo runs
8. ✅ Multiple trainings are handled sequentially
9. ✅ Deadline colors display correctly
10. ✅ Configuration options work as documented

---

## 🔄 Integration Points

### With Existing Code:
- Uses existing [`get_notification_state()`](notification_demo/notification_demo.py:212) method
- Uses existing [`update_state()`](notification_demo/notification_demo.py:261) method
- Uses existing [`log_response()`](notification_demo/notification_demo.py:578) pattern
- Uses existing database tables (no schema changes)
- Follows existing UI patterns from timesheet popup

### New Components:
- `show_training_popup()` - New method
- `parse_training_email()` - New method
- `get_training_state()` - Wrapper method
- `update_training_state()` - Wrapper method
- `check_training_due()` - New method
- `handle_training_response()` - New method
- `log_training_response()` - New method
- `show_training_completion_check()` - New method

---

## 📝 Implementation Notes

### Design Decisions:
1. **No Schema Changes**: Reuse existing tables with JSON data field
2. **Sequential Popups**: Show one training at a time (not all at once)
3. **24-Hour Cycle**: Fixed reminder frequency (configurable)
4. **Per-Course Tracking**: Each training has unique state
5. **Deadline Awareness**: Visual indicator for urgent trainings

### Assumptions:
1. Training emails follow consistent format
2. Each training has unique identifier
3. User completes one training before next popup
4. Browser opens successfully for training links
5. 30-second delay sufficient for completion check

### Future Enhancements:
1. Email integration with Outlook API
2. Training dashboard showing all pending trainings
3. Email notifications for approaching deadlines
4. Training completion certificates
5. Manager visibility into team training status

---

## 🚀 Ready to Implement

This plan provides:
- ✅ Complete task breakdown (12 tasks)
- ✅ Detailed specifications for each component
- ✅ Code examples and patterns
- ✅ Testing scenarios
- ✅ Timeline estimates
- ✅ Success criteria

**Next Step:** Begin implementation with Task 1 (Analyze Existing Patterns)

---

**Document Version:** 1.0  
**Last Updated:** 2026-05-18  
**Status:** Ready for Implementation
