import tkinter as tk


class KeyboardEventApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Keyboard Event Demo")
        self.root.geometry("600x400")

        # Label to display the last key pressed
        self.key_label = tk.Label(
            root,
            text="Last Key Pressed: None",
            font=("Arial", 16, "bold")
        )
        self.key_label.pack(pady=20)

        # Status label
        self.status_label = tk.Label(
            root,
            text="Status: Waiting for keyboard input...",
            font=("Arial", 12),
            fg="blue"
        )
        self.status_label.pack(pady=10)

        # Entry widget
        tk.Label(
            root,
            text="Type something in the Entry:",
            font=("Arial", 12)
        ).pack(pady=5)

        self.entry = tk.Entry(
            root,
            width=40,
            font=("Arial", 14)
        )
        self.entry.pack(pady=10)

        # Feedback for Entry
        self.entry_feedback = tk.Label(
            root,
            text="Entry has not received a key yet.",
            font=("Arial", 11),
            fg="purple"
        )
        self.entry_feedback.pack(pady=10)

        # Bind KeyPress to the root window
        self.root.bind("<KeyPress>", self.key_pressed)

        # Bind Escape
        self.root.bind("<Escape>", self.clear_display)

        # Bind Ctrl+S
        self.root.bind("<Control-s>", self.save_status)

        # Bind keyboard events specifically to Entry
        self.entry.bind("<KeyPress>", self.entry_key_pressed)

    # KeyPress event for the root window
    def key_pressed(self, event):
        self.key_label.config(
            text=f"Last Key Pressed: {event.keysym}"
        )

        self.status_label.config(
            text=f"KeySym: {event.keysym}    Character: {repr(event.char)}"
        )

    # Escape clears the display
    def clear_display(self, event=None):
        self.key_label.config(
            text="Last Key Pressed: None"
        )

        self.status_label.config(
            text="Display cleared."
        )

        self.entry_feedback.config(
            text="Entry has not received a key yet."
        )

    # Ctrl + S
    def save_status(self, event=None):
        self.status_label.config(
            text="Saved"
        )

    # Compare events when Entry has keyboard focus
    def entry_key_pressed(self, event):
        self.entry_feedback.config(
            text=(
                f"Entry Event → "
                f"KeySym: {event.keysym}, "
                f"Character: {repr(event.char)}"
            )
        )


# Create the main window
root = tk.Tk()

# Create application
app = KeyboardEventApp(root)

# Start the application
root.mainloop()