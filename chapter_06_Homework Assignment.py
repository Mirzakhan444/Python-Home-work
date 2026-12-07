import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk
import csv
import os


# ==========================================
# MAIN WINDOW
# ==========================================

root = tk.Tk()
root.title("Employee Registration")
root.geometry("700x700")
root.minsize(550, 600)

root.columnconfigure(0, weight=1)
root.rowconfigure(1, weight=1)


# ==========================================
# HEADER FRAME
# ==========================================

header_frame = tk.Frame(
    root,
    bg="#2c3e50",
    padx=20,
    pady=15
)

header_frame.grid(
    row=0,
    column=0,
    sticky="ew"
)

header_frame.columnconfigure(1, weight=1)


# ==========================================
# LOGO / IMAGE
# ==========================================

try:
    logo_image = Image.open(
        r"C:\Users\dell\Desktop\pic\profile.png.png"
    )

    logo_image = logo_image.resize((60, 60))

    logo_photo = ImageTk.PhotoImage(logo_image)

    logo_label = tk.Label(
        header_frame,
        image=logo_photo,
        bg="#2c3e50"
    )

    logo_label.grid(
        row=0,
        column=0,
        padx=10
    )

except Exception:
    logo_label = tk.Label(
        header_frame,
        text="EMP",
        font=("Arial", 16, "bold"),
        fg="white",
        bg="#2c3e50"
    )

    logo_label.grid(
        row=0,
        column=0,
        padx=10
    )


# ==========================================
# HEADER TITLE
# ==========================================

title_label = tk.Label(
    header_frame,
    text="Employee Registration",
    font=("Arial", 22, "bold"),
    fg="white",
    bg="#2c3e50"
)

title_label.grid(
    row=0,
    column=1,
    sticky="w",
    padx=10
)


# ==========================================
# FORM FRAME
# ==========================================

form_frame = tk.LabelFrame(
    root,
    text="Employee Information",
    font=("Arial", 12, "bold"),
    padx=25,
    pady=20
)

form_frame.grid(
    row=1,
    column=0,
    sticky="nsew",
    padx=30,
    pady=20
)

form_frame.columnconfigure(1, weight=1)
form_frame.rowconfigure(5, weight=1)


# ==========================================
# EMPLOYEE ID
# ==========================================

id_label = tk.Label(
    form_frame,
    text="Employee ID:",
    font=("Arial", 11)
)

id_label.grid(
    row=0,
    column=0,
    sticky="w",
    padx=10,
    pady=8
)

id_entry = tk.Entry(
    form_frame,
    font=("Arial", 11)
)

id_entry.grid(
    row=0,
    column=1,
    sticky="ew",
    padx=10,
    pady=8
)


# ==========================================
# NAME
# ==========================================

name_label = tk.Label(
    form_frame,
    text="Name:",
    font=("Arial", 11)
)

name_label.grid(
    row=1,
    column=0,
    sticky="w",
    padx=10,
    pady=8
)

name_entry = tk.Entry(
    form_frame,
    font=("Arial", 11)
)

name_entry.grid(
    row=1,
    column=1,
    sticky="ew",
    padx=10,
    pady=8
)


# ==========================================
# EMAIL
# ==========================================

email_label = tk.Label(
    form_frame,
    text="Email:",
    font=("Arial", 11)
)

email_label.grid(
    row=2,
    column=0,
    sticky="w",
    padx=10,
    pady=8
)

email_entry = tk.Entry(
    form_frame,
    font=("Arial", 11)
)

email_entry.grid(
    row=2,
    column=1,
    sticky="ew",
    padx=10,
    pady=8
)


# ==========================================
# PHONE
# ==========================================

phone_label = tk.Label(
    form_frame,
    text="Phone:",
    font=("Arial", 11)
)

phone_label.grid(
    row=3,
    column=0,
    sticky="w",
    padx=10,
    pady=8
)

phone_entry = tk.Entry(
    form_frame,
    font=("Arial", 11)
)

phone_entry.grid(
    row=3,
    column=1,
    sticky="ew",
    padx=10,
    pady=8
)


# ==========================================
# POSITION
# ==========================================

position_label = tk.Label(
    form_frame,
    text="Position:",
    font=("Arial", 11)
)

position_label.grid(
    row=4,
    column=0,
    sticky="w",
    padx=10,
    pady=8
)

position_entry = tk.Entry(
    form_frame,
    font=("Arial", 11)
)

position_entry.grid(
    row=4,
    column=1,
    sticky="ew",
    padx=10,
    pady=8
)


