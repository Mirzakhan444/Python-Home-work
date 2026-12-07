
import tkinter as tk
from tkinter import ttk, messagebox

# ================= MAIN WINDOW =================
root = tk.Tk()
root.title("Student Registration Form")
root.geometry("600x780")

# ================= VARIABLES =================
name_var = tk.StringVar()
department_var = tk.StringVar(value="")
study_mode_var = tk.StringVar(value="Regular")
email_var = tk.BooleanVar(value=False)
sms_var = tk.BooleanVar(value=False)
phone_var = tk.BooleanVar(value=False)
experience_var = tk.IntVar(value=1)

departments = [
    "Computer Science",
    "Information Technology",
    "Software Engineering",
    "Electrical Engineering",
    "Business Administration"
]

skills = [
    "Python",
    "Java",
    "C++",
    "HTML/CSS",
    "JavaScript",
    "SQL",
    "Data Analysis",
    "Machine Learning",
    "Networking",
    "Cyber Security"
]

# ================= MAIN FRAME =================
main_frame = ttk.Frame(root, padding=15)
main_frame.pack(fill="both", expand=True)

ttk.Label(
    main_frame,
    text="Student Registration Form",
    font=("Arial", 18, "bold")
).pack(pady=10)

# ================= PERSONAL INFORMATION =================
personal_frame = ttk.LabelFrame(
    main_frame,
    text="Personal Information",
    padding=10
)
personal_frame.pack(fill="x", pady=5)

ttk.Label(
    personal_frame,
    text="Student Name:"
).grid(row=0, column=0, sticky="w", pady=5)

name_entry = ttk.Entry(
    personal_frame,
    textvariable=name_var,
    width=35
)
name_entry.grid(row=0, column=1, padx=10, pady=5)

ttk.Label(
    personal_frame,
    text="Department:"
).grid(row=1, column=0, sticky="w", pady=5)

department_combo = ttk.Combobox(
    personal_frame,
    textvariable=department_var,
    values=departments,
    state="readonly",
    width=32
)
department_combo.grid(row=1, column=1, padx=10, pady=5)

# ================= STUDY MODE =================
mode_frame = ttk.LabelFrame(
    main_frame,
    text="Study Mode",
    padding=10
)
mode_frame.pack(fill="x", pady=5)

ttk.Radiobutton(
    mode_frame,
    text="Regular",
    variable=study_mode_var,
    value="Regular"
).pack(side="left", padx=10)

ttk.Radiobutton(
    mode_frame,
    text="Evening",
    variable=study_mode_var,
    value="Evening"
).pack(side="left", padx=10)

ttk.Radiobutton(
    mode_frame,
    text="Online",
    variable=study_mode_var,
    value="Online"
).pack(side="left", padx=10)

# ================= COMMUNICATION PREFERENCES =================
communication_frame = ttk.LabelFrame(
    main_frame,
    text="Communication Preferences",
    padding=10
)
communication_frame.pack(fill="x", pady=5)

ttk.Checkbutton(
    communication_frame,
    text="Email",
    variable=email_var
).pack(anchor="w")

ttk.Checkbutton(
    communication_frame,
    text="SMS",
    variable=sms_var
).pack(anchor="w")

ttk.Checkbutton(
    communication_frame,
    text="Phone Calls",
    variable=phone_var
).pack(anchor="w")

# ================= EXPERIENCE =================
experience_frame = ttk.LabelFrame(
    main_frame,
    text="Programming Experience (1–10)",
    padding=10
)
experience_frame.pack(fill="x", pady=5)

experience_label = ttk.Label(
    experience_frame,
    text="Experience Level: 1"
)
experience_label.pack(anchor="w")

def update_experience(value):
    experience_label.config(
        text=f"Experience Level: {int(float(value))}"
    )

experience_scale = ttk.Scale(
    experience_frame,
    from_=1,
    to=10,
    orient="horizontal",
    command=update_experience
)
experience_scale.set(1)
experience_scale.pack(fill="x", pady=5)

# ================= SKILLS =================
skills_frame = ttk.LabelFrame(
    main_frame,
    text="Programming Skills (Select Multiple)",
    padding=10
)
skills_frame.pack(fill="x", pady=5)

skills_listbox = tk.Listbox(
    skills_frame,
    selectmode=tk.MULTIPLE,
    height=5,
    exportselection=False
)
skills_listbox.pack(fill="x")

for skill in skills:
    skills_listbox.insert(tk.END, skill)

# ================= SUMMARY =================
summary_frame = ttk.LabelFrame(
    main_frame,
    text="Registration Summary",
    padding=10
)
summary_frame.pack(fill="both", expand=True, pady=5)

summary_text = tk.Text(
    summary_frame,
    height=8,
    wrap="word",
    state="disabled"
)
summary_text.pack(fill="both", expand=True)

# ================= VALIDATION AND SUBMISSION =================
def submit_form():
    name = name_var.get().strip()
    department = department_var.get()

    # Validate student name
    if not name:
        messagebox.showerror(
            "Validation Error",
            "Please enter the student's name."
        )
        name_entry.focus_set()
        return

    # Validate department
    if not department:
        messagebox.showerror(
            "Validation Error",
            "Please select a department."
        )
        department_combo.focus_set()
        return

    # Get selected skills
    selected_skills = [
        skills_listbox.get(i)
        for i in skills_listbox.curselection()
    ]

    # Get communication preferences
    preferences = []

    if email_var.get():
        preferences.append("Email")
    if sms_var.get():
        preferences.append("SMS")
    if phone_var.get():
        preferences.append("Phone Calls")

    # Get experience level
    experience = int(round(experience_scale.get()))

    # Build structured summary
    summary = (
        "STUDENT REGISTRATION SUMMARY\n"
        "============================\n\n"
        f"Student Name: {name}\n"
        f"Department: {department}\n"
        f"Study Mode: {study_mode_var.get()}\n"
        f"Communication: {', '.join(preferences) if preferences else 'None'}\n"
        f"Experience Level: {experience}/10\n"
        f"Programming Skills: {', '.join(selected_skills) if selected_skills else 'None'}\n"
    )

    # Display summary
    summary_text.config(state="normal")
    summary_text.delete("1.0", tk.END)
    summary_text.insert("1.0", summary)
    summary_text.config(state="disabled")

    messagebox.showinfo(
        "Success",
        "Student information validated successfully!"
    )

# ================= RESET FORM =================
def reset_form():
    name_var.set("")
    department_var.set("")
    study_mode_var.set("Regular")

    email_var.set(False)
    sms_var.set(False)
    phone_var.set(False)

    experience_scale.set(1)
    update_experience(1)

    skills_listbox.selection_clear(0, tk.END)

    summary_text.config(state="normal")
    summary_text.delete("1.0", tk.END)
    summary_text.config(state="disabled")

# ================= BUTTONS =================
button_frame = ttk.Frame(main_frame)
button_frame.pack(pady=10)

ttk.Button(
    button_frame,
    text="Submit",
    command=submit_form
).pack(side="left", padx=10)

ttk.Button(
    button_frame,
    text="Reset",
    command=reset_form
).pack(side="left", padx=10)

root.mainloop()