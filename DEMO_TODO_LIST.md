# Employee Notification System - Demo Implementation TODO List

**Project:** Employee Notification System Demo Version  
**Based on:** DEMO_SYSTEM_PLAN.md  
**Created:** 2026-05-18  
**Total Items:** 40

---

## 📋 Phase 1: Project Setup & Configuration (Items 1-5)

### 1. Create Project Directory Structure
- [ ] Create `notification_demo/` root folder
- [ ] Verify folder is ready for all project files
- [ ] Set up proper permissions for file creation

### 2. Create config.json - Demo Settings
- [ ] Add `demo_settings` section
- [ ] Set `username` to "demo_user"
- [ ] Set `login_delay_minutes` to 5
- [ ] Set `snooze_duration_minutes` to 5
- [ ] Set `completion_check_delay_seconds` to 30

### 3. Create config.json - Timesheet Notification
- [ ] Add `timesheet_notification` section
- [ ] Set `enabled` to true
- [ ] Add `title`: "Timesheet Submission Reminder"
- [ ] Add `message` with deadline information
- [ ] Add `link`: "https://time.ibm.com/week"
- [ ] Add `schedule` with day: "Monday" and time: "09:00"

### 4. Create config.json - Training Notification
- [ ] Add `training_notification` section
- [ ] Set `enabled` to true
- [ ] Set `check_emails` to true
- [ ] Set `email_check_interval_minutes` to 15

### 5. Create sample_emails.json
- [ ] Create `emails` array
- [ ] Add email 1: Cybersecurity Awareness training (id: 1, deadline: May 31)
- [ ] Add email 2: Leadership Skills training (id: 2, deadline: June 15)
- [ ] Include all required fields: id, subject, from, received, body

---

## 🗄️ Phase 2: Database Implementation (Items 6-7)

### 6. Implement notification_states Table
- [ ] Create table with `id` (PRIMARY KEY AUTOINCREMENT)
- [ ] Add `username` TEXT column
- [ ] Add `notification_type` TEXT column (training/timesheet)
- [ ] Add `current_state` TEXT column (PENDING/SNOOZED/COMPLETED)
- [ ] Add `last_shown` TIMESTAMP column
- [ ] Add `next_show` TIMESTAMP column
- [ ] Add `snooze_count` INTEGER column (DEFAULT 0)
- [ ] Add `completed_at` TIMESTAMP column
- [ ] Add `week_number` INTEGER column
- [ ] Add `data` TEXT column (for JSON extra data)
### 7. Implement responses Table
- [ ] Create table with `id` (PRIMARY KEY AUTOINCREMENT)
- [ ] Add `username` TEXT column
- [ ] Add `notification_type` TEXT column
- [ ] Add `action` TEXT column (Completed/Remind Later/Open Link/Yes/No)
- [ ] Add `timestamp` TIMESTAMP column

---

## ⚙️ Phase 3: Core Infrastructure (Items 8-12)

### 8. Implement Configuration Loading
- [ ] Create `load_config()` method
- [ ] Read and parse config.json file
- [ ] Add error handling for missing/invalid config
- [ ] Store config in instance variable

### 9. Implement Database Initialization
- [ ] Create `init_database()` method
- [ ] Connect to SQLite database (notifications.db)
- [ ] Create notification_states table if not exists
- [ ] Create responses table if not exists
- [ ] Commit changes and handle errors

### 10. Implement Login Delay Mechanism
- [ ] Create `wait_for_login_delay()` method
- [ ] Read delay_minutes from config
- [ ] Print waiting message to console
- [ ] Sleep for configured duration (minutes * 60 seconds)

### 11. Implement get_notification_state Method
- [ ] Query notification_states table by username and type
- [ ] Order by id DESC and limit to 1 (most recent)
- [ ] Return dictionary with all state fields
- [ ] Return None if no state exists

### 12. Implement update_state Method
- [ ] Accept notification_type and new_state parameters
- [ ] Calculate current week number
- [ ] Calculate next_show timestamp based on state:
  - SNOOZED: current time + snooze_duration_minutes
  - COMPLETED_FOR_WEEK: next Monday at 9:00 AM
- [ ] Insert new state record into database
- [ ] Commit changes and print confirmation

---

## 🎨 Phase 4: Timesheet Popup UI (Items 13-17)

### 13. Create Timesheet Popup Window
- [ ] Initialize Tkinter root window
- [ ] Set window title: "Timesheet Reminder"
- [ ] Set window size: 500x300 pixels
- [ ] Center window on screen
- [ ] Set window to always on top (`-topmost`)

### 14. Add Popup Labels
- [ ] Create title label with config title
- [ ] Style: Arial 16pt bold, 20px padding
- [ ] Create message label with config message
- [ ] Style: Arial 12pt, wraplength 450px, centered

