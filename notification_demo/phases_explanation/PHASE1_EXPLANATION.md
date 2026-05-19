# Phase 1: Project Setup & Configuration - Detailed Explanation

## 🎯 What We Achieved

We successfully set up the **configuration foundation** for the Employee Notification System. This is Phase 1 of the demo implementation, which creates all the configuration files that control how the system behaves.

---

## 📁 Files Created

### 1. **config.json** - System Configuration File
### 2. **sample_emails.json** - Training Email Data

---

## 📋 config.json - Deep Dive

This file contains **all the settings** that control the notification system's behavior.

### **Section 1: demo_settings**

```json
{
  "demo_settings": {
    "username": "Venkatesh",
    "login_delay_minutes": 5,
    "snooze_duration_minutes": 5,
    "completion_check_delay_seconds": 30
  }
}
```

**What Each Setting Does:**

| Setting | Value | Purpose | Real-World Impact |
|---------|-------|---------|-------------------|
| `username` | "Venkatesh" | Identifies which employee is using the system | All notifications and logs will be tagged with this username |
| `login_delay_minutes` | 5 | How long to wait after system starts before showing first notification | Simulates waiting for user to log in and settle down |
| `snooze_duration_minutes` | 5 | How long to wait when user clicks "Remind Later" | User gets 5 minutes of peace before popup appears again |
| `completion_check_delay_seconds` | 30 | After clicking "Open Link", how long to wait before asking "Did you complete it?" | Gives user 30 seconds to actually complete the task |

**Why These Settings Matter:**

```
Scenario: User starts their computer at 9:00 AM

9:00 AM → System starts
         ↓ (login_delay_minutes = 5)
9:05 AM → First notification appears
         ↓ User clicks "Remind Later"
         ↓ (snooze_duration_minutes = 5)
9:10 AM → Notification appears again
         ↓ User clicks "Open Link"
         ↓ Browser opens timesheet website
         ↓ (completion_check_delay_seconds = 30)
9:10:30 → "Did you complete it?" popup appears
```

**For Quick Testing:**
You can change these values to speed up the demo:
- `login_delay_minutes: 0.5` → Wait only 30 seconds
- `snooze_duration_minutes: 1` → Snooze for 1 minute
- `completion_check_delay_seconds: 10` → Check after 10 seconds

---

### **Section 2: timesheet_notification**

```json
{
  "timesheet_notification": {
    "enabled": true,
    "title": "Timesheet Submission Reminder",
    "message": "Please submit your timesheet. Timely submission helps ensure accurate payroll processing.",
    "link": "https://time.ibm.com/week",
    "schedule": {
      "day": "Monday",
      "time": "09:00"
    }
  }
}
```

**What Each Setting Does:**

| Setting | Value | Purpose |
|---------|-------|---------|
| `enabled` | true | Turn timesheet notifications on/off |
| `title` | "Timesheet Submission Reminder" | Text shown at top of popup window |
| `message` | "Please submit your timesheet..." | Main message body in popup |
| `link` | "https://time.ibm.com/week" | URL that opens when user clicks "Open Link" |
| `schedule.day` | "Monday" | Which day of week to show notification |
| `schedule.time` | "09:00" | What time to show notification (24-hour format) |

**How This Creates the Popup:**

```
┌─────────────────────────────────────────────┐
│  Timesheet Submission Reminder              │  ← title
├─────────────────────────────────────────────┤
│                                             │
│  Please submit your timesheet. Timely      │  ← message
│  submission helps ensure accurate payroll   │
│  processing.                                │
│                                             │
│  ┌───────────┐ ┌──────────────┐ ┌────────┐│
│  │ Completed │ │ Remind Later │ │ Open   ││
│  └───────────┘ └──────────────┘ │ Link   ││
│                                  └────────┘│
└─────────────────────────────────────────────┘
                                    ↓ Opens this URL
                          https://time.ibm.com/week
```

**Weekly Schedule Logic:**

```
Week 1:
  Monday 9:00 AM → Show notification
  User completes → Mark as COMPLETED_FOR_WEEK
  Tuesday-Sunday → Don't show (already completed)

Week 2:
  Monday 9:00 AM → Show notification again (new week!)
  User completes → Mark as COMPLETED_FOR_WEEK
  Tuesday-Sunday → Don't show
```

---

### **Section 3: training_notification**

```json
{
  "training_notification": {
    "enabled": true,
    "check_emails": true,
    "email_check_interval_minutes": 15
  }
}
```

**What Each Setting Does:**

| Setting | Value | Purpose |
|---------|-------|---------|
| `enabled` | true | Turn training notifications on/off |
| `check_emails` | true | Should system check for training emails? |
| `email_check_interval_minutes` | 15 | How often to check for new training emails |

**How This Works:**

