
import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime

# ================= MAIN WINDOW =================
root = tk.Tk()
root.title("Student Registration System")
root.geometry("850x850")
root.minsize(700, 700)

# ================= VARIABLES =================
student_id_var = tk.StringVar()
student_name_var = tk.StringVar()
department_var = tk.StringVar()

semester_var = tk.StringVar(value="Semester 1")
study_mode_var = tk.StringVar(value="Regular")

email_var = tk.BooleanVar(value=True)
sms_var = tk.BooleanVar(value=False)
desktop_var = tk.BooleanVar(value=True)

experience_var = tk.DoubleVar(value=5)

courses = [
    "Programming Fundamentals",
    "Object-Oriented Programming",
    "Data Structures",
    "Database Systems",
    "Computer Networks",
    "Operating Systems",
    "Software Engineering",
    "Web Development",
    "Artificial Intelligence",
    "Machine Learning",
    "Cyber Security",
    "Computer Graphics",
    "Discrete Mathematics",
    "Calculus",
    "English Communication",
    "Mobile Application Development",
    "Cloud Computing",
    "Data Science"
]

departments = [
    "Computer Science",
    "Information Technology",
    "Software Engineering",
    "Electrical Engineering",
    "Business Administration"
]

# ================= MAIN FRAME =================
main_frame = ttk.Frame(root, padding=15)
main_frame.pack(fill="both", expand=True)

title_label = ttk.Label(
    main_frame,
    text="STUDENT REGISTRATION SYSTEM",
    font=("Arial", 18, "bold")
)
title_label.pack(pady=(0, 12))

# Two-column responsive-style layout
content_frame = ttk.Frame(main_frame)
content_frame.pack(fill="both", expand=True)

content_frame.columnconfigure(0, weight=1)
content_frame.columnconfigure(1, weight=1)
content_frame.rowconfigure(0, weight=1)

left_frame = ttk.Frame(content_frame, padding=5)
left_frame.grid(row=0, column=0, sticky="nsew")

right_frame = ttk.Frame(content_frame, padding=5)
right_frame.grid(row=0, column=1, sticky="nsew")

# ================= STUDENT SECTION =================
student_frame = ttk.LabelFrame(
    left_frame,
    text="Student Information",
    padding=10
)
student_frame.pack(fill="x", pady=5)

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
    textvariable=student_name_var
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

# ================= SEMESTER SECTION =================
semester_frame = ttk.LabelFrame(
    left_frame,
    text="Semester",
    padding=10
)
semester_frame.pack(fill="x", pady=5)

semester_combo = ttk.Combobox(
    semester_frame,
    textvariable=semester_var,
    values=[f"Semester {i}" for i in range(1, 9)],
    state="readonly"
)
semester_combo.pack(fill="x")

# ================= STUDY MODE =================
mode_frame = ttk.LabelFrame(
    left_frame,
    text="Study Mode",
    padding=10
)
mode_frame.pack(fill="x", pady=5)

for mode in ["Regular", "Evening", "Online"]:
    ttk.Radiobutton(
        mode_frame,
        text=mode,
        variable=study_mode_var,
        value=mode
    ).pack(anchor="w", pady=2)

# ================= PREFERENCES =================
preferences_frame = ttk.LabelFrame(
    left_frame,
    text="Communication Preferences",
    padding=10
)
preferences_frame.pack(fill="x", pady=5)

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

# ================= EXPERIENCE SCALE =================
experience_frame = ttk.LabelFrame(
    left_frame,
    text="Programming Experience (1-10)",
    padding=10
)
experience_frame.pack(fill="x", pady=5)

experience_value_label = ttk.Label(
    experience_frame,
    text="Experience Level: 5"
)
experience_value_label.pack(anchor="w")

def update_experience(value):
    experience_value_label.config(
        text=f"Experience Level: {int(float(value))}"
    )

experience_scale = ttk.Scale(
    experience_frame,
    from_=1,
    to=10,
    variable=experience_var,
    orient="horizontal",
    command=update_experience
)
experience_scale.pack(fill="x", pady=5)

# ================= COURSE SECTION =================
course_frame = ttk.LabelFrame(
    right_frame,
    text="Course Selection (Multiple Courses Allowed)",
    padding=10
)
course_frame.pack(fill="both", expand=True, pady=5)

ttk.Label(
    course_frame,
    text="Select your courses:"
).pack(anchor="w", pady=(0, 5))

course_list_frame = ttk.Frame(course_frame)
course_list_frame.pack(fill="both", expand=True)

course_listbox = tk.Listbox(
    course_list_frame,
    selectmode=tk.MULTIPLE,
    exportselection=False,
    height=15
)

course_scrollbar = ttk.Scrollbar(
    course_list_frame,
    orient="vertical",
    command=course_listbox.yview
)

course_listbox.configure(
    yscrollcommand=course_scrollbar.set
)

course_listbox.pack(side="left", fill="both", expand=True)
course_scrollbar.pack(side="right", fill="y")

for course in courses:
    course_listbox.insert(tk.END, course)

course_count_label = ttk.Label(
    course_frame,
    text="Selected courses: 0"
)
course_count_label.pack(anchor="w", pady=5)

