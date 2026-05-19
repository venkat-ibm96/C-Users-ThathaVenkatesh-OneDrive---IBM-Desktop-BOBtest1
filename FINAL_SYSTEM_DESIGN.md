# Intelligent Employee Notification System - Final Design

## 🎯 Complete Business Requirements

### Core Features
1. **Outlook Email Integration** - Auto-parse training emails and create notifications
2. **Intelligent Timesheet Workflow** - Smart reminder system with state management
3. **Multi-Laptop Deployment** - Centralized management across organization
4. **Configurable Timing** - Flexible scheduling for all notification types
5. **Response-Based Actions** - System behavior changes based on user responses
6. **Data Backup & Analytics** - Complete audit trail and actionable insights

---

## 🔄 Intelligent Timesheet Workflow (Detailed)

### Workflow State Machine

```mermaid
stateDiagram-v2
    [*] --> Monday_9AM: Every Monday 9 AM
    Monday_9AM --> Show_Popup: Display Timesheet Reminder
    
    Show_Popup --> Completed: User clicks "Completed"
    Show_Popup --> RemindLater: User clicks "Remind Me Later"
    Show_Popup --> OpenLink: User clicks "Open Link"
    
    Completed --> Wait_Next_Monday: Stop notifications
    Wait_Next_Monday --> Monday_9AM: Next Monday arrives
    
    RemindLater --> Wait_5Min: Wait 5 minutes
    Wait_5Min --> Show_Popup: Show popup again
    
    OpenLink --> Open_Browser: Launch timesheet URL
    Open_Browser --> Show_Completion_Check: Ask "Did you complete?"
    
    Show_Completion_Check --> Yes_Completed: User says "Yes"
    Show_Completion_Check --> No_NotCompleted: User says "No"
    
    Yes_Completed --> Wait_Next_Monday: Stop notifications
    No_NotCompleted --> Wait_5Min: Resume reminders
```

### Detailed Flow Explanation

#### **Monday 9:00 AM - Initial Popup**
```
┌─────────────────────────────────────────┐
│   Timesheet Submission Reminder         │
├─────────────────────────────────────────┤
│                                         │
│  Please submit your timesheet for       │
│  Week 20 (May 12-18, 2026)             │
│                                         │
│  Deadline: Friday 5:00 PM               │
│                                         │
├─────────────────────────────────────────┤
│  [Completed] [Remind Me Later] [Open]  │
└─────────────────────────────────────────┘
```

#### **Response 1: "Completed"**
- System marks timesheet as submitted
- No more popups until next Monday
- Log: `User: john.doe | Action: Completed | Time: 09:05 AM`
- Status: `COMPLETED_FOR_WEEK`

#### **Response 2: "Remind Me Later"**
- System waits 5 minutes
- Shows same popup again
- Can be clicked multiple times
- Log: `User: john.doe | Action: Remind Later | Time: 09:05 AM`
- Status: `SNOOZED_5MIN`

#### **Response 3: "Open Link"**
- Opens timesheet URL in browser
- After 30 seconds, shows completion check popup
- Log: `User: john.doe | Action: Opened Link | Time: 09:05 AM`
- Status: `LINK_OPENED`

#### **Completion Check Popup (after opening link)**
```
┌─────────────────────────────────────────┐
│   Timesheet Completion Check            │
├─────────────────────────────────────────┤
│                                         │
│  Did you complete your timesheet        │
│  submission?                            │
│                                         │
├─────────────────────────────────────────┤
│         [Yes] [No]                      │
└─────────────────────────────────────────┘
```

**If "Yes":**
- Stop all notifications for the week
- Log: `User: john.doe | Action: Confirmed Complete | Time: 09:06 AM`
- Status: `COMPLETED_FOR_WEEK`

**If "No":**
- Resume reminder cycle (5-minute intervals)
- Log: `User: john.doe | Action: Not Complete | Time: 09:06 AM`
- Status: `PENDING_REMINDER`

---

## 🏗️ Complete System Architecture

```mermaid
graph TB
    subgraph "Email Processing"
        A[Outlook Mailbox]
        B[Email Parser<br/>pywin32]
        C[Training Extractor]
    end
    
    subgraph "Central Server"
        D[Flask API]
        E[PostgreSQL DB]
        F[State Manager]
        G[Scheduler<br/>APScheduler]
        H[Action Engine]
    end
    
    subgraph "Employee Laptop"
        I[Client Service]
        J[State Tracker]
        K[Popup Display]
        L[Response Handler]
        M[Browser Launcher]
    end
    
    subgraph "Analytics & Backup"
        N[Response Logger]
        O[Backup Service]
        P[Analytics Dashboard]
        Q[Action Recommender]
    end
    
    A -->|Read| B
    B -->|Parse| C
    C -->|Create| E
    
    D <-->|API| E
    E -->|Schedule| G
    F -->|Manage States| E
    G -->|Trigger| D
    
    I -->|Fetch| D
    I -->|Track| J
    J -->|Display| K
    K -->|User Action| L
    L -->|Open URL| M
    M -->|Check Complete| K
    
    L -->|Log| N
    N -->|Store| E
    N -->|Backup| O
    E -->|Analyze| P
    P -->|Suggest| Q
```