```
System starts → Check sample_emails.json
                ↓
Found 2 training emails:
  1. Cybersecurity Training (Deadline: May 31)
  2. Leadership Skills (Deadline: June 15)
                ↓
Every 15 minutes → Check if user completed training
                ↓
If not completed → Show notification popup
```

---

## 📧 sample_emails.json - Deep Dive

This file simulates **training notification emails** from IBM's training system.

### **Email Structure:**

```json
{
  "emails": [
    {
      "id": 1,
      "subject": "URGENT: Cybersecurity Awareness Training - Deadline May 31",
      "from": "training@ibm.com",
      "received": "2026-05-15T10:30:00Z",
      "body": "Dear Employee,\n\nThis is a mandatory reminder..."
    }
  ]
}
```

**Field Breakdown:**

| Field | Purpose | Example |
|-------|---------|---------|
| `id` | Unique identifier for each email | 1, 2, 3... |
| `subject` | Email subject line (shown in notification) | "URGENT: Cybersecurity..." |
| `from` | Sender's email address | "training@ibm.com" |
| `received` | When email was received (ISO timestamp) | "2026-05-15T10:30:00Z" |
| `body` | Full email content with details | "Dear Employee,\n\n..." |

### **Email 1: Cybersecurity Training**

```
Subject: URGENT: Cybersecurity Awareness Training - Deadline May 31
From: training@ibm.com
Received: May 15, 2026 at 10:30 AM

Content:
- Mandatory training
- Topics: Phishing, passwords, data protection, incident reporting
- Deadline: May 31, 2026
```

**Why This Email Matters:**
- **URGENT** keyword → High priority
- **Deadline** mentioned → Time-sensitive
- **Mandatory** → Must be completed

### **Email 2: Leadership Skills Training**

```
Subject: Leadership Skills Development Program - Deadline June 15
From: hr-training@ibm.com
Received: May 16, 2026 at 2:45 PM

Content:
- Enrolled in program
- Topics: Communication, team management, conflict resolution
- Duration: 4 modules, ~3 hours
- Deadline: June 15, 2026
```

**Why This Email Matters:**
- **Enrolled** → User is expected to complete
- **Deadline** → Time-sensitive
- **Duration info** → Helps user plan time

---

## 🔄 How Configuration Flows Through The System

### **The Big Picture:**

```
┌─────────────────────────────────────────────────────────────┐
│                    SYSTEM STARTUP                            │
└─────────────────────────────────────────────────────────────┘
                          ↓
┌─────────────────────────────────────────────────────────────┐
│  Step 1: Load config.json                                    │
│  - Read demo_settings                                        │
│  - Read timesheet_notification settings                      │
│  - Read training_notification settings                       │
└─────────────────────────────────────────────────────────────┘
                          ↓
┌─────────────────────────────────────────────────────────────┐
│  Step 2: Load sample_emails.json                            │
│  - Parse all training emails                                 │
│  - Extract deadlines and priorities                          │
└─────────────────────────────────────────────────────────────┘
                          ↓
┌─────────────────────────────────────────────────────────────┐
│  Step 3: Wait for Login Delay                               │
│  - Sleep for login_delay_minutes (5 minutes)                │
│  - Simulates user logging in and settling down              │
└─────────────────────────────────────────────────────────────┘
                          ↓
┌─────────────────────────────────────────────────────────────┐
│  Step 4: Check Timesheet Notification                       │
│  - Is it Monday at 9:00 AM? (from schedule)                 │
│  - Is timesheet_notification.enabled = true?                │
│  - Has user already completed this week?                    │
│  → If all conditions met: Show popup                        │
└─────────────────────────────────────────────────────────────┘
                          ↓
┌─────────────────────────────────────────────────────────────┐
│  Step 5: Check Training Notifications                       │
│  - Is training_notification.enabled = true?                 │
│  - Loop through emails from sample_emails.json              │
│  - For each email: Has user completed training?             │
│  → If not completed: Show popup                             │
└─────────────────────────────────────────────────────────────┘
                          ↓
┌─────────────────────────────────────────────────────────────┐
│  Step 6: Handle User Actions                                │
│  - User clicks "Completed" → Update database                │
│  - User clicks "Remind Later" → Wait snooze_duration        │
│  - User clicks "Open Link" → Open browser, wait             │
│    completion_check_delay_seconds, then ask "Did you        │
│    complete it?"                                            │
└─────────────────────────────────────────────────────────────┘
```

---

## 💡 Why This Configuration Design Is Important

### **1. Flexibility**
Change behavior without changing code:
```
Want faster demo? → Change login_delay_minutes to 0.5
Want different schedule? → Change schedule.day to "Friday"
Want to disable training? → Set training_notification.enabled to false
```

