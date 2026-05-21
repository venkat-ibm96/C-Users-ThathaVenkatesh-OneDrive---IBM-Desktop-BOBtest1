"""
Test script to demonstrate modal popup behavior.
This script shows how the popup blocks all other operations until the user responds.
"""

import tkinter as tk
from tkinter import font

def create_modal_popup():
    """Create a modal popup that blocks all other operations."""

    # Create main window
    root = tk.Tk()
    root.title("Modal Popup Test")

    # Set window size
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

    # Disable close button (X) - user must respond via buttons
    root.protocol("WM_DELETE_WINDOW", lambda: None)

    # Make window modal - blocks interaction with other windows
    # Use after() to delay grab_set() to avoid conflicts with other windows
    def set_grab():
        try:
            root.grab_set()
            print("[INFO] Popup is now MODAL - you cannot interact with other windows")
        except Exception as e:
            print(f"[WARNING] Could not set grab (another window may have it): {e}")
            # Try again after a short delay
            root.after(100, set_grab)

    # Delay grab_set() to allow window to fully initialize
    root.after(50, set_grab)

    print("=" * 70)
    print("MODAL POPUP DEMONSTRATION")
    print("=" * 70)
    print("[INFO] The close button (X) is disabled")
    print("[INFO] You MUST click one of the buttons to continue")
    print("=" * 70)

    # Create title label
    title_font = font.Font(family="Arial", size=16, weight="bold")
    title_label = tk.Label(
        root,
        text="⚠️ MODAL POPUP TEST ⚠️",
        font=title_font,
        pady=20
    )
    title_label.pack()

    # Create message label
    message_font = font.Font(family="Arial", size=12)
    message_label = tk.Label(
        root,
        text="This popup is MODAL. You cannot interact with any other window\n"
             "or close this popup until you click one of the buttons below.\n\n"
             "Try clicking outside this window or pressing the X button - it won't work!",
        font=message_font,
        wraplength=550,
        justify="center",
        pady=10
    )
    message_label.pack()

    # Create button frame
    button_frame = tk.Frame(root)
    button_frame.pack(pady=20)

    button_font = font.Font(family="Arial", size=10, weight="bold")

    def on_button_click(button_name):
        """Handle button click."""
        print(f"\n[USER ACTION] Clicked: {button_name}")
        print("[OK] Popup closed - you can now interact with other windows")
        print("=" * 70)
        root.destroy()

    # Create three buttons
    button1 = tk.Button(
        button_frame,
        text="Option 1",
        width=15,
        height=2,
        bg="#4CAF50",  # Green
        fg="white",
        font=button_font,
        command=lambda: on_button_click("Option 1"),
        cursor="hand2"
    )
    button1.grid(row=0, column=0, padx=10, pady=5)

    button2 = tk.Button(
        button_frame,
        text="Option 2",
        width=15,
        height=2,
        bg="#FF9800",  # Orange
        fg="white",
        font=button_font,
        command=lambda: on_button_click("Option 2"),
        cursor="hand2"
    )
    button2.grid(row=0, column=1, padx=10, pady=5)

    button3 = tk.Button(
        button_frame,
        text="Option 3",
        width=15,
        height=2,
        bg="#2196F3",  # Blue
        fg="white",
        font=button_font,
        command=lambda: on_button_click("Option 3"),
        cursor="hand2"
    )
    button3.grid(row=0, column=2, padx=10, pady=5)

    # Start the Tkinter event loop
    root.mainloop()

if __name__ == "__main__":
    print("\n" + "=" * 70)
    print("STARTING MODAL POPUP TEST")
    print("=" * 70)
    print("[INFO] A modal popup will appear")
    print("[INFO] You will NOT be able to:")
    print("       - Click outside the popup")
    print("       - Switch to other windows")
    print("       - Close the popup with the X button")
    print("[INFO] You MUST click one of the three buttons to continue")
    print("=" * 70 + "\n")

    input("Press Enter to show the modal popup...")

    create_modal_popup()

    print("\n[OK] Test completed successfully!")

# Made with Bob