---

## 💻 Technology Stack

### Core Technologies

1. **Python 3.8+** - Base language for all components
2. **pywin32 / win32com** - Outlook email integration
3. **Flask** - Web framework for admin dashboard and REST API
4. **PostgreSQL** - Database with state management
5. **APScheduler** - Task scheduling and cron jobs
6. **Tkinter** - Native GUI for popup windows
7. **SQLAlchemy** - ORM for database operations
8. **BeautifulSoup4** - HTML email parsing
9. **Requests** - HTTP client for API communication
10. **PyInstaller** - Package Python to standalone .exe

### Optional Components

11. **Redis** - Caching and real-time state (for large scale)
12. **spaCy/NLTK** - Advanced NLP for email parsing
13. **transitions** - State machine library
14. **pandas** - Data analysis for analytics

---

## 📊 Database Schema

```sql
-- Notifications Table
CREATE TABLE notifications (
    id SERIAL PRIMARY KEY,
    type VARCHAR(50), -- training, timesheet, survey
    source VARCHAR(50), -- email, manual
    title VARCHAR(255),
    message TEXT,
    link_url VARCHAR(500),
    priority VARCHAR(20),
    deadline DATE,
    created_date TIMESTAMP,
    active BOOLEAN DEFAULT TRUE
);

-- User Notification States (Critical for workflow)
CREATE TABLE user_notification_states (
    id SERIAL PRIMARY KEY,
    notification_id INTEGER REFERENCES notifications(id),
    username VARCHAR(100),
    computer_name VARCHAR(100),
    current_state VARCHAR(50), -- PENDING, SNOOZED, LINK_OPENED, COMPLETED, DISMISSED
    last_shown_at TIMESTAMP,
    next_show_at TIMESTAMP,
    snooze_count INTEGER DEFAULT 0,
    link_opened_at TIMESTAMP,
    completed_at TIMESTAMP,
    week_number INTEGER,
    year INTEGER,
    metadata JSONB
);

-- User Responses
CREATE TABLE user_responses (
    id SERIAL PRIMARY KEY,
    notification_id INTEGER REFERENCES notifications(id),
    username VARCHAR(100),
    computer_name VARCHAR(100),
    action VARCHAR(100), -- Completed, Remind Later, Open Link, Yes, No
    timestamp TIMESTAMP,
    state_before VARCHAR(50),
    state_after VARCHAR(50),
    session_id VARCHAR(100),
    ip_address VARCHAR(50)
);

-- Timesheet Tracking
CREATE TABLE timesheet_submissions (
    id SERIAL PRIMARY KEY,
    username VARCHAR(100),
    week_number INTEGER,
    year INTEGER,
    status VARCHAR(50), -- PENDING, SUBMITTED, OVERDUE
    first_reminder_at TIMESTAMP,
    last_reminder_at TIMESTAMP,
    completed_at TIMESTAMP,
    reminder_count INTEGER DEFAULT 0,
    link_open_count INTEGER DEFAULT 0,
    submission_method VARCHAR(50)
);

-- Action Log (For analytics)
CREATE TABLE action_log (
    id SERIAL PRIMARY KEY,
    username VARCHAR(100),
    notification_type VARCHAR(50),
    action_taken VARCHAR(100),
    timestamp TIMESTAMP,
    response_time_seconds INTEGER,
    context JSONB
);

-- Backup Log
CREATE TABLE backup_log (
    id SERIAL PRIMARY KEY,
    backup_date TIMESTAMP,
    backup_type VARCHAR(50),
    file_path VARCHAR(500),
    size_mb DECIMAL,
    status VARCHAR(50),
    error_message TEXT
);

-- Analytics Summary
CREATE TABLE analytics_summary (
    id SERIAL PRIMARY KEY,
    date DATE,
    notification_type VARCHAR(50),
    total_sent INTEGER,
    total_completed INTEGER,
    total_snoozed INTEGER,
    total_dismissed INTEGER,
    avg_response_time_minutes DECIMAL,
    completion_rate DECIMAL,
    generated_at TIMESTAMP
);
```

---

## 📦 System Components

### 1. Email Parser Service
- Connects to Outlook via COM interface
- Filters training emails by subject/sender
- Parses email content using regex
- Extracts training name, deadline, links
- Creates notifications automatically

### 2. State Manager
- Tracks notification state per user
- Manages state transitions
- Calculates next show times
- Handles snooze logic
- Resets weekly for timesheets

### 3. Client Service (Runs on laptops)
- Background service in system tray
- Polls server every 5 minutes
- Displays popups based on schedule
- Logs user responses
- Handles offline mode

