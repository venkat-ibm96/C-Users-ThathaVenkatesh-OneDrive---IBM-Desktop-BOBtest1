"""
Test script to demonstrate training notification popup.
This script directly tests the training popup functionality.
"""

import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.dirname(__file__))

from notification_demo import NotificationDemo

def test_training_popup():
    """Test the training notification popup."""
    print("\n" + "=" * 70)
    print("TRAINING POPUP TEST")
    print("=" * 70)
    print("[INFO] Initializing notification demo system...")

    # Initialize the demo system
    demo = NotificationDemo()

    print("\n[INFO] Testing training notification popup...")
    print("[INFO] This will show a modal popup for a training notification")
    print("=" * 70 + "\n")

    input("Press Enter to show the training popup...")

    # Create sample training info
    training_info = {
        'subject': 'URGENT: Cybersecurity Awareness Training - Deadline May 31',
        'from': 'training@ibm.com',
        'received': '2026-05-15T10:30:00Z',
        'body': 'Dear Employee,\n\nThis is a mandatory reminder...',
        'training_name': 'Cybersecurity Awareness Training',
        'deadline': 'May 31, 2026'
    }

    # Show the training popup
    demo.show_training_popup(training_info)

    print("\n[OK] Training popup test completed!")
    print("=" * 70 + "\n")

if __name__ == "__main__":
    try:
        test_training_popup()
    except KeyboardInterrupt:
        print("\n\n[INFO] Test interrupted by user")
    except Exception as e:
        print(f"\n[ERROR] Test failed: {e}")
        import traceback
        traceback.print_exc()

# Made with Bob