def update_course_count(event=None):
    count = len(course_listbox.curselection())
    course_count_label.config(
        text=f"Selected courses: {count}"
    )

course_listbox.bind(
    "<<ListboxSelect>>",
    update_course_count
)

# ================= SUMMARY SECTION =================
summary_frame = ttk.LabelFrame(
    main_frame,
    text="Registration Summary",
    padding=10
)
summary_frame.pack(fill="x", pady=10)

summary_text = tk.Text(
    summary_frame,
    height=8,
    wrap="word",
    state="disabled"
)
summary_text.pack(fill="x")

# ================= HELPER FUNCTION =================
def get_selected_courses():
    return [
        course_listbox.get(index)
        for index in course_listbox.curselection()
    ]

def get_preferences():
    preferences = []

    if email_var.get():
        preferences.append("Email")
    if sms_var.get():
        preferences.append("SMS")
    if desktop_var.get():
        preferences.append("Desktop")

    return preferences

def build_summary():
    selected_courses = get_selected_courses()
    preferences = get_preferences()

    summary = (
        "STUDENT REGISTRATION DETAILS\n"
        "============================\n"
        f"Student ID: {student_id_var.get().strip()}\n"
        f"Name: {student_name_var.get().strip()}\n"
        f"Department: {department_var.get()}\n"
        f"Semester: {semester_var.get()}\n"
        f"Study Mode: {study_mode_var.get()}\n"
        f"Preferences: {', '.join(preferences) if preferences else 'None'}\n"
        f"Experience: {int(round(experience_var.get()))}/10\n"
        f"Selected Courses ({len(selected_courses)}):\n"
    )

    if selected_courses:
        for number, course in enumerate(selected_courses, start=1):
            summary += f"  {number}. {course}\n"
    else:
        summary += "  None\n"

    return summary

def show_summary(summary):
    summary_text.config(state="normal")
    summary_text.delete("1.0", tk.END)
    summary_text.insert("1.0", summary)
    summary_text.config(state="disabled")

# ================= REGISTER =================
def register_student():
    student_id = student_id_var.get().strip()
    student_name = student_name_var.get().strip()
    department = department_var.get()

    # Validate required student information
    if not student_id:
        messagebox.showerror(
            "Validation Error",
            "Please enter the student ID."
        )
        return

    if not student_name:
        messagebox.showerror(
            "Validation Error",
            "Please enter the student's name."
        )
        name_entry.focus_set()
        return

    if not department:
        messagebox.showerror(
            "Validation Error",
            "Please select a department."
        )
        department_combo.focus_set()
        return

    selected_courses = get_selected_courses()

    if not selected_courses:
        messagebox.showerror(
            "Validation Error",
            "Please select at least one course."
        )
        return

    summary = build_summary()
    show_summary(summary)

    messagebox.showinfo(
        "Registration Successful",
        "Student registration completed successfully."
    )

# ================= SAVE TO FILE =================
def save_registration():
    # Validate and prepare summary before saving
    student_id = student_id_var.get().strip()
    student_name = student_name_var.get().strip()

    if not student_id or not student_name or not department_var.get():
        messagebox.showerror(
            "Validation Error",
            "Enter the student ID, name and department first."
        )
        return

    if not get_selected_courses():
        messagebox.showerror(
            "Validation Error",
            "Select at least one course before saving."
        )
        return

    summary = build_summary()
    show_summary(summary)

    try:
        with open("registrations.txt", "a", encoding="utf-8") as file:
            file.write(f"\nDate: {datetime.now():%Y-%m-%d %H:%M:%S}\n")
            file.write(summary)
            file.write("-" * 40 + "\n")

        messagebox.showinfo(
            "Saved",
            "Registration saved to registrations.txt"
        )

    except OSError as error:
        messagebox.showerror(
            "File Error",
            f"Could not save registration:\n{error}"
        )

# ================= CLEAR FORM =================
def clear_form():
    student_id_var.set("")
    student_name_var.set("")
    department_var.set("")

    semester_var.set("Semester 1")
    study_mode_var.set("Regular")

    email_var.set(True)
    sms_var.set(False)
    desktop_var.set(True)

    experience_scale.set(5)
    update_experience(5)

    course_listbox.selection_clear(0, tk.END)
    update_course_count()

    show_summary("")

# ================= EXIT =================
def exit_application():
    if messagebox.askyesno(
        "Exit",
        "Are you sure you want to exit?"
    ):
        root.destroy()

# ================= ACTION AREA =================
action_frame = ttk.LabelFrame(
    main_frame,
    text="Actions",
    padding=10
)
action_frame.pack(fill="x", pady=5)

ttk.Button(
    action_frame,
    text="Register",
    command=register_student
).pack(side="left", padx=5)

ttk.Button(
    action_frame,
    text="Save to File",
    command=save_registration
).pack(side="left", padx=5)

ttk.Button(
    action_frame,
    text="Clear",
    command=clear_form
).pack(side="left", padx=5)

ttk.Button(
    action_frame,
    text="Exit",
    command=exit_application
).pack(side="right", padx=5)

# ================= START APPLICATION =================
root.mainloop()