# Continuous Monitoring Guide
## Employee Notification System - Background Execution

## Overview

The Employee Notification System now supports **continuous background monitoring**, which means the application runs continuously and automatically shows notification popups when they are due, including after snooze periods expire.

## Features

✅ **Automatic Background Monitoring** - Runs silently in the background  
✅ **Smart Snooze Handling** - Automatically shows reminders after snooze period expires  
✅ **Real-time Status Display** - Shows countdown timers and notification states  
✅ **Graceful Shutdown** - Clean exit with Ctrl+C  
✅ **Dual Mode Support** - Switch between continuous and one-time execution  

## Configuration

### Enable/Disable Continuous Mode

Edit `notification_demo/config.json`:

```json
{
  "demo_settings": {
    "username": "Venkatesh",
    "login_delay_minutes": 5,
    "snooze_duration_minutes": 5,
    "completion_check_delay_seconds": 30,
    "run_continuously": true,          // Set to true for continuous mode
    "check_interval_seconds": 60       // How often to check (in seconds)
  }
}
```

**Settings:**
- `run_continuously`: `true` = continuous mode, `false` = one-time execution
- `check_interval_seconds`: How often to check for due notifications (default: 60 seconds)

## How to Use

### Starting the Application

**Windows PowerShell:**
```powershell
cd notification_demo
python notification_demo.py
```

**Windows Command Prompt:**
```cmd
cd notification_demo
python notification_demo.py
```

### What Happens

1. **Application Starts**
   - Loads configuration
   - Initializes database
   - Enters monitoring loop

2. **Continuous Monitoring**
   - Checks every 60 seconds for due notifications
   - Shows popup when notification is due
   - Displays status with countdown timers

3. **User Interaction**
   - Click "Completed" → No more reminders until next Monday 9:00 AM
   - Click "Remind Me Later" → Snooze for 5 minutes, popup shows again automatically
   - Click "Open Link" → Opens browser, asks for completion confirmation

### Stopping the Application

Press **Ctrl+C** in the terminal to stop monitoring gracefully.

## Example Session

```
======================================================================
EMPLOYEE NOTIFICATION SYSTEM - CONTINUOUS MODE
======================================================================
Version: Phase 7 - Continuous Monitoring
User: Venkatesh
Start Time: 2026-05-18 22:36:43
Current Week: 21
======================================================================

[CONFIG] System Configuration:
  - Check Interval: 60 seconds
  - Snooze Duration: 5 minutes
  - Timesheet Enabled: True
  - Training Enabled: True

======================================================================
CONTINUOUS MONITORING MODE STARTED
======================================================================
[INFO] Monitoring interval: 60 seconds
[INFO] Press Ctrl+C to stop monitoring
======================================================================

[CHECK #1] 2026-05-18 22:36:43
----------------------------------------------------------------------
[CHECKING] Timesheet notification...
[ACTION] Showing timesheet popup...

[User clicks "Remind Me Later"]

[OK] Notification snoozed for 5 minutes

======================================================================
MONITORING STATUS - 2026-05-18 22:36:49
======================================================================

[TIMESHEET NOTIFICATION]
  Status: SNOOZED
  Week: 21 (Current: 21)
  Next Show: 2026-05-18 22:41:49 (4 min)
  Snooze Count: 3

[WAITING] Next check in 60 seconds...
----------------------------------------------------------------------

[CHECK #2] 2026-05-18 22:37:49
----------------------------------------------------------------------
[CHECKING] Timesheet notification...
[INFO] Still in snooze period (3 minutes remaining)
[INFO] Timesheet notification not due

[WAITING] Next check in 60 seconds...
----------------------------------------------------------------------

... (continues checking every 60 seconds) ...

[CHECK #5] 2026-05-18 22:41:49
----------------------------------------------------------------------
[CHECKING] Timesheet notification...
[INFO] Snooze period expired
[ACTION] Showing timesheet popup...

[Popup appears automatically!]
```

## Monitoring Status Display

The system shows real-time status after each check:

```
======================================================================
MONITORING STATUS - 2026-05-18 22:37:49
======================================================================

[TIMESHEET NOTIFICATION]
  Status: SNOOZED
  Week: 21 (Current: 21)
  Next Show: 2026-05-18 22:41:49 (3 min)  ← Countdown timer
  Snooze Count: 3

[TRAINING NOTIFICATION]
  Status: Enabled (checking emails)

======================================================================
```

## Notification States

| State | Description | Next Action |
|-------|-------------|-------------|
| `PENDING` | Initial state, notification ready to show | Shows popup on next check |
| `SNOOZED` | User clicked "Remind Me Later" | Shows popup after snooze period expires |
| `COMPLETED_FOR_WEEK` | User completed the task | No more popups until next Monday 9:00 AM |

## Snooze Behavior

When you click **"Remind Me Later"**:

1. Popup closes immediately
2. System calculates next show time (current time + 5 minutes)
3. Snooze count increments
4. Application continues running in background
5. After 5 minutes, popup appears automatically
6. No manual intervention needed!

## Weekly Reset

Timesheet notifications reset every Monday at 9:00 AM:
- Even if marked as "Completed" last week
- Snooze count resets to 0
- Fresh notification cycle begins

## Troubleshooting

### Application Not Showing Popup After Snooze

**Check:**
1. Is the application still running? (Check terminal)
2. Is `run_continuously` set to `true` in config.json?
3. Check the monitoring status output for countdown timer

### Application Exits After Popup

**Solution:**
- Set `"run_continuously": true` in `config.json`
- Restart the application

### Want to Test Without Waiting

**Option 1:** Change snooze duration
```json
"snooze_duration_minutes": 1  // Snooze for 1 minute instead of 5
```

**Option 2:** Change check interval
```json
"check_interval_seconds": 10  // Check every 10 seconds instead of 60
```

### Graceful Shutdown Not Working

- Press **Ctrl+C** (not Ctrl+Z)
- Wait a moment for cleanup to complete
- Check terminal for shutdown message

## One-Time Execution Mode

For testing or debugging, you can run in one-time mode:

1. Set `"run_continuously": false` in config.json
2. Run the application
3. It will check once and exit

This is useful for:
- Testing popup UI
- Debugging notification logic
- Quick state checks

## Logs and History

### Response Log
All user actions are logged to: `notification_demo/responses.log`

Example:
```
[2026-05-18T22:36:49.665974] User: Venkatesh | Type: timesheet | Action: Remind Later
[2026-05-18T22:41:52.123456] User: Venkatesh | Type: timesheet | Action: Completed
```

### Database State
Notification states are stored in: `notification_demo/notifications.db`

View current state:
```python
import sqlite3
conn = sqlite3.connect('notification_demo/notifications.db')
cursor = conn.cursor()
cursor.execute("SELECT * FROM notification_states")
print(cursor.fetchall())
```

## Best Practices

1. **Keep Application Running**
   - Start application at system login
   - Run in background terminal
   - Don't close the terminal window

2. **Monitor the Logs**
   - Check `responses.log` for action history
   - Review monitoring status output
   - Verify snooze countdowns

3. **Adjust Settings**
   - Tune `check_interval_seconds` based on needs
   - Adjust `snooze_duration_minutes` for your workflow
   - Enable/disable training notifications as needed

4. **Graceful Shutdown**
   - Always use Ctrl+C to stop
   - Wait for cleanup to complete
   - Check final state in output

## Advanced Usage

### Running as Background Service

For production deployment, consider:
- Windows Task Scheduler (run at startup)
- Windows Service wrapper (NSSM)
- Startup folder shortcut

### Multiple Users

Each user should:
- Have their own config.json with their username
- Run their own instance of the application
- Have separate database files

### Integration with Outlook

The training notification feature can be extended to:
- Connect to Outlook API
- Parse real training emails
- Extract training details
- Show training-specific popups

## Support

For issues or questions:
1. Check this guide
2. Review `CONTINUOUS_MONITORING_SOLUTION.md` for technical details
3. Check application logs and terminal output
4. Verify configuration settings

---

**Version:** Phase 7 - Continuous Monitoring  
**Last Updated:** 2026-05-18  
**Author:** Bob (AI Assistant)