### 15. Add "Completed" Button
- [ ] Create button with text "Completed"
- [ ] Size: 15 width, 2 height
- [ ] Colors: bg=#4CAF50 (green), fg=white
- [ ] Font: Arial 10pt bold
- [ ] Handler: call `handle_response('timesheet', 'Completed')` and close window

### 16. Add "Remind Me Later" Button
- [ ] Create button with text "Remind Me Later"
- [ ] Size: 15 width, 2 height
- [ ] Colors: bg=#FF9800 (orange), fg=white
- [ ] Font: Arial 10pt bold
- [ ] Handler: call `handle_response('timesheet', 'Remind Later')` and close window

### 17. Add "Open Link" Button
- [ ] Create button with text "Open Link"
- [ ] Size: 15 width, 2 height
- [ ] Colors: bg=#2196F3 (blue), fg=white
- [ ] Font: Arial 10pt bold
- [ ] Handler: call `handle_response('timesheet', 'Open Link')`, open browser, close window, show completion check

---

## ✅ Phase 5: Completion Check UI (Items 18-20) ✅ COMPLETED

### 18. Create Completion Check Popup Window ✅
- [x] Initialize Tkinter root window
- [x] Set window title: "Completion Check"
- [x] Set window size: 400x200 pixels
- [x] Center window on screen
- [x] Set window to always on top

### 19. Add Completion Check Question ✅
- [x] Create label with text: "Did you complete your timesheet submission?"
- [x] Style: Arial 12pt, wraplength 350px, 30px padding

### 20. Add Yes/No Buttons ✅
- [x] Create "Yes" button (10 width, 2 height, green bg)
- [x] Handler: call `handle_response('timesheet', 'Yes - Completed')` and close
- [x] Create "No" button (10 width, 2 height, red bg)
- [x] Handler: call `handle_response('timesheet', 'No - Not Completed')` and close

---

## 🔄 Phase 6: Business Logic (Items 21-25)

### 21. Implement handle_response Method
- [ ] Accept notification_type and action parameters
- [ ] Call `log_response()` to record action
- [ ] Update state based on action:
  - "Completed" or "Yes - Completed" → COMPLETED_FOR_WEEK
  - "Remind Later" → SNOOZED
  - "No - Not Completed" → PENDING
  - "Open Link" → no state change (handled by completion check)

### 22. Implement log_response Method
- [ ] Get current timestamp in ISO format
- [ ] Insert into responses table (username, type, action, timestamp)
- [ ] Append to responses.log file with formatted message
- [ ] Format: `[timestamp] User: username | Type: type | Action: action`
- [ ] Print confirmation to console

### 23. Implement check_timesheet_notification Logic
- [ ] Get current notification state
- [ ] If no state exists, return True (first time)
- [ ] If state is COMPLETED_FOR_WEEK:
  - Check if current week matches state week_number
  - Return False if same week (already completed)
  - Return True if new week
- [ ] If next_show exists:
  - Parse next_show timestamp
  - Return False if current time < next_show (still snoozed)
- [ ] Return True otherwise

### 24. Implement Weekly Reset Logic
- [ ] In `update_state()`, calculate current week number using `isocalendar()[1]`
- [ ] For COMPLETED_FOR_WEEK state:
  - Calculate days until next Monday
  - Set next_show to next Monday at 9:00 AM
- [ ] Store week_number in state record

### 25. Implement Notification Scheduling
- [ ] Check if timesheet notification is enabled in config
- [ ] Call `check_timesheet_notification()` to determine if should show
- [ ] Only show popup if check returns True
- [ ] Log decision to console

---

## 🚀 Phase 7: Main Demo Loop (Items 26-27)

### 26. Implement run_demo Method
- [ ] Print demo start banner with username and timestamp
- [ ] Call `wait_for_login_delay()` for 5-minute wait
- [ ] Check if timesheet notification should be shown
- [ ] If yes, call `show_timesheet_popup()`
- [ ] If no, print "Timesheet notification not due yet"
- [ ] Print demo complete banner

### 27. Add Main Entry Point
- [ ] Create `if __name__ == "__main__":` block
- [ ] Instantiate NotificationDemo class
- [ ] Call `demo.run_demo()`
- [ ] Add try-except for error handling

---

## 📚 Phase 8: Documentation (Items 28-31)

### 28. Create README.md - Introduction
- [ ] Add project title and description
- [ ] List demo objectives (5 items from plan)
- [ ] Add "Quick Setup" section with time estimate

### 29. Create README.md - Setup Instructions
- [ ] Step 1: Python installation (3.8+ requirement)
- [ ] Step 2: Create demo folder
- [ ] Step 3: Copy all files to folder
- [ ] Step 4: Run command `python notification_demo.py`

### 30. Create README.md - Demo Scenarios
- [ ] Scenario 1: Basic login notification (5-minute delay)
- [ ] Scenario 2: Timesheet workflow (Remind Later → Open Link → Completion Check)
- [ ] Scenario 3: State persistence (run twice, verify no duplicate)
- [ ] Include expected outcomes for each scenario

