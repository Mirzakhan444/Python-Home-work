import tkinter as tk


def save():
    status.config(text="Saving")


def clear():
    name.delete(0, tk.END)
    student_id.delete(0, tk.END)
    email.delete(0, tk.END)
    phone.delete(0, tk.END)
    address.delete("1.0", tk.END)
    status.config(text="Cleared")


root = tk.Tk()
root.title("Profile Form")


# Name
tk.Label(root, text="Name").grid(row=0, column=0, padx=10, pady=5)
name = tk.Entry(root)
name.grid(row=0, column=1, padx=10, pady=5)


# Student ID
tk.Label(root, text="Student ID").grid(row=1, column=0, padx=10, pady=5)
student_id = tk.Entry(root)
student_id.grid(row=1, column=1, padx=10, pady=5)


# Email
tk.Label(root, text="Email").grid(row=2, column=0, padx=10, pady=5)
email = tk.Entry(root)
email.grid(row=2, column=1, padx=10, pady=5)


# Phone
tk.Label(root, text="Phone").grid(row=3, column=0, padx=10, pady=5)
phone = tk.Entry(root)
phone.grid(row=3, column=1, padx=10, pady=5)


# Address
tk.Label(root, text="Address").grid(row=4, column=0, padx=10, pady=5)
address = tk.Text(root, height=5, width=30)
address.grid(row=4, column=1, padx=10, pady=5)


# Buttons
tk.Button(root, text="Save", command=save).grid(
    row=5, column=0, padx=10, pady=10
)

tk.Button(root, text="Clear", command=clear).grid(
    row=5, column=1, padx=10, pady=10
)


# Status
status = tk.Label(root, text="Ready")
status.grid(row=6, column=0, columnspan=2, pady=5)


root.mainloop()