# Employee Notification System

A comprehensive notification system for employee reminders including timesheet submissions and training notifications.

## 📋 Project Overview

This system provides automated pop-up notifications for:
- **Timesheet Reminders**: Weekly reminders for timesheet submission
- **Training Notifications**: Individual notifications for mandatory training courses
- **Continuous Monitoring**: Background service that monitors and shows reminders

## 🚀 Features

- ✅ Configurable notification schedules
- ✅ Multiple action buttons (Completed, Remind Later, Open Link)
- ✅ State persistence across sessions
- ✅ 24-hour reminder cycles
- ✅ Deadline-aware notifications with color coding
- ✅ Response logging and tracking
- ✅ SQLite database for state management

## 📁 Project Structure

```
BOBtest1/
├── notification_demo/          # Main application directory
│   ├── notification_demo.py    # Core notification system
│   ├── init_database.py        # Database initialization
│   ├── reset_status.py         # Reset notification states
│   ├── config.json             # Configuration file
│   ├── sample_emails.json      # Sample training emails
│   └── phases_explanation/     # Implementation phase documentation
├── TRAINING_POPUP_IMPLEMENTATION_PLAN.md
├── CONTINUOUS_MONITORING_SOLUTION.md
├── CONTINUOUS_MONITORING_GUIDE.md
├── DEMO_SYSTEM_PLAN.md
└── README.md
```

## 🛠️ Installation

1. Clone the repository:
```bash
git clone <your-repo-url>
cd BOBtest1
```

2. Install required dependencies:
```bash
pip install tkinter  # Usually comes with Python
```

3. Initialize the database:
```bash
cd notification_demo
python init_database.py
```

## ⚙️ Configuration

Edit `notification_demo/config.json` to customize:
- Username
- Snooze duration
- Check intervals
- Notification schedules

## 🎯 Usage

### Run the notification system:
```bash
cd notification_demo
python notification_demo.py
```

### Reset notification states:
```bash
python reset_status.py
```

## 📊 Database Schema

The system uses SQLite with the following table:
- `notification_states`: Stores notification state, timestamps, and metadata

## 🔄 Workflow

1. System checks for due notifications
2. Shows pop-up with action buttons
3. User responds (Completed/Remind Later/Open Link)
4. State is saved to database
5. System continues monitoring for next reminder

## 📝 Documentation

- [Training Popup Implementation Plan](TRAINING_POPUP_IMPLEMENTATION_PLAN.md)
- [Continuous Monitoring Solution](CONTINUOUS_MONITORING_SOLUTION.md)
- [Continuous Monitoring Guide](CONTINUOUS_MONITORING_GUIDE.md)
- [Demo System Plan](DEMO_SYSTEM_PLAN.md)

## 🔮 Future Enhancements

- Real-time email integration (Outlook API)
- Training dashboard
- Email notifications for approaching deadlines
- Manager visibility into team training status

## 📄 License

Internal IBM Project

## 👤 Author

Venkatesh

## 📅 Version

Current Version: 1.0 (Demo Phase)
Last Updated: 2026-05-19