### 4. Popup Display (Tkinter)
- Centered window, always on top
- Three buttons: Completed, Remind Later, Open Link
- Completion check popup after link open
- Customizable content from config

### 5. Admin Dashboard (Flask)
- Create/edit notifications
- View analytics and reports
- Monitor user compliance
- Configure schedules
- Export data

### 6. Backup Service
- Automated daily backups
- Incremental and full backups
- Compressed storage
- Backup verification

### 7. Analytics Engine
- Daily summary generation
- User compliance reports
- Action recommendations
- Trend analysis

---

## ⚙️ Configuration Files

### Timesheet Configuration
```json
{
  "timesheet_notification": {
    "enabled": true,
    "schedule": {
      "trigger_day": "Monday",
      "trigger_time": "09:00",
      "timezone": "Asia/Calcutta"
    },
    "content": {
      "title": "Timesheet Submission Reminder",
      "message": "Please submit your timesheet for Week {week_number}. Deadline: Friday 5:00 PM",
      "link": "https://timesheet.company.com",
      "buttons": ["Completed", "Remind Me Later", "Open Link"]
    },
    "behavior": {
      "snooze_duration_minutes": 5,
      "completion_check_delay_seconds": 30,
      "stop_on_completion": true,
      "reset_on_new_week": true
    }
  }
}
```

### Email Parser Configuration
```json
{
  "email_parser": {
    "enabled": true,
    "check_interval_minutes": 15,
    "outlook_mailbox": "training@company.com",
    "filters": {
      "subjects": ["Training", "Mandatory", "Course"],
      "senders": ["hr@company.com", "training@company.com"]
    },
    "parsing": {
      "extract_training_name": true,
      "extract_deadline": true,
      "extract_links": true
    }
  }
}
```

---

## 🚀 Deployment Strategy

### Phase 1: Server Setup (Day 1-2)
1. Install Python and dependencies
2. Set up PostgreSQL database
3. Deploy Flask application
4. Configure email parser
5. Test email-to-notification flow

### Phase 2: Client Development (Day 3-4)
1. Build client service
2. Create popup displays
3. Package with PyInstaller
4. Create Windows installer
5. Test on sample laptop

### Phase 3: Pilot Deployment (Day 5-7)
1. Deploy to 5-10 test users
2. Send test notifications
3. Gather feedback
4. Fix issues and refine

### Phase 4: Full Rollout (Week 2)
1. Deploy via Group Policy or SCCM
2. Monitor installation success
3. Provide user training
4. Track metrics and optimize

---

## 📈 Success Metrics

1. **Email Processing:** 95%+ parsing accuracy
2. **Notification Delivery:** 98%+ success rate
3. **User Engagement:** 85%+ response rate
4. **Timesheet Compliance:** 90%+ completion rate
5. **System Uptime:** 99.9% availability

---

## 🔄 How to Modify This Plan

### Adding New Requirements

**This plan is a living document!** You can modify it anytime by:

1. **Adding new notification types** - Just define the workflow and add to config
2. **Changing timing rules** - Update schedule configuration
3. **Modifying popup behavior** - Adjust state machine logic
4. **Adding new features** - Extend database schema and components
5. **Scaling up** - Add more servers, load balancers, etc.

### Example: Adding a New Survey Notification

If you want to add a survey notification later:

1. **Define the workflow** - When should it appear? What buttons?
2. **Update database** - Add survey-specific fields if needed
3. **Create configuration** - Define survey notification settings
4. **Update client** - Add survey popup template
5. **Deploy** - Push update to all clients

**The system is designed to be extensible!**

---

## 📝 Next Steps

1. **Review this plan** - Ensure all requirements are covered
2. **Provide feedback** - Any changes or additions needed?
3. **Answer questions** - See questions section below
4. **Approve for implementation** - Ready to start coding?
5. **Switch to Code mode** - Begin building the solution

---

## ❓ Questions Before Implementation

1. **Timesheet System:**
   - What is the exact timesheet portal URL?
   - Current timesheet submission process?

2. **Email Samples:**
   - Can you provide 2-3 sample training emails?
   - Are they HTML or plain text format?

3. **Scale:**
   - How many employees will use this?
   - Expected notification volume per week?

4. **Infrastructure:**
   - Do you have a server available?
   - Or should we use cloud hosting (AWS/Azure)?

5. **Integration:**
   - Any existing HR/training systems to integrate?
   - Single Sign-On (SSO) required?

---

## 💡 Important Notes

- **Flexibility:** This plan can be modified at any time with new requirements
- **Scalability:** Designed to start small and scale to thousands of users
- **Maintainability:** Python-based, easy to understand and modify
- **Extensibility:** Add new notification types without major changes
- **Future-proof:** Architecture supports future enhancements

**Ready to proceed? Let me know if you want to make any changes to this plan or if you're ready to start implementation!**
