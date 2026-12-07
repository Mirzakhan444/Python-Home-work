import tkinter as tk
from tkinter import messagebox


class StudentForm:
    def __init__(self, root):
        self.root = root
        self.root.title("Student Registration Form")
        self.root.geometry("550x500")
        self.root.resizable(False, False)

        # Track whether data has been changed
        self.modified = False

        # -----------------------------
        # Title
        # -----------------------------
        tk.Label(
            root,
            text="Student Registration Form",
            font=("Arial", 20, "bold")
        ).pack(pady=15)

        # -----------------------------
        # Form Frame
        # -----------------------------
        form_frame = tk.Frame(root)
        form_frame.pack(pady=10)

        # Student Name
        tk.Label(
            form_frame,
            text="Student Name:",
            font=("Arial", 12)
        ).grid(row=0, column=0, padx=10, pady=10, sticky="e")

        self.name_entry = tk.Entry(
            form_frame,
            width=30,
            font=("Arial", 12)
        )
        self.name_entry.grid(row=0, column=1, padx=10, pady=10)

        # Student ID
        tk.Label(
            form_frame,
            text="Student ID:",
            font=("Arial", 12)
        ).grid(row=1, column=0, padx=10, pady=10, sticky="e")

        self.id_entry = tk.Entry(
            form_frame,
            width=30,
            font=("Arial", 12)
        )
        self.id_entry.grid(row=1, column=1, padx=10, pady=10)

        # Email
        tk.Label(
            form_frame,
            text="Email:",
            font=("Arial", 12)
        ).grid(row=2, column=0, padx=10, pady=10, sticky="e")

        self.email_entry = tk.Entry(
            form_frame,
            width=30,
            font=("Arial", 12)
        )
        self.email_entry.grid(row=2, column=1, padx=10, pady=10)

        # Course
        tk.Label(
            form_frame,
            text="Course:",
            font=("Arial", 12)
        ).grid(row=3, column=0, padx=10, pady=10, sticky="e")

        self.course_entry = tk.Entry(
            form_frame,
            width=30,
            font=("Arial", 12)
        )
        self.course_entry.grid(row=3, column=1, padx=10, pady=10)

        # -----------------------------
        # Status Label
        # -----------------------------
        self.status_label = tk.Label(
            root,
            text="Fill in all required fields.",
            font=("Arial", 11),
            fg="blue"
        )
        self.status_label.pack(pady=10)

        # -----------------------------
        # Buttons
        # -----------------------------
        button_frame = tk.Frame(root)
        button_frame.pack(pady=10)

        tk.Button(
            button_frame,
            text="Save",
            width=12,
            command=self.save
        ).grid(row=0, column=0, padx=5)

        tk.Button(
            button_frame,
            text="Clear",
            width=12,
            command=self.clear_form
        ).grid(row=0, column=1, padx=5)

        tk.Button(
            button_frame,
            text="Exit",
            width=12,
            command=self.close_window
        ).grid(row=0, column=2, padx=5)

        # -----------------------------
        # Bindings
        # -----------------------------

        # FocusOut validation
        self.name_entry.bind(
            "<FocusOut>",
            self.validate_name
        )

        self.id_entry.bind(
            "<FocusOut>",
            self.validate_student_id
        )

        self.email_entry.bind(
            "<FocusOut>",
            self.validate_email
        )

        self.course_entry.bind(
            "<FocusOut>",
            self.validate_course
        )

        # Enter moves between fields / submits
        self.name_entry.bind(
            "<Return>",
            lambda event: self.move_to(self.id_entry)
        )

        self.id_entry.bind(
            "<Return>",
            lambda event: self.move_to(self.email_entry)
        )

        self.email_entry.bind(
            "<Return>",
            lambda event: self.move_to(self.course_entry)
        )

        self.course_entry.bind(
            "<Return>",
            self.save
        )

        # Ctrl + S → Save
        self.root.bind(
            "<Control-s>",
            self.save
        )

        # Escape → Clear
        self.root.bind(
            "<Escape>",
            self.clear_form
        )

        # Track changes
        for entry in (
            self.name_entry,
            self.id_entry,
            self.email_entry,
            self.course_entry
        ):
            entry.bind("<KeyRelease>", self.mark_modified)

        # Window close protocol
        self.root.protocol(
            "WM_DELETE_WINDOW",
            self.close_window
        )

        # Initial focus
        self.name_entry.focus()

    # =====================================================
    # SHORT EVENT HANDLERS
    # =====================================================

    def mark_modified(self, event=None):
        self.modified = True

    def validate_name(self, event=None):
        self.validate_required(
            self.name_entry,
            "Student name"
        )

    def validate_student_id(self, event=None):
        self.validate_required(
            self.id_entry,
            "Student ID"
        )

    def validate_email(self, event=None):
        self.validate_required(
            self.email_entry,
            "Email"
        )

    def validate_course(self, event=None):
        self.validate_required(
            self.course_entry,
            "Course"
        )

    # =====================================================
    # HELPER FUNCTIONS
    # =====================================================

    def validate_required(self, entry, field_name):
        """Check whether a required field is empty."""

        value = entry.get().strip()

        if not value:
            self.status_label.config(
                text=f"{field_name} is required.",
                fg="red"
            )
            entry.focus()
            return False

        self.status_label.config(
            text=f"{field_name} is valid.",
            fg="green"
        )

        return True

    def validate_form(self):
        """Validate the complete form."""

        name = self.name_entry.get().strip()
        student_id = self.id_entry.get().strip()
        email = self.email_entry.get().strip()
        course = self.course_entry.get().strip()

        if not name:
            return False, "Student name is required."

        if not student_id:
            return False, "Student ID is required."

        if not email:
            return False, "Email is required."

        if not course:
            return False, "Course is required."

        return True, "Validation successful."

    def get_form_data(self):
        """Collect form data."""

        return {
            "name": self.name_entry.get().strip(),
            "student_id": self.id_entry.get().strip(),
            "email": self.email_entry.get().strip(),
            "course": self.course_entry.get().strip()
        }

    def save_data(self, data):
        """Business logic for saving student data."""

        # Replace this with database/file saving if required.
        print("Saving:", data)

    def show_temporary_success(self, message):
        """Show success message and remove it after 3 seconds."""

        self.status_label.config(
            text=message,
            fg="green"
        )

        # Clear the temporary message after 3 seconds
        self.root.after(
            3000,
            self.clear_status
        )

    def clear_status(self):
        self.status_label.config(
            text=""
        )

    def move_to(self, widget):
        """Move keyboard focus to another widget."""

        widget.focus()

    # =====================================================
    # MAIN ACTIONS
    # =====================================================

    def save(self, event=None):
        """Save the student form."""

        valid, message = self.validate_form()

        if not valid:
            self.status_label.config(
                text=message,
                fg="red"
            )
            return "break"

        data = self.get_form_data()

        self.save_data(data)

        self.modified = False

        self.show_temporary_success(
            "Student information saved successfully!"
        )

        return "break"

    def clear_form(self, event=None):
        """Clear all form fields."""

        self.name_entry.delete(0, tk.END)
        self.id_entry.delete(0, tk.END)
        self.email_entry.delete(0, tk.END)
        self.course_entry.delete(0, tk.END)

        self.modified = False

        self.status_label.config(
            text="Form cleared.",
            fg="blue"
        )

        self.name_entry.focus()

        return "break"

    # =====================================================
    # WINDOW CLOSE
    # =====================================================

    def close_window(self):
        """Handle window closing."""

        if self.modified:
            answer = messagebox.askyesnocancel(
                "Unsaved Changes",
                "You have unsaved changes.\n"
                "Do you want to save before exiting?"
            )

            if answer is None:
                return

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
# START APPLICATION
# =========================================================

root = tk.Tk()
app = StudentForm(root)
root.mainloop()