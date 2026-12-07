
import tkinter as tk
from tkinter import ttk, messagebox

# Create main window
root = tk.Tk()
root.title("Course Selection System")
root.geometry("500x600")
root.resizable(False, False)

# ================= COURSE LIST =================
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
    "English Communication"
]

# ================= MAIN FRAME =================
main_frame = ttk.Frame(root, padding=15)
main_frame.pack(fill="both", expand=True)

ttk.Label(
    main_frame,
    text="Course Selection System",
    font=("Arial", 17, "bold")
).pack(pady=10)

# ================= SEMESTER =================
semester_frame = ttk.LabelFrame(
    main_frame,
    text="Select Semester",
    padding=10
)
semester_frame.pack(fill="x", pady=5)

semester_var = tk.StringVar(value="Semester 1")

semester_combo = ttk.Combobox(
    semester_frame,
    textvariable=semester_var,
    values=[
        "Semester 1",
        "Semester 2",
        "Semester 3",
        "Semester 4",
        "Semester 5",
        "Semester 6",
        "Semester 7",
        "Semester 8"
    ],
    state="readonly"
)
semester_combo.pack(fill="x")

# ================= COURSE LISTBOX =================
course_frame = ttk.LabelFrame(
    main_frame,
    text="Select Courses (Hold Ctrl to select multiple)",
    padding=10
)
course_frame.pack(fill="both", expand=True, pady=10)

list_frame = ttk.Frame(course_frame)
list_frame.pack(fill="both", expand=True)

course_listbox = tk.Listbox(
    list_frame,
    selectmode=tk.MULTIPLE,
    height=12,
    font=("Arial", 11),
    exportselection=False
)

scrollbar = ttk.Scrollbar(
    list_frame,
    orient="vertical",
    command=course_listbox.yview
)

course_listbox.configure(
    yscrollcommand=scrollbar.set
)

course_listbox.pack(side="left", fill="both", expand=True)
scrollbar.pack(side="right", fill="y")

# Insert courses
for course in courses:
    course_listbox.insert(tk.END, course)

# ================= SELECTED COUNT =================
count_label = ttk.Label(
    main_frame,
    text="Selected courses: 0",
    font=("Arial", 10, "bold")
)
count_label.pack(anchor="w", pady=5)

# ================= OUTPUT =================
output_frame = ttk.LabelFrame(
    main_frame,
    text="Selection Results",
    padding=10
)
output_frame.pack(fill="x", pady=5)

output_text = tk.Text(
    output_frame,
    height=7,
    width=50,
    wrap="word",
    state="disabled"
)
output_text.pack(fill="x")

# ================= EVENT HANDLER =================
def on_course_select(event=None):
    selected = course_listbox.curselection()
    count_label.config(
        text=f"Selected courses: {len(selected)}"
    )

# ================= DISPLAY SELECTION =================
def display_selection():
    selected_indices = course_listbox.curselection()

    if not selected_indices:
        messagebox.showwarning(
            "No Courses Selected",
            "Please select at least one course."
        )
        return

    selected_courses = [
        course_listbox.get(index)
        for index in selected_indices
    ]

    semester = semester_var.get()

    result = f"Semester: {semester}\n\nSelected Courses:\n"

    for number, course in enumerate(selected_courses, start=1):
        result += f"{number}. {course}\n"

    output_text.config(state="normal")
    output_text.delete("1.0", tk.END)
    output_text.insert("1.0", result)
    output_text.config(state="disabled")

# ================= CLEAR SELECTION =================
def clear_selection():
    course_listbox.selection_clear(0, tk.END)

    count_label.config(text="Selected courses: 0")

    output_text.config(state="normal")
    output_text.delete("1.0", tk.END)
    output_text.config(state="disabled")

# Bind selection event
course_listbox.bind(
    "<<ListboxSelect>>",
    on_course_select
)

# ================= BUTTONS =================
button_frame = ttk.Frame(main_frame)
button_frame.pack(pady=10)

ttk.Button(
    button_frame,
    text="Display Selection",
    command=display_selection
).pack(side="left", padx=5)

ttk.Button(
    button_frame,
    text="Clear Selection",
    command=clear_selection
).pack(side="left", padx=5)

root.mainloop()