### **2. Realistic Simulation**
The configuration mimics real IBM systems:
- Real IBM timesheet URL: `https://time.ibm.com/week`
- Real email addresses: `training@ibm.com`, `hr-training@ibm.com`
- Real training topics: Cybersecurity, Leadership
- Real deadlines: May 31, June 15

### **3. Easy Testing**
Developers can test different scenarios by just editing JSON:
```json
// Quick demo mode
"login_delay_minutes": 0.1,  // 6 seconds
"snooze_duration_minutes": 0.5,  // 30 seconds

// Slow demo mode (for presentations)
"login_delay_minutes": 10,  // 10 minutes
"snooze_duration_minutes": 15  // 15 minutes
```

### **4. Separation of Concerns**
- **Configuration** (JSON files) → What to show, when to show
- **Code** (Python files) → How to show, how to handle actions
- **Database** (SQLite) → What was shown, what user did

---

## 🎬 Real-World Usage Examples

### **Example 1: Monday Morning Timesheet**

**Configuration:**
```json
{
  "timesheet_notification": {
    "enabled": true,
    "schedule": {
      "day": "Monday",
      "time": "09:00"
    }
  }
}
```

**What Happens:**
```
Monday 9:00 AM → System checks config
                → timesheet_notification.enabled = true
                → schedule.day = "Monday" ✓
                → schedule.time = "09:00" ✓
                → Show popup with title and message from config
```

### **Example 2: Training Email Notification**

**Configuration:**
```json
{
  "training_notification": {
    "enabled": true,
    "check_emails": true,
    "email_check_interval_minutes": 15
  }
}
```

**sample_emails.json:**
```json
{
  "emails": [
    {
      "id": 1,
      "subject": "URGENT: Cybersecurity Training - Deadline May 31"
    }
  ]
}
```

**What Happens:**
```
System starts → Load sample_emails.json
              → Found email ID 1: Cybersecurity Training
              → Check database: Has user completed training for email ID 1?
              → If not: Show popup with email subject and details
              
Every 15 minutes → Check again
                 → If still not completed: Show popup again
```

### **Example 3: Snooze Workflow**

**Configuration:**
```json
{
  "demo_settings": {
    "snooze_duration_minutes": 5
  }
}
```

**What Happens:**
```
9:00 AM → Popup appears
        → User clicks "Remind Later"
        → System reads snooze_duration_minutes = 5
        → System calculates: next_show = 9:00 + 5 minutes = 9:05
        → System saves to database: next_show = "2026-05-18T09:05:00"
        
9:03 AM → System checks database
        → next_show = 9:05 AM
        → Current time = 9:03 AM
        → Too early, don't show
        
9:05 AM → System checks database
        → next_show = 9:05 AM
        → Current time = 9:05 AM
        → Time reached, show popup again!
```

---

## 📊 Configuration Impact on User Experience

### **Good Configuration (Current):**
```json
{
  "login_delay_minutes": 5,
  "snooze_duration_minutes": 5,
  "completion_check_delay_seconds": 30
}
```

**User Experience:**
- ✅ System waits 5 minutes after login (user can settle in)
- ✅ Snooze gives 5 minutes of peace (reasonable time)
- ✅ Completion check waits 30 seconds (enough time to complete task)

### **Bad Configuration Example:**
```json
{
  "login_delay_minutes": 0,
  "snooze_duration_minutes": 1,
  "completion_check_delay_seconds": 5
}
```

**User Experience:**
- ❌ Popup appears immediately (annoying)
- ❌ Snooze only 1 minute (too short, feels naggy)
- ❌ Completion check after 5 seconds (not enough time)

---

## 🔧 How to Customize Configuration

### **For Different Users:**
```json
{
  "demo_settings": {
    "username": "John_Smith"  // Change to actual username
  }
}
```

### **For Different Schedules:**
```json
{
  "timesheet_notification": {
    "schedule": {
      "day": "Friday",  // Change to Friday
      "time": "16:00"   // Change to 4:00 PM
    }
  }
}
```

### **For Different Training:**
Add more emails to `sample_emails.json`:
```json
{
  "emails": [
    {
      "id": 3,
      "subject": "New Compliance Training - Deadline July 1",
      "from": "compliance@ibm.com",
      "received": "2026-05-18T09:00:00Z",
      "body": "Complete the new compliance training..."
    }
  ]
}
```

---

## 📝 Summary

**What we built:** Two configuration files that control all system behavior.

**Why it matters:** 
- Separates configuration from code
- Easy to customize without programming
- Realistic simulation of IBM systems
- Flexible for testing and demos

**How it helps:**
- **config.json** → Controls timing, messages, and schedules
- **sample_emails.json** → Provides realistic training email data
- Together they define **what** the system does, while the code defines **how** it does it

**Next step:** Phase 2 creates the database to store notification states and user responses, enabling the system to remember what happened.

---

*Created as part of Phase 1: Project Setup & Configuration*  
*Employee Notification System Demo*
