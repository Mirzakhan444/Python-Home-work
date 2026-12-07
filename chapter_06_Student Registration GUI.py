import tkinter as tk
from tkinter import messagebox


# Main Window
root = tk.Tk()
root.title("Student Profile Form")
root.geometry("650x700")
root.minsize(550, 600)

root.columnconfigure(0, weight=1)
root.rowconfigure(1, weight=1)


# Header Section
header_frame = tk.Frame(
    root,
    bg="#2c3e50",
    padx=20,
    pady=15
)
header_frame.grid(row=0, column=0, sticky="ew")
header_frame.columnconfigure(0, weight=1)

title_label = tk.Label(
    header_frame,
    text="Student Profile Form",
    font=("Arial", 22, "bold"),
    fg="white",
    bg="#2c3e50"
)
title_label.grid(row=0, column=0, sticky="w")


# Main Content Frame
main_frame = tk.Frame(
    root,
    padx=25,
    pady=20
)
main_frame.grid(row=1, column=0, sticky="nsew")

main_frame.columnconfigure(0, weight=1)
main_frame.rowconfigure(2, weight=1)


# Personal Section
personal_frame = tk.LabelFrame(
    main_frame,
    text="Personal Information",
    font=("Arial", 12, "bold"),
    padx=15,
    pady=15
)
personal_frame.grid(row=0, column=0, sticky="ew", pady=10)

personal_frame.columnconfigure(1, weight=1)


tk.Label(
    personal_frame,
    text="ID:"
).grid(row=0, column=0, sticky="w", padx=5, pady=5)

id_entry = tk.Entry(personal_frame)
id_entry.grid(row=0, column=1, sticky="ew", padx=5, pady=5)


tk.Label(
    personal_frame,
    text="Full Name:"
).grid(row=1, column=0, sticky="w", padx=5, pady=5)

name_entry = tk.Entry(personal_frame)
name_entry.grid(row=1, column=1, sticky="ew", padx=5, pady=5)


tk.Label(
    personal_frame,
    text="Email:"
).grid(row=2, column=0, sticky="w", padx=5, pady=5)

email_entry = tk.Entry(personal_frame)
email_entry.grid(row=2, column=1, sticky="ew", padx=5, pady=5)


tk.Label(
    personal_frame,
    text="Phone:"
).grid(row=3, column=0, sticky="w", padx=5, pady=5)

phone_entry = tk.Entry(personal_frame)
phone_entry.grid(row=3, column=1, sticky="ew", padx=5, pady=5)


# Academic Section
academic_frame = tk.LabelFrame(
    main_frame,
    text="Academic Information",
    font=("Arial", 12, "bold"),
    padx=15,
    pady=15
)
academic_frame.grid(row=1, column=0, sticky="ew", pady=10)

academic_frame.columnconfigure(1, weight=1)


tk.Label(
    academic_frame,
    text="Department:"
).grid(row=0, column=0, sticky="w", padx=5, pady=5)

department_entry = tk.Entry(academic_frame)
department_entry.grid(row=0, column=1, sticky="ew", padx=5, pady=5)


tk.Label(
    academic_frame,
    text="Semester:"
).grid(row=1, column=0, sticky="w", padx=5, pady=5)

semester_entry = tk.Entry(academic_frame)
semester_entry.grid(row=1, column=1, sticky="ew", padx=5, pady=5)


# Notes Section
notes_frame = tk.LabelFrame(
    main_frame,
    text="Notes",
    font=("Arial", 12, "bold"),
    padx=15,
    pady=15
)
notes_frame.grid(row=2, column=0, sticky="nsew", pady=10)

notes_frame.columnconfigure(0, weight=1)
notes_frame.rowconfigure(0, weight=1)

notes_text = tk.Text(
    notes_frame,
    height=6,
    wrap="word"
)
notes_text.grid(row=0, column=0, sticky="nsew")


# Status Section
status_label = tk.Label(
    main_frame,
    text="Ready",
    font=("Arial", 10),
    fg="gray"
)
status_label.grid(row=3, column=0, sticky="w", pady=5)


# Save Function
def save_record():
    student_id = id_entry.get().strip()
    name = name_entry.get().strip()
    email = email_entry.get().strip()
    phone = phone_entry.get().strip()
    department = department_entry.get().strip()
    semester = semester_entry.get().strip()
    notes = notes_text.get("1.0", tk.END).strip()

    if not student_id or not name or not email:
        status_label.config(
            text="Please enter ID, Full Name and Email.",
            fg="red"
        )
        return

    with open(
        "student_records.txt",
        "a",
        encoding="utf-8"
    ) as file:
        file.write("====================================\n")
        file.write(f"ID: {student_id}\n")
        file.write(f"Full Name: {name}\n")
        file.write(f"Email: {email}\n")
        file.write(f"Phone: {phone}\n")
        file.write(f"Department: {department}\n")
        file.write(f"Semester: {semester}\n")
        file.write(f"Notes: {notes}\n")
        file.write("====================================\n\n")

    status_label.config(
        text="Record saved successfully!",
        fg="green"
    )

    messagebox.showinfo(
        "Success",
        "Student record saved successfully."
    )


# Clear Function
def clear_form():
    id_entry.delete(0, tk.END)
    name_entry.delete(0, tk.END)
    email_entry.delete(0, tk.END)
    phone_entry.delete(0, tk.END)
    department_entry.delete(0, tk.END)
    semester_entry.delete(0, tk.END)
    notes_text.delete("1.0", tk.END)

    status_label.config(
        text="Form cleared.",
        fg="blue"
    )


# Exit Function
def exit_program():
    root.destroy()


# Action Section
action_frame = tk.Frame(
    root,
    padx=25,
    pady=15
)
action_frame.grid(row=2, column=0, sticky="ew")

action_frame.columnconfigure(0, weight=1)
action_frame.columnconfigure(1, weight=1)
action_frame.columnconfigure(2, weight=1)


# Save Button
save_button = tk.Button(
    action_frame,
    text="Save",
    font=("Arial", 11, "bold"),
    bg="#27ae60",
    fg="white",
    padx=20,
    pady=8,
    command=save_record
)
save_button.grid(row=0, column=0, sticky="ew", padx=5)


# Clear Button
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
clear_button.grid(row=0, column=1, sticky="ew", padx=5)


# Exit Button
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
exit_button.grid(row=0, column=2, sticky="ew", padx=5)


# Run Application
root.mainloop()