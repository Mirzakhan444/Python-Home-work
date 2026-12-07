
import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime

# ================= MAIN WINDOW =================
root = tk.Tk()
root.title("Advanced Student Profile & Preferences")
root.geometry("850x820")
root.minsize(700, 700)

# Make the main window responsive
root.columnconfigure(0, weight=1)
root.rowconfigure(0, weight=1)

# ================= CONTROL VARIABLES =================
student_id_var = tk.StringVar()
name_var = tk.StringVar()
department_var = tk.StringVar()

study_mode_var = tk.StringVar(value="")

email_var = tk.BooleanVar(value=True)
sms_var = tk.BooleanVar(value=False)
desktop_var = tk.BooleanVar(value=True)

experience_var = tk.DoubleVar(value=5)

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
    "HTML / CSS",
    "JavaScript",
    "SQL",
    "Data Analysis",
    "Machine Learning",
    "Cyber Security",
    "Networking",
    "Cloud Computing",
    "Mobile Development",
    "Artificial Intelligence",
    "Web Development"
]

# ================= MAIN FRAME =================
main_frame = ttk.Frame(root, padding=12)
main_frame.grid(row=0, column=0, sticky="nsew")

main_frame.columnconfigure(0, weight=1, uniform="column")
main_frame.columnconfigure(1, weight=1, uniform="column")
main_frame.rowconfigure(1, weight=1)

# ================= TITLE =================
title_label = ttk.Label(
    main_frame,
    text="Advanced Student Profile & Preferences",
    font=("Arial", 17, "bold"),
    anchor="center"
)
title_label.grid(
    row=0, column=0, columnspan=2,
    sticky="ew", pady=(0, 12)
)

# ================= LEFT COLUMN =================
left_frame = ttk.Frame(main_frame)
left_frame.grid(row=1, column=0, sticky="nsew", padx=(0, 6))
left_frame.columnconfigure(0, weight=1)

# ----- Student Information -----
student_frame = ttk.LabelFrame(
    left_frame,
    text="Student Information",
    padding=10
)
student_frame.grid(row=0, column=0, sticky="ew", pady=5)
student_frame.columnconfigure(1, weight=1)

ttk.Label(student_frame, text="Student ID:").grid(
    row=0, column=0, sticky="w", pady=5
)
ttk.Entry(
    student_frame,
    textvariable=student_id_var
).grid(row=0, column=1, sticky="ew", padx=5, pady=5)

ttk.Label(student_frame, text="Full Name:").grid(
    row=1, column=0, sticky="w", pady=5
)
name_entry = ttk.Entry(
    student_frame,
    textvariable=name_var
)
name_entry.grid(row=1, column=1, sticky="ew", padx=5, pady=5)

ttk.Label(student_frame, text="Department:").grid(
    row=2, column=0, sticky="w", pady=5
)
department_combo = ttk.Combobox(
    student_frame,
    textvariable=department_var,
    values=departments,
    state="readonly"
)
department_combo.grid(
    row=2, column=1, sticky="ew", padx=5, pady=5
)

# ----- Study Mode -----
mode_frame = ttk.LabelFrame(
    left_frame,
    text="Study Mode",
    padding=10
)
mode_frame.grid(row=1, column=0, sticky="ew", pady=5)

for mode in ["Regular", "Evening", "Online"]:
    ttk.Radiobutton(
        mode_frame,
        text=mode,
        variable=study_mode_var,
        value=mode
    ).pack(anchor="w", pady=2)

# ----- Communication Preferences -----
preferences_frame = ttk.LabelFrame(
    left_frame,
    text="Communication Preferences",
    padding=10
)
preferences_frame.grid(row=2, column=0, sticky="ew", pady=5)

ttk.Checkbutton(
    preferences_frame,
    text="Email Notifications",
    variable=email_var
).pack(anchor="w", pady=2)

ttk.Checkbutton(
    preferences_frame,
    text="SMS Notifications",
    variable=sms_var
).pack(anchor="w", pady=2)

ttk.Checkbutton(
    preferences_frame,
    text="Desktop Notifications",
    variable=desktop_var
).pack(anchor="w", pady=2)

# ----- Experience Scale -----
experience_frame = ttk.LabelFrame(
    left_frame,
    text="Programming Experience (1–10)",
    padding=10
)
experience_frame.grid(row=3, column=0, sticky="ew", pady=5)

experience_label = ttk.Label(
    experience_frame,
    text="Experience Level: 5"
)
experience_label.pack(anchor="w")

def update_experience(value):
    level = int(float(value))
    experience_label.config(
        text=f"Experience Level: {level}"
    )

experience_scale = ttk.Scale(
    experience_frame,
    from_=1,
    to=10,
    orient="horizontal",
    variable=experience_var,
    command=update_experience
)
experience_scale.pack(fill="x", pady=5)

# ================= RIGHT COLUMN =================
right_frame = ttk.Frame(main_frame)
right_frame.grid(row=1, column=1, sticky="nsew", padx=(6, 0))
right_frame.columnconfigure(0, weight=1)
right_frame.rowconfigure(0, weight=1)

# ----- Skills Selection -----
skills_frame = ttk.LabelFrame(
    right_frame,
    text="Programming Skills (Select Multiple)",
    padding=10
)
skills_frame.grid(row=0, column=0, sticky="nsew", pady=5)
skills_frame.columnconfigure(0, weight=1)
skills_frame.rowconfigure(0, weight=1)

list_frame = ttk.Frame(skills_frame)
list_frame.grid(row=0, column=0, sticky="nsew")
list_frame.columnconfigure(0, weight=1)
list_frame.rowconfigure(0, weight=1)