### 31. Create README.md - Configuration
- [ ] Document config.json structure
- [ ] Explain how to change timings for quick demo
- [ ] Add troubleshooting section (common issues)

---

## 🔧 Phase 9: Installation Script (Items 32-33)

### 32. Create install_demo.bat - Python Check
- [ ] Add `@echo off` header
- [ ] Check if Python is installed (`python --version`)
- [ ] If not found, print error and installation instructions
- [ ] If found, print Python version

### 33. Create install_demo.bat - File Setup
- [ ] Create notification_demo folder if not exists
- [ ] Copy all required files to folder
- [ ] Print success message with next steps
- [ ] Pause for user to read output

---

## 🧪 Phase 10: Testing (Items 34-38)

### 34. Test Scenario 1: Basic Login Notification
- [ ] Run script with default 5-minute delay
- [ ] Verify popup appears after delay
- [ ] Click "Completed" button
- [ ] Verify responses.log contains entry
- [ ] Verify database state is COMPLETED_FOR_WEEK

### 35. Test Scenario 2: Remind Later Workflow
- [ ] Run script and click "Remind Me Later"
- [ ] Wait 5 minutes
- [ ] Verify popup appears again
- [ ] Check database shows SNOOZED state with correct next_show

### 36. Test Scenario 3: Open Link Workflow
- [ ] Run script and click "Open Link"
- [ ] Verify browser opens to correct URL
- [ ] Wait 30 seconds
- [ ] Verify completion check popup appears
- [ ] Test both "Yes" and "No" responses

### 37. Test Scenario 4: State Persistence
- [ ] Complete notification (mark as completed)
- [ ] Run script again immediately
- [ ] Verify no popup appears (already completed this week)
- [ ] Check console message confirms notification not due

### 38. Test Scenario 5: Weekly Reset
- [ ] Set system date to next Monday
- [ ] Run script
- [ ] Verify popup appears (new week)
- [ ] Verify week_number in database is updated

---

## 📊 Phase 11: Validation (Items 39-40)

### 39. Verify Logging System
- [ ] Check responses.log file exists
- [ ] Verify all actions are logged with timestamps
- [ ] Verify log format matches specification
- [ ] Check database responses table matches log file
- [ ] Verify no duplicate entries

### 40. Verify Database Integrity
- [ ] Open notifications.db with DB Browser for SQLite
- [ ] Check notification_states table structure (10 columns)
- [ ] Check responses table structure (5 columns)
- [ ] Verify state transitions are correct
- [ ] Verify timestamps are in ISO format
- [ ] Check week_number calculations are accurate

---

## 🎯 Additional Enhancements (Optional)

### 41. Add Quick Demo Mode
- [ ] Add command-line argument `--quick-demo`
- [ ] Reduce login delay to 10 seconds
- [ ] Reduce snooze duration to 30 seconds
- [ ] Reduce completion check delay to 5 seconds

### 42. Add Training Email Notification
- [ ] Implement email parsing from sample_emails.json
- [ ] Create training notification popup
- [ ] Add training-specific state management
- [ ] Test training workflow separately

### 43. Create Demo Presentation Materials
- [ ] Create PowerPoint/PDF with demo flow
- [ ] Add screenshots of popups
- [ ] Include database schema diagram
- [ ] Add scalability discussion slides

### 44. Add Error Handling
- [ ] Handle missing config.json gracefully
- [ ] Handle database connection errors
- [ ] Handle file write permission errors
- [ ] Add logging for all errors

---

## 📈 Success Criteria

✅ **Demo is successful when:**
1. Script runs without errors on fresh Windows installation
2. All popups display correctly with proper styling
3. All three button workflows function as expected
4. State persists correctly across multiple runs
5. Weekly reset works on Monday morning
6. All responses are logged to both database and file
7. Setup takes less than 10 minutes
8. Demo can be completed in 10 minutes

---

## 📝 Notes

- **Total Estimated Time:** 8-12 hours for complete implementation
- **Core Features Only:** Items 1-27 (6-8 hours)
- **With Testing & Docs:** Items 1-40 (10-12 hours)
- **Priority Order:** Phase 1 → Phase 2 → Phase 3 → Phase 4 → Phase 5 → Phase 6 → Phase 7
- **Can Skip Initially:** Phase 8-11 (documentation and testing can be done after core demo works)

---

## 🔗 Related Files

- **Source Plan:** [`DEMO_SYSTEM_PLAN.md`](DEMO_SYSTEM_PLAN.md:1)
- **Main Script:** `notification_demo.py` (to be created)
- **Configuration:** `config.json` (to be created)
- **Email Data:** `sample_emails.json` (to be created)
- **Database:** `notifications.db` (auto-created)
- **Log File:** `responses.log` (auto-created)

---

**Last Updated:** 2026-05-18  
**Status:** Ready for Implementation  
**Next Step:** Begin Phase 1 - Project Setup & Configuration