# ==========================================
# ADDRESS
# ==========================================

address_label = tk.Label(
    form_frame,
    text="Address:",
    font=("Arial", 11)
)

address_label.grid(
    row=5,
    column=0,
    sticky="nw",
    padx=10,
    pady=8
)

address_text = tk.Text(
    form_frame,
    height=5,
    font=("Arial", 11),
    wrap="word"
)

address_text.grid(
    row=5,
    column=1,
    sticky="nsew",
    padx=10,
    pady=8
)


# ==========================================
# STATUS FRAME
# ==========================================

status_frame = tk.Frame(
    root,
    padx=30,
    pady=5
)

status_frame.grid(
    row=2,
    column=0,
    sticky="ew"
)

status_label = tk.Label(
    status_frame,
    text="Ready",
    font=("Arial", 10),
    fg="gray"
)

status_label.pack(
    anchor="w"
)


# ==========================================
# SAVE FUNCTION
# ==========================================

def save_employee():

    employee_id = id_entry.get().strip()
    name = name_entry.get().strip()
    email = email_entry.get().strip()
    phone = phone_entry.get().strip()
    position = position_entry.get().strip()
    address = address_text.get("1.0", tk.END).strip()

    # Validate required fields
    if not employee_id:
        status_label.config(
            text="Employee ID is required.",
            fg="red"
        )
        return

    if not name:
        status_label.config(
            text="Name is required.",
            fg="red"
        )
        return

    if not email:
        status_label.config(
            text="Email is required.",
            fg="red"
        )
        return

    if not phone:
        status_label.config(
            text="Phone is required.",
            fg="red"
        )
        return

    if not position:
        status_label.config(
            text="Position is required.",
            fg="red"
        )
        return

    if not address:
        status_label.config(
            text="Address is required.",
            fg="red"
        )
        return

    # Save record to CSV
    file_exists = os.path.exists("employees.csv")

    with open(
        "employees.csv",
        "a",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.writer(file)

        if not file_exists:
            writer.writerow([
                "Employee ID",
                "Name",
                "Email",
                "Phone",
                "Position",
                "Address"
            ])

        writer.writerow([
            employee_id,
            name,
            email,
            phone,
            position,
            address
        ])

    status_label.config(
        text="Employee saved successfully!",
        fg="green"
    )

    messagebox.showinfo(
        "Success",
        "Employee record saved successfully."
    )


# ==========================================
# CLEAR FUNCTION
# ==========================================

def clear_form():

    id_entry.delete(0, tk.END)
    name_entry.delete(0, tk.END)
    email_entry.delete(0, tk.END)
    phone_entry.delete(0, tk.END)
    position_entry.delete(0, tk.END)
    address_text.delete("1.0", tk.END)

    status_label.config(
        text="Form cleared.",
        fg="blue"
    )


# ==========================================
# EXIT FUNCTION
# ==========================================

def exit_program():
    root.destroy()


# ==========================================
# ACTION FRAME
# ==========================================

action_frame = tk.Frame(
    root,
    padx=30,
    pady=15
)

action_frame.grid(
    row=3,
    column=0,
    sticky="ew"
)

action_frame.columnconfigure(0, weight=1)
action_frame.columnconfigure(1, weight=1)
action_frame.columnconfigure(2, weight=1)


# ==========================================
# SAVE BUTTON
# ==========================================

save_button = tk.Button(
    action_frame,
    text="Save",
    font=("Arial", 11, "bold"),
    bg="#27ae60",
    fg="white",
    padx=20,
    pady=8,
    command=save_employee
)

save_button.grid(
    row=0,
    column=0,
    sticky="ew",
    padx=5
)


# ==========================================
# CLEAR BUTTON
# ==========================================

clear_button = tk.Button(
    action_frame,
    text="Clear",
    font=("Arial", 11, "bold"),
    bg="#f39c12",
    fg="white",
    padx=20,
    pady=8,
    command=clear_form
)

clear_button.grid(
    row=0,
    column=1,
    sticky="ew",
    padx=5
)


# ==========================================
# EXIT BUTTON
# ==========================================

exit_button = tk.Button(
    action_frame,
    text="Exit",
    font=("Arial", 11, "bold"),
    bg="#c0392b",
    fg="white",
    padx=20,
    pady=8,
    command=exit_program
)

exit_button.grid(
    row=0,
    column=2,
    sticky="ew",
    padx=5
)


# ==========================================
# START APPLICATION
# ==========================================

root.mainloop()