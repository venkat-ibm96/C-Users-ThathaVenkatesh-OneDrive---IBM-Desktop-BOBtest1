# Training Popup Actions Implementation

## Overview
This document describes the implementation of the training popup actions as per the requirements.

## Implemented Actions

### 1. ✓ Completed Button
- **Behavior**: Marks the training as done and won't show again for the current week
- **Implementation**: 
  - Calls `handle_response(training_id, 'Completed', training_info)`
  - Updates state to `COMPLETED_FOR_WEEK`
  - Next reminder will be shown next Monday at 9:00 AM
- **Button Style**: Green background (#4CAF50)

### 2. ⏰ Remind Me Later Button
- **Behavior**: Snoozes the notification for 30 minutes (configurable)
- **Implementation**:
  - Calls `handle_response(training_id, 'Remind Later', training_info)`
  - Updates state to `SNOOZED`
  - Snooze duration is configurable via `config.json` (`snooze_duration_minutes`)
- **Button Style**: Orange background (#FF9800)

### 3. 🌐 Open Link Button
- **Behavior**: Opens yourlearning portal, then asks "Did you complete it?"
- **Implementation**:
  - Opens `https://yourlearning.ibm.com` in the default browser
  - Waits for configured delay (default: 30 seconds)
  - Shows a completion check popup with two options:
    - **Yes**: Marks as completed (same as Completed button)
    - **No**: Keeps as pending, will remind again
- **Button Style**: Blue background (#2196F3)

## Code Changes

### 1. Updated `show_training_popup` Method (Lines 673-692)
Modified the "Open Portal" button handler to:
- Change action from 'Open Portal' to 'Open Link' for consistency
- Add delay after opening the browser
- Call the new `show_training_completion_check` method

```python
def on_open_portal():
    """Handle Open Training Portal button click."""
    print("\n[USER ACTION] Clicked: Open Training Portal")
    self.handle_response(training_id, 'Open Link', training_info)

    # Open browser with training portal
    training_url = "https://yourlearning.ibm.com"
    self._debug(f"[INFO] Opening browser: {training_url}")
    webbrowser.open(training_url)

    root.destroy()

    # Wait for configured delay, then show completion check
    delay_seconds = self.config['demo_settings']['completion_check_delay_seconds']
    self._debug(f"[INFO] Waiting {delay_seconds} seconds before showing completion check...")
    time.sleep(delay_seconds)

    # Show completion check popup for training
    self.show_training_completion_check(training_id, training_info)
```

### 2. New Method: `show_training_completion_check` (Lines 1239-1347)
Created a new method specifically for training completion checks:
- Similar to `show_completion_check` but customized for training
- Shows a modal popup asking "Did you complete the training?"
- Provides Yes/No buttons:
  - **Yes**: Calls `handle_response(training_id, 'Yes - Completed', training_info)`
  - **No**: Calls `handle_response(training_id, 'No - Not Completed', training_info)`

### 3. Existing `handle_response` Method (Lines 723-779)
Already handles all required actions:
- **'Completed'** or **'Yes - Completed'**: Updates state to `COMPLETED_FOR_WEEK`
- **'Remind Later'**: Updates state to `SNOOZED`
- **'Open Link'**: Logs action, waits for completion check response
- **'No - Not Completed'**: Updates state to `PENDING`

## Configuration

The following settings in `config.json` control the behavior:

```json
{
  "demo_settings": {
    "snooze_duration_minutes": 0.5,
    "completion_check_delay_seconds": 30
  }
}
```

- `snooze_duration_minutes`: How long to snooze when "Remind Me Later" is clicked
- `completion_check_delay_seconds`: Delay before showing completion check after opening link

## User Flow

### Flow 1: Direct Completion
1. User sees training popup
2. User clicks "✓ Completed"
3. Training marked as completed
4. Won't show again until next week

### Flow 2: Snooze
1. User sees training popup
2. User clicks "⏰ Remind Me Later"
3. Popup closes
4. Will show again after configured snooze duration

### Flow 3: Open Link - Completed
1. User sees training popup
2. User clicks "🌐 Open Link"
3. Browser opens to yourlearning portal
4. After delay, completion check popup appears
5. User clicks "Yes"
6. Training marked as completed
7. Won't show again until next week

### Flow 4: Open Link - Not Completed
1. User sees training popup
2. User clicks "🌐 Open Link"
3. Browser opens to yourlearning portal
4. After delay, completion check popup appears
5. User clicks "No"
6. Training marked as pending
7. Will remind again based on schedule

## Testing

Run the test script to verify the implementation:

```bash
cd notification_demo
python test_training_popup.py
```

The test will:
1. Initialize the notification system
2. Show a sample training popup
3. Allow you to test all three buttons
4. Verify the completion check flow for "Open Link"

## Database State Management

The system tracks training state in the SQLite database:
- **PENDING**: Initial state, will show notification
- **SNOOZED**: Temporarily hidden, will show after snooze duration
- **COMPLETED_FOR_WEEK**: Completed, won't show until next week
- **SHOWN**: Currently displayed (transient state)

## Notes

- All popups are modal (block other windows)
- Close button (X) is disabled - user must respond via buttons
- All actions are logged to database and `responses.log`
- Training ID is generated from email subject for unique identification
- System supports multiple concurrent training notifications