skills_listbox = tk.Listbox(
    list_frame,
    selectmode=tk.MULTIPLE,
    exportselection=False,
    height=15
)
skills_listbox.grid(row=0, column=0, sticky="nsew")

skills_scrollbar = ttk.Scrollbar(
    list_frame,
    orient="vertical",
    command=skills_listbox.yview
)
skills_scrollbar.grid(row=0, column=1, sticky="ns")

skills_listbox.configure(
    yscrollcommand=skills_scrollbar.set
)

for skill in skills:
    skills_listbox.insert(tk.END, skill)

skills_count_label = ttk.Label(
    skills_frame,
    text="Selected skills: 0"
)
skills_count_label.grid(row=1, column=0, sticky="w", pady=8)

def update_skills_count(event=None):
    count = len(skills_listbox.curselection())
    skills_count_label.config(
        text=f"Selected skills: {count}"
    )

skills_listbox.bind(
    "<<ListboxSelect>>",
    update_skills_count
)

# ================= SUMMARY AREA =================
summary_frame = ttk.LabelFrame(
    main_frame,
    text="Student Profile Summary",
    padding=10
)
summary_frame.grid(
    row=2, column=0, columnspan=2,
    sticky="ew", pady=(12, 5)
)
summary_frame.columnconfigure(0, weight=1)

summary_text = tk.Text(
    summary_frame,
    height=8,
    wrap="word",
    state="disabled"
)
summary_text.grid(row=0, column=0, sticky="ew")

# ================= HELPER FUNCTIONS =================
def get_selected_skills():
    return [
        skills_listbox.get(index)
        for index in skills_listbox.curselection()
    ]

def get_selected_preferences():
    selected = []

    if email_var.get():
        selected.append("Email")
    if sms_var.get():
        selected.append("SMS")
    if desktop_var.get():
        selected.append("Desktop")

    return selected

def build_summary():
    selected_skills = get_selected_skills()
    preferences = get_selected_preferences()
    experience = int(round(experience_var.get()))

    return (
        "STUDENT PROFILE SUMMARY\n"
        "=======================\n\n"
        f"Student ID: {student_id_var.get().strip()}\n"
        f"Full Name: {name_var.get().strip()}\n"
        f"Department: {department_var.get()}\n"
        f"Study Mode: {study_mode_var.get()}\n"
        f"Communication Preferences: "
        f"{', '.join(preferences) if preferences else 'None'}\n"
        f"Programming Experience: {experience}/10\n"
        f"Selected Skills ({len(selected_skills)}):\n"
        + (
            "".join(f"  - {skill}\n" for skill in selected_skills)
            if selected_skills else "  None\n"
        )
    )

def display_summary(summary):
    summary_text.config(state="normal")
    summary_text.delete("1.0", tk.END)
    summary_text.insert("1.0", summary)
    summary_text.config(state="disabled")

# ================= VALIDATION =================
def validate_form():
    if not student_id_var.get().strip():
        messagebox.showerror(
            "Validation Error",
            "Please enter the student ID."
        )
        return False

    if not name_var.get().strip():
        messagebox.showerror(
            "Validation Error",
            "Please enter the student's full name."
        )
        name_entry.focus_set()
        return False

    if not department_var.get():
        messagebox.showerror(
            "Validation Error",
            "Please select a department."
        )
        department_combo.focus_set()
        return False

    if not study_mode_var.get():
        messagebox.showerror(
            "Validation Error",
            "Please select a study mode."
        )
        return False

    if not get_selected_skills():
        messagebox.showerror(
            "Validation Error",
            "Please select at least one programming skill."
        )
        return False

    return True

# ================= SAVE =================
def save_profile():
    if not validate_form():
        return

    summary = build_summary()
    display_summary(summary)

    try:
        with open(
            "student_profiles.txt",
            "a",
            encoding="utf-8"
        ) as file:
            file.write(
                f"Saved on: {datetime.now():%Y-%m-%d %H:%M:%S}\n"
            )
            file.write(summary)
            file.write("\n" + "-" * 40 + "\n")

        messagebox.showinfo(
            "Saved Successfully",
            "The student profile was saved to student_profiles.txt."
        )

    except OSError as error:
        messagebox.showerror(
            "File Error",
            f"Could not save the profile:\n{error}"
        )

# ================= CLEAR / RESET =================
def reset_form():
    student_id_var.set("")
    name_var.set("")
    department_var.set("")
    study_mode_var.set("")

    email_var.set(True)
    sms_var.set(False)
    desktop_var.set(True)

    experience_scale.set(5)
    update_experience(5)

    skills_listbox.selection_clear(0, tk.END)
    update_skills_count()

    display_summary("")
    name_entry.focus_set()

# ================= EXIT =================
def exit_application():
    if messagebox.askyesno(
        "Exit Application",
        "Are you sure you want to exit?"
    ):
        root.destroy()

# ================= ACTION BUTTONS =================
action_frame = ttk.Frame(main_frame)
action_frame.grid(
    row=3, column=0, columnspan=2,
    sticky="ew", pady=10
)

action_frame.columnconfigure((0, 1, 2), weight=1)

ttk.Button(
    action_frame,
    text="Save Profile",
    command=save_profile
).grid(row=0, column=0, sticky="ew", padx=5)

ttk.Button(
    action_frame,
    text="Clear / Reset",
    command=reset_form
).grid(row=0, column=1, sticky="ew", padx=5)

ttk.Button(
    action_frame,
    text="Exit",
    command=exit_application
).grid(row=0, column=2, sticky="ew", padx=5)

# ================= START APPLICATION =================
root.mainloop()