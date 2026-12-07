import tkinter as tk


class LoginApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Login Form")
        self.root.geometry("500x350")
        self.root.resizable(False, False)

        # Title
        tk.Label(
            root,
            text="Login Form",
            font=("Arial", 20, "bold")
        ).pack(pady=20)

        # Username
        tk.Label(
            root,
            text="Username:",
            font=("Arial", 12)
        ).pack()

        self.username_entry = tk.Entry(
            root,
            width=35,
            font=("Arial", 12)
        )
        self.username_entry.pack(pady=5)

        # Password
        tk.Label(
            root,
            text="Password:",
            font=("Arial", 12)
        ).pack()

        self.password_entry = tk.Entry(
            root,
            width=35,
            show="*",
            font=("Arial", 12)
        )
        self.password_entry.pack(pady=5)

        # Login button
        self.login_button = tk.Button(
            root,
            text="Login",
            width=15,
            command=self.login
        )
        self.login_button.pack(pady=15)

        # Status label
        self.status_label = tk.Label(
            root,
            text="Enter your username and password.",
            font=("Arial", 11),
            fg="blue"
        )
        self.status_label.pack(pady=10)

        # Focus events
        self.username_entry.bind(
            "<FocusIn>",
            self.focus_in
        )

        self.username_entry.bind(
            "<FocusOut>",
            self.focus_out
        )

        self.password_entry.bind(
            "<FocusIn>",
            self.focus_in
        )

        self.password_entry.bind(
            "<FocusOut>",
            self.focus_out
        )

        # Press Enter → same login handler as button
        self.username_entry.bind(
            "<Return>",
            self.login
        )

        self.password_entry.bind(
            "<Return>",
            self.login
        )

        # Escape → clear form
        self.root.bind(
            "<Escape>",
            self.clear_form
        )

        # Put cursor in username field initially
        self.username_entry.focus()

    # FocusIn / FocusOut handler
    def focus_in(self, event):
        if event.widget == self.username_entry:
            self.status_label.config(
                text="Username field is active.",
                fg="blue"
            )
        elif event.widget == self.password_entry:
            self.status_label.config(
                text="Password field is active.",
                fg="blue"
            )

    def focus_out(self, event):
        if event.widget == self.username_entry:
            self.status_label.config(
                text="Username field is no longer active.",
                fg="gray"
            )
        elif event.widget == self.password_entry:
            self.status_label.config(
                text="Password field is no longer active.",
                fg="gray"
            )

    # Validation helper function
    def validate(self, username, password):
        if not username:
            return False, "Username cannot be empty."

        if not password:
            return False, "Password cannot be empty."

        if len(username) < 3:
            return False, "Username must contain at least 3 characters."

        if len(password) < 6:
            return False, "Password must contain at least 6 characters."

        return True, "Validation successful."

    # Login handler
    def login(self, event=None):
        username = self.username_entry.get().strip()
        password = self.password_entry.get()

        # Validate input
        valid, message = self.validate(username, password)

        if not valid:
            self.status_label.config(
                text=message,
                fg="red"
            )
            return

        # Example login check
        if username == "admin" and password == "123456":
            self.status_label.config(
                text="Login successful!",
                fg="green"
            )
        else:
            self.status_label.config(
                text="Invalid username or password.",
                fg="red"
            )

    # Clear helper function
    def clear_form(self, event=None):
        self.username_entry.delete(0, tk.END)
        self.password_entry.delete(0, tk.END)

        self.status_label.config(
            text="Form cleared.",
            fg="blue"
        )

        self.username_entry.focus()


# Create the main window
root = tk.Tk()

# Start application
app = LoginApp(root)

root.mainloop()