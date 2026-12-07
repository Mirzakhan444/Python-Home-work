import tkinter as tk


class RegistrationForm:
    def __init__(self, root):
        self.root = root
        self.root.title("Student Registration Form")
        self.root.geometry("600x500")
        self.root.minsize(500, 400)

        # ================= HEADER FRAME =================
        self.header_frame = tk.Frame(
            root,
            bg="darkblue"
        )
        self.header_frame.pack(
            fill="x",
            padx=10,
            pady=10
        )

        # Title
        self.title_label = tk.Label(
            self.header_frame,
            text="Student Registration Form",
            bg="darkblue",
            fg="white",
            font=("Arial", 20, "bold")
        )
        self.title_label.pack(pady=15)

        # ================= FORM FRAME =================
        self.form_frame = tk.Frame(root)
        self.form_frame.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=10
        )

        # Make second column responsive
        self.form_frame.grid_columnconfigure(1, weight=1)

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

        # Phone
        tk.Label(
            self.form_frame,
            text="Phone:"
        ).grid(
            row=3,
            column=0,
            sticky="w",
            padx=10,
            pady=8
        )

        self.phone_entry = tk.Entry(self.form_frame)
        self.phone_entry.grid(
            row=3,
            column=1,
            sticky="ew",
            padx=10,
            pady=8
        )

        # Address label
        tk.Label(
            self.form_frame,
            text="Address:"
        ).grid(
            row=4,
            column=0,
            sticky="nw",
            padx=10,
            pady=8
        )

        # Multi-line Text widget
        self.address_text = tk.Text(
            self.form_frame,
            height=5,
            width=30
        )
        self.address_text.grid(
            row=4,
            column=1,
            sticky="ew",
            padx=10,
            pady=8
        )

        # ================= ACTION FRAME =================
        self.action_frame = tk.Frame(root)
        self.action_frame.pack(
            fill="x",
            padx=20,
            pady=10
        )

        # Save button
        self.save_button = tk.Button(
            self.action_frame,
            text="Save",
            width=12,
            command=self.save_data
        )
        self.save_button.pack(
            side="left",
            padx=5
        )

        # Clear button
        self.clear_button = tk.Button(
            self.action_frame,
            text="Clear",
            width=12,
            command=self.clear_data
        )
        self.clear_button.pack(
            side="left",
            padx=5
        )

        # Status message
        self.status_label = tk.Label(
            self.action_frame,
            text="Ready",
            fg="gray"
        )
        self.status_label.pack(
            side="right",
            padx=10
        )

    # ================= SAVE FUNCTION =================
    def save_data(self):
        full_name = self.full_name_entry.get()
        student_id = self.student_id_entry.get()
        email = self.email_entry.get()
        phone = self.phone_entry.get()
        address = self.address_text.get("1.0", tk.END).strip()

        # Print information to console
        print("===== Student Information =====")
        print("Full Name:", full_name)
        print("Student ID:", student_id)
        print("Email:", email)
        print("Phone:", phone)
        print("Address:", address)
        print("===============================")

        # Show status message
        self.status_label.config(
            text="Information saved successfully!",
            fg="green"
        )

    # ================= CLEAR FUNCTION =================
    def clear_data(self):
        self.full_name_entry.delete(0, tk.END)
        self.student_id_entry.delete(0, tk.END)
        self.email_entry.delete(0, tk.END)
        self.phone_entry.delete(0, tk.END)
        self.address_text.delete("1.0", tk.END)

        # Update status
        self.status_label.config(
            text="Form cleared.",
            fg="blue"
        )


# ================= MAIN PROGRAM =================

root = tk.Tk()

app = RegistrationForm(root)

root.mainloop()