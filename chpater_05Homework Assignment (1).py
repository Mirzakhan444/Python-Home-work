import tkinter as tk
from tkinter import messagebox


class PersonalInformationForm:
    def __init__(self, root):
        self.root = root
        self.root.title("Personal Information Form")
        self.root.geometry("600x450")
        self.root.minsize(500, 400)

        # ================= HEADER FRAME =================
        self.header_frame = tk.Frame(
            root,
            bg="darkblue",
            height=70
        )
        self.header_frame.pack(
            fill="x",
            padx=10,
            pady=10
        )

        self.header_label = tk.Label(
            self.header_frame,
            text="Personal Information Form",
            bg="darkblue",
            fg="white",
            font=("Arial", 20, "bold")
        )
        self.header_label.pack(pady=18)

        # ================= FORM FRAME =================
        self.form_frame = tk.Frame(root)
        self.form_frame.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=10
        )

        # Make the Entry column responsive
        self.form_frame.grid_columnconfigure(1, weight=1)

        # Create form fields
        self.create_form_fields()

        # ================= FOOTER FRAME =================
        self.footer_frame = tk.Frame(root)
        self.footer_frame.pack(
            fill="x",
            padx=20,
            pady=15
        )

        # Buttons
        self.save_button = tk.Button(
            self.footer_frame,
            text="Save",
            width=12,
            command=self.save_information
        )
        self.save_button.pack(
            side="left",
            padx=5
        )

        self.clear_button = tk.Button(
            self.footer_frame,
            text="Clear",
            width=12,
            command=self.clear_fields
        )
        self.clear_button.pack(
            side="left",
            padx=5
        )

        self.exit_button = tk.Button(
            self.footer_frame,
            text="Exit",
            width=12,
            command=self.exit_application
        )
        self.exit_button.pack(
            side="right",
            padx=5
        )

    # ================= CREATE FORM =================
    def create_form_fields(self):

        # Full Name
        tk.Label(
            self.form_frame,
            text="Full Name:"
        ).grid(
            row=0,
            column=0,
            sticky="w",
            padx=10,
            pady=8
        )

        self.full_name_entry = tk.Entry(self.form_frame)
        self.full_name_entry.grid(
            row=0,
            column=1,
            sticky="ew",
            padx=10,
            pady=8
        )

        # Student ID
        tk.Label(
            self.form_frame,
            text="Student ID:"
        ).grid(
            row=1,
            column=0,
            sticky="w",
            padx=10,
            pady=8
        )

        self.student_id_entry = tk.Entry(self.form_frame)
        self.student_id_entry.grid(
            row=1,
            column=1,
            sticky="ew",
            padx=10,
            pady=8
        )

        # Email
        tk.Label(
            self.form_frame,
            text="Email:"
        ).grid(
            row=2,
            column=0,
            sticky="w",
            padx=10,
            pady=8
        )

        self.email_entry = tk.Entry(self.form_frame)
        self.email_entry.grid(
            row=2,
            column=1,
            sticky="ew",
            padx=10,
            pady=8
        )

        # Department
        tk.Label(
            self.form_frame,
            text="Department:"
        ).grid(
            row=3,
            column=0,
            sticky="w",
            padx=10,
            pady=8
        )

        self.department_entry = tk.Entry(self.form_frame)
        self.department_entry.grid(
            row=3,
            column=1,
            sticky="ew",
            padx=10,
            pady=8
        )

        # Semester
        tk.Label(
            self.form_frame,
            text="Semester:"
        ).grid(
            row=4,
            column=0,
            sticky="w",
            padx=10,
            pady=8
        )

        self.semester_entry = tk.Entry(self.form_frame)
        self.semester_entry.grid(
            row=4,
            column=1,
            sticky="ew",
            padx=10,
            pady=8
        )

        # Phone
        tk.Label(
            self.form_frame,
            text="Phone:"
        ).grid(
            row=5,
            column=0,
            sticky="w",
            padx=10,
            pady=8
        )

        self.phone_entry = tk.Entry(self.form_frame)
        self.phone_entry.grid(
            row=5,
            column=1,
            sticky="ew",
            padx=10,
            pady=8
        )

    # ================= SAVE FUNCTION =================
    def save_information(self):

        full_name = self.full_name_entry.get()
        student_id = self.student_id_entry.get()
        email = self.email_entry.get()
        department = self.department_entry.get()
        semester = self.semester_entry.get()
        phone = self.phone_entry.get()

        # Print information to console
        print("\n===== Personal Information =====")
        print("Full Name:", full_name)
        print("Student ID:", student_id)
        print("Email:", email)
        print("Department:", department)
        print("Semester:", semester)
        print("Phone:", phone)
        print("================================")

        # Display information in a message box
        information = (
            f"Full Name: {full_name}\n"
            f"Student ID: {student_id}\n"
            f"Email: {email}\n"
            f"Department: {department}\n"
            f"Semester: {semester}\n"
            f"Phone: {phone}"
        )

        messagebox.showinfo(
            "Saved Information",
            information
        )

    # ================= CLEAR FUNCTION =================
    def clear_fields(self):

        self.full_name_entry.delete(0, tk.END)
        self.student_id_entry.delete(0, tk.END)
        self.email_entry.delete(0, tk.END)
        self.department_entry.delete(0, tk.END)
        self.semester_entry.delete(0, tk.END)
        self.phone_entry.delete(0, tk.END)

    # ================= EXIT FUNCTION =================
    def exit_application(self):
        self.root.destroy()


# ================= MAIN PROGRAM =================

root = tk.Tk()

app = PersonalInformationForm(root)

root.mainloop()