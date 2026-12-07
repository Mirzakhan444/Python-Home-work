import tkinter as tk
from tkinter import messagebox


class StudentRegistrationGUI:

    def __init__(self, root):
        self.root = root
        self.root.title("Student Registration System")
        self.root.geometry("650x600")
        self.root.resizable(False, False)

        # Track unsaved changes
        self.modified = False

        # =========================
        # TITLE
        # =========================
        title = tk.Label(
            root,
            text="Student Registration Form",
            font=("Arial", 22, "bold"),
            fg="darkblue"
        )
        title.pack(pady=15)

        # =========================
        # FORM FRAME
        # =========================
        form_frame = tk.Frame(root)
        form_frame.pack(pady=10)

        # Student Name
        tk.Label(
            form_frame,
            text="Student Name:",
            font=("Arial", 12)
        ).grid(row=0, column=0, padx=10, pady=8, sticky="e")

        self.name_entry = tk.Entry(
            form_frame,
            width=35,
            font=("Arial", 12)
        )
        self.name_entry.grid(row=0, column=1, padx=10, pady=8)

        # Student ID
        tk.Label(
            form_frame,
            text="Student ID:",
            font=("Arial", 12)
        ).grid(row=1, column=0, padx=10, pady=8, sticky="e")

        self.id_entry = tk.Entry(
            form_frame,
            width=35,
            font=("Arial", 12)
        )
        self.id_entry.grid(row=1, column=1, padx=10, pady=8)

        # Email
        tk.Label(
            form_frame,
            text="Email:",
            font=("Arial", 12)
        ).grid(row=2, column=0, padx=10, pady=8, sticky="e")

        self.email_entry = tk.Entry(
            form_frame,
            width=35,
            font=("Arial", 12)
        )
        self.email_entry.grid(row=2, column=1, padx=10, pady=8)

        # Phone
        tk.Label(
            form_frame,
            text="Phone:",
            font=("Arial", 12)
        ).grid(row=3, column=0, padx=10, pady=8, sticky="e")

        self.phone_entry = tk.Entry(
            form_frame,
            width=35,
            font=("Arial", 12)
        )
        self.phone_entry.grid(row=3, column=1, padx=10, pady=8)

        # =========================
        # TEXT CONTROL
        # =========================
        tk.Label(
            form_frame,
            text="Address:",
            font=("Arial", 12)
        ).grid(row=4, column=0, padx=10, pady=8, sticky="ne")

        self.address_text = tk.Text(
            form_frame,
            width=33,
            height=4,
            font=("Arial", 12)
        )
        self.address_text.grid(row=4, column=1, padx=10, pady=8)

        # =========================
        # STATUS LABEL
        # =========================
        self.status_label = tk.Label(
            root,
            text="Ready. Enter student information.",
            font=("Arial", 11),
            fg="blue"
        )
        self.status_label.pack(pady=10)

        # =========================
        # BUTTONS
        # =========================
        button_frame = tk.Frame(root)
        button_frame.pack(pady=10)

        self.save_button = tk.Button(
            button_frame,
            text="Save",
            width=12,
            command=self.save
        )
        self.save_button.grid(row=0, column=0, padx=8)

        self.clear_button = tk.Button(
            button_frame,
            text="Clear",
            width=12,
            command=self.clear_form
        )
        self.clear_button.grid(row=0, column=1, padx=8)

        self.exit_button = tk.Button(
            button_frame,
            text="Exit",
            width=12,
            command=self.close_window
        )
        self.exit_button.grid(row=0, column=2, padx=8)

        # =========================
        # KEYBOARD EVENTS
        # =========================

        # Enter = submit/save form
        self.root.bind("<Return>", self.save)

        # Escape = clear form
        self.root.bind("<Escape>", self.clear_form)

        # Ctrl + S = save
        self.root.bind("<Control-s>", self.save)

        # =========================
        # FOCUS EVENTS
        # =========================

        # FocusIn
        self.name_entry.bind(
            "<FocusIn>",
            self.name_focus_in
        )

        self.email_entry.bind(
            "<FocusIn>",
            self.email_focus_in
        )

        # FocusOut
        self.name_entry.bind(
            "<FocusOut>",
            self.name_focus_out
        )

        self.email_entry.bind(
            "<FocusOut>",
            self.email_focus_out
        )

        # =========================
        # MOUSE EVENT
        # =========================

        # Mouse enters Save button
        self.save_button.bind(
            "<Enter>",
            self.mouse_enter_save
        )

        self.save_button.bind(
            "<Leave>",
            self.mouse_leave_save
        )

        # =========================
        # TRACK CHANGES
        # =========================

        self.name_entry.bind(
            "<KeyRelease>",
            self.mark_modified
        )

        self.id_entry.bind(
            "<KeyRelease>",
            self.mark_modified
        )

        self.email_entry.bind(
            "<KeyRelease>",
            self.mark_modified
        )

        self.phone_entry.bind(
            "<KeyRelease>",
            self.mark_modified
        )

        self.address_text.bind(
            "<KeyRelease>",
            self.mark_modified
        )

        # =========================
        # WINDOW CLOSE PROTOCOL
        # =========================

        self.root.protocol(
            "WM_DELETE_WINDOW",
            self.close_window
        )

        # Initial focus
        self.name_entry.focus()

    # =====================================================
    # HELPER METHODS
    # =====================================================

    def mark_modified(self, event=None):
        """Mark the form as having unsaved changes."""
        self.modified = True

    def get_form_data(self):
        """Collect all information from the form."""

        return {
            "name": self.name_entry.get().strip(),
            "student_id": self.id_entry.get().strip(),
            "email": self.email_entry.get().strip(),
            "phone": self.phone_entry.get().strip(),
            "address": self.address_text.get(
                "1.0",
                tk.END
            ).strip()
        }

    def validate_form(self):
        """Validate required fields."""

        data = self.get_form_data()

        if not data["name"]:
            return False, "Student name is required."

        if not data["student_id"]:
            return False, "Student ID is required."

        if not data["email"]:
            return False, "Email is required."

        if not data["phone"]:
            return False, "Phone number is required."

        if not data["address"]:
            return False, "Address is required."

        return True, "Validation successful."

    def save_data(self, data):
        """
        Business logic for saving the student.
        This example displays the data.
        You could replace this with file/database code.
        """

        print("Student saved:")
        print(data)

    def show_status(self, message, color="blue"):
        """Display a status message temporarily."""

        self.status_label.config(
            text=message,
            fg=color
        )

        # Automatically reset message after 3 seconds
        self.root.after(
            3000,
            self.reset_status
        )

    def reset_status(self):
        """Reset the status message."""

        self.status_label.config(
            text="Ready.",
            fg="blue"
        )

    # =====================================================
    # SAVE HANDLER
    # =====================================================

    def save(self, event=None):
        """Save button / Enter / Ctrl+S handler."""

        valid, message = self.validate_form()

        if not valid:
            self.show_status(
                message,
                "red"
            )
            return "break"

        data = self.get_form_data()

        self.save_data(data)

        self.modified = False

        self.show_status(
            "Student registration saved successfully!",
            "green"
        )

        return "break"

    # =====================================================
    # CLEAR HANDLER
    # =====================================================

    def clear_form(self, event=None):
        """Clear all form controls."""

        self.name_entry.delete(0, tk.END)
        self.id_entry.delete(0, tk.END)
        self.email_entry.delete(0, tk.END)
        self.phone_entry.delete(0, tk.END)

        self.address_text.delete(
            "1.0",
            tk.END
        )

        self.modified = False

        self.show_status(
            "Form cleared.",
            "blue"
        )

        self.name_entry.focus()

        return "break"

    # =====================================================
    # FOCUS EVENTS
    # =====================================================

    def name_focus_in(self, event):
        self.status_label.config(
            text="Name field is active.",
            fg="blue"
        )

    def name_focus_out(self, event):
        if not self.name_entry.get().strip():
            self.status_label.config(
                text="Name is required.",
                fg="red"
            )

    def email_focus_in(self, event):
        self.status_label.config(
            text="Email field is active.",
            fg="blue"
        )

    def email_focus_out(self, event):
        if not self.email_entry.get().strip():
            self.status_label.config(
                text="Email is required.",
                fg="red"
            )

    # =====================================================
    # MOUSE EVENTS
    # =====================================================

    def mouse_enter_save(self, event):
        self.status_label.config(
            text="Click Save to register the student.",
            fg="green"
        )

    def mouse_leave_save(self, event):
        self.status_label.config(
            text="Ready.",
            fg="blue"
        )

    # =====================================================
    # EXIT HANDLER
    # =====================================================

    def close_window(self):
        """Handle the window close button."""

        if self.modified:

            answer = messagebox.askyesnocancel(
                "Unsaved Changes",
                "You have unsaved changes.\n"
                "Do you want to save before exiting?"
            )

            # Cancel
            if answer is None:
                return

            # Save before exit
            if answer:
                valid, message = self.validate_form()

                if not valid:
                    messagebox.showerror(
                        "Cannot Save",
                        message
                    )
                    return

                data = self.get_form_data()
                self.save_data(data)

        self.root.destroy()


# =========================================================
# START PROGRAM
# =========================================================

root = tk.Tk()

app = StudentRegistrationGUI(root)

root.mainloop()