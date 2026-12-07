import tkinter as tk
from tkinter import messagebox


class Application:
    def __init__(self, root):
        self.root = root
        self.root.title("My Application")
        self.root.geometry("500x300")

        self.unsaved_changes = False

        # Application preferences
        self.theme = "light"

        # Example text area
        self.text_area = tk.Text(root)
        self.text_area.pack(expand=True, fill="both")

        self.text_area.bind("<<Modified>>", self.on_modified)

        # Clear exit path
        exit_button = tk.Button(
            root,
            text="Exit",
            command=self.exit_application
        )
        exit_button.pack(pady=10)

        # Handle window close button
        self.root.protocol("WM_DELETE_WINDOW", self.exit_application)

    def on_modified(self, event=None):
        """Track whether the user has changed the content."""
        if self.text_area.edit_modified():
            self.unsaved_changes = True
            self.text_area.edit_modified(False)

    def save_work(self):
        """Save the user's work."""
        content = self.text_area.get("1.0", tk.END)

        # Replace this with actual file/database saving.
        with open("saved_work.txt", "w", encoding="utf-8") as file:
            file.write(content)

        self.unsaved_changes = False
        messagebox.showinfo("Saved", "Your work has been saved.")

    def store_preferences(self):
        """Store application preferences."""
        preferences = f"theme={self.theme}\n"

        with open("preferences.txt", "w", encoding="utf-8") as file:
            file.write(preferences)

    def release_resources(self):
        """Release application resources."""
        # Close files, database connections, network connections, etc.
        print("Application resources released.")

    def exit_application(self):
        """Safely close the application."""

        # Ask user about unsaved work
        if self.unsaved_changes:
            answer = messagebox.askyesnocancel(
                "Unsaved Work",
                "You have unsaved work. Do you want to save it?"
            )

            # Cancel exit
            if answer is None:
                return

            # Save before exiting
            if answer:
                self.save_work()

        # Store preferences
        self.store_preferences()

        # Release resources
        self.release_resources()

        # Close application
        self.root.destroy()


# Start application
root = tk.Tk()
app = Application(root)
root.mainloop()