# Continuous Monitoring Solution for Notification System

## Problem Identified

**Root Cause:** The notification system runs only once and exits after showing a popup. When you click "Remind Me Later", the snooze time is correctly saved to the database (next_show = current_time + 5 minutes), but there's no continuous process monitoring the database to show the popup again when the snooze period expires.

**Evidence:**
- Last "Remind Later" action: 2026-05-18T22:04:48 (10:04 PM IST)
- Expected next show: 2026-05-18T22:09:48 (10:09 PM IST)
- Current behavior: Script exits after popup interaction, no monitoring loop exists

## Solution Overview

Transform the notification system from a **one-time execution** model to a **continuous background monitoring** model that:
1. Runs continuously in the background
2. Checks every minute if notifications are due
3. Shows popups when snooze periods expire
4. Handles multiple notification types (timesheet, training)
5. Provides graceful shutdown capability

## Implementation Plan

### Phase 1: Add Continuous Monitoring Loop
**File:** [`notification_demo.py`](notification_demo/notification_demo.py)

#### Changes Required:

1. **Add monitoring configuration to config.json**
   - `check_interval_seconds`: How often to check for due notifications (default: 60)
   - `run_continuously`: Enable/disable continuous mode (default: true)

2. **Create new method: `run_continuous_monitoring()`**
   ```python
   def run_continuous_monitoring(self):
       """
       Continuously monitor for notifications that need to be shown.
       Checks every check_interval_seconds for due notifications.
       """
       - Display startup message with monitoring interval
       - Enter infinite loop with graceful shutdown handling
       - Each iteration:
         * Check if timesheet notification is due
         * Check if training notifications are due
         * Sleep for check_interval_seconds
         * Handle KeyboardInterrupt for graceful exit
   ```

3. **Modify `check_timesheet_notification()` method**
   - Remove login delay check (only needed on first run)
   - Keep all existing state checking logic
   - Return True/False based on whether notification should be shown NOW

4. **Update `run_demo()` method**
   - Add parameter: `continuous_mode=False`
   - If continuous_mode=True:
     * Skip login delay simulation
     * Call `run_continuous_monitoring()`
   - If continuous_mode=False:
     * Keep existing one-time execution behavior

5. **Update main execution block**
   ```python
   if __name__ == "__main__":
       demo = NotificationDemo()
       
       # Check if continuous mode is enabled
       continuous = demo.config['demo_settings'].get('run_continuously', False)
       
       if continuous:
           print("Starting in CONTINUOUS MONITORING mode...")
           demo.run_demo(continuous_mode=True)
       else:
           print("Starting in ONE-TIME EXECUTION mode...")
           demo.run_demo(continuous_mode=False)
   ```

### Phase 2: Enhanced Logging and Status Display

1. **Add status display method: `display_monitoring_status()`**
   - Show current time
   - Show next scheduled notifications
   - Show time until next check
   - Display snooze status for each notification type

2. **Enhance console output**
   - Clear, timestamped log messages
   - Visual indicators for different states
   - Countdown timer for next check

### Phase 3: Graceful Shutdown

1. **Add shutdown handler**
   - Catch KeyboardInterrupt (Ctrl+C)
   - Display shutdown message
   - Close database connections
   - Save final state

2. **Add cleanup method: `cleanup()`**
   - Close any open database connections
   - Log shutdown event
   - Display final statistics

## Configuration Changes

### Updated [`config.json`](notification_demo/config.json)

```json
{
  "demo_settings": {
    "username": "Venkatesh",
    "login_delay_minutes": 5,
    "snooze_duration_minutes": 5,
    "completion_check_delay_seconds": 30,
    "run_continuously": true,
    "check_interval_seconds": 60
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
    "email_check_interval_minutes": 15
  }
}
```

## Execution Flow Diagram

```mermaid
graph TD
    A[Start notification_demo.py] --> B{Check run_continuously config}
    B -->|True| C[Continuous Monitoring Mode]
    B -->|False| D[One-Time Execution Mode]
    
    C --> E[Display startup message]
    E --> F[Enter monitoring loop]
    F --> G[Check timesheet notification]
    G --> H{Should show?}
    H -->|Yes| I[Show timesheet popup]
    H -->|No| J[Check training notifications]
    I --> J
    J --> K{Should show?}
    K -->|Yes| L[Show training popup]
    K -->|No| M[Sleep for check_interval_seconds]
    L --> M
    M --> N{Ctrl+C pressed?}
    N -->|No| F
    N -->|Yes| O[Graceful shutdown]
    
    D --> P[Simulate login delay]
    P --> Q[Check and show timesheet]
    Q --> R[Check and show training]
    R --> S[Display summary and exit]
```

## Testing Scenarios

### Scenario 1: Remind Me Later - 5 Minute Snooze
1. Start continuous monitoring
2. Timesheet popup appears
3. Click "Remind Me Later"
4. Wait 5 minutes
5. **Expected:** Popup appears again automatically

### Scenario 2: Multiple Snoozes
1. Click "Remind Me Later" (1st time)
2. Wait 5 minutes, popup appears
3. Click "Remind Me Later" (2nd time)
4. Wait 5 minutes, popup appears
5. **Expected:** Snooze count increments, popup keeps appearing

### Scenario 3: Completion
1. Click "Remind Me Later"
2. Wait 5 minutes, popup appears
3. Click "Completed"
4. **Expected:** No more popups until next Monday 9:00 AM

### Scenario 4: Graceful Shutdown
1. System running in background
2. Press Ctrl+C
3. **Expected:** Clean shutdown with status message

## Benefits of This Approach

1. **User-Friendly:** Runs silently in background, shows popups when needed
2. **Reliable:** Continuous monitoring ensures no missed notifications
3. **Flexible:** Can switch between one-time and continuous modes
4. **Efficient:** Checks every minute (configurable), minimal resource usage
5. **Maintainable:** Clean separation between one-time and continuous logic

## Implementation Steps

1. Update [`config.json`](notification_demo/config.json) with new settings
2. Add `run_continuous_monitoring()` method to [`notification_demo.py`](notification_demo/notification_demo.py:716-784)
3. Modify `run_demo()` to support continuous mode
4. Add status display and logging enhancements
5. Implement graceful shutdown handling
6. Test all scenarios
7. Update documentation

## Files to Modify

- [`notification_demo/config.json`](notification_demo/config.json) - Add continuous monitoring settings
- [`notification_demo/notification_demo.py`](notification_demo/notification_demo.py) - Add continuous monitoring logic
- Create new file: `CONTINUOUS_MONITORING_GUIDE.md` - User guide for running in continuous mode

## Next Steps

Ready to implement? Switch to **Code mode** to make these changes to the notification system.
