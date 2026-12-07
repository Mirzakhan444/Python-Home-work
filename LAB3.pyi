
import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3

# Connect to SQLite database
conn = sqlite3.connect("university.db")
cursor = conn.cursor()

# Create students table
cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    email TEXT NOT NULL UNIQUE,
    department TEXT NOT NULL,
    semester TEXT NOT NULL
)
""")

conn.commit()

selected_id = None


# Function to clear form
def clear_form():
    global selected_id
    selected_id = None

    name_entry.delete(0, tk.END)
    email_entry.delete(0, tk.END)
    department_entry.delete(0, tk.END)
    semester_entry.delete(0, tk.END)

    student_list.selection_remove(student_list.selection())


# Function to display students
def display_students():
    student_list.delete(*student_list.get_children())

    cursor.execute("SELECT * FROM students")
    records = cursor.fetchall()

    for record in records:
        student_list.insert("", tk.END, values=record)


# Function to add student
def add_student():
    name = name_entry.get().strip()
    email = email_entry.get().strip()
    department = department_entry.get().strip()
    semester = semester_entry.get().strip()

    if not name or not email or not department or not semester:
        messagebox.showerror("Error", "All fields are required!")
        return

    if "@" not in email or "." not in email:
        messagebox.showerror("Error", "Enter a valid email!")
        return

    try:
        cursor.execute("""
        INSERT INTO students (name, email, department, semester)
        VALUES (?, ?, ?, ?)
        """, (name, email, department, semester))

        conn.commit()

        messagebox.showinfo("Success", "Student added successfully!")

        clear_form()
        display_students()

    except sqlite3.IntegrityError:
        messagebox.showerror("Error", "This email already exists!")


# Function to select and load student
def select_student(event):
    global selected_id

    selected = student_list.focus()

    if not selected:
        return

    record = student_list.item(selected, "values")

    if not record:
        return

    selected_id = int(record[0])

    clear_entries_only()

    name_entry.insert(0, record[1])
    email_entry.insert(0, record[2])
    department_entry.insert(0, record[3])
    semester_entry.insert(0, record[4])


def clear_entries_only():
    name_entry.delete(0, tk.END)
    email_entry.delete(0, tk.END)
    department_entry.delete(0, tk.END)
    semester_entry.delete(0, tk.END)


# Function to update student
def update_student():
    if selected_id is None:
        messagebox.showerror("Error", "Please select a student first!")
        return

    name = name_entry.get().strip()
    email = email_entry.get().strip()
    department = department_entry.get().strip()
    semester = semester_entry.get().strip()

    if not name or not email or not department or not semester:
        messagebox.showerror("Error", "All fields are required!")
        return

    if "@" not in email or "." not in email:
        messagebox.showerror("Error", "Enter a valid email!")
        return

    try:
        cursor.execute("""
        UPDATE students
        SET name=?, email=?, department=?, semester=?
        WHERE id=?
        """, (name, email, department, semester, selected_id))

        if cursor.rowcount == 0:
            raise ValueError("Student record not found!")

        conn.commit()

        messagebox.showinfo("Success", "Student updated successfully!")

        clear_form()
        display_students()

    except sqlite3.IntegrityError:
        conn.rollback()
        messagebox.showerror("Error", "This email already exists!")

    except ValueError as e:
        conn.rollback()
        messagebox.showerror("Error", str(e))


# Function to delete student
def delete_student():
    if selected_id is None:
        messagebox.showerror("Error", "Please select a student first!")
        return

    confirm = messagebox.askyesno(
        "Confirm Delete",
        "Are you sure you want to delete this student?"
    )

    if confirm:
        cursor.execute(
            "DELETE FROM students WHERE id=?",
            (selected_id,)
        )

        conn.commit()

        messagebox.showinfo("Success", "Student deleted successfully!")

        clear_form()
        display_students()


# Function to search student by name
def search_student():
    search_name = search_entry.get().strip()

    student_list.delete(*student_list.get_children())

    cursor.execute("""
    SELECT * FROM students
    WHERE name LIKE ?
    """, ('%' + search_name + '%',))

    records = cursor.fetchall()

    for record in records:
        student_list.insert("", tk.END, values=record)


# Main window
root = tk.Tk()
root.title("Student Management System")
root.geometry("850x600")
root.configure(bg="#eaf2f8")

# Heading
title = tk.Label(
    root,
    text="STUDENT MANAGEMENT SYSTEM",
    font=("Arial", 20, "bold"),
    bg="#eaf2f8",
    fg="#154360"
)
title.pack(pady=15)

# Form frame
form_frame = tk.LabelFrame(
    root,
    text="Student Information",
    font=("Arial", 12, "bold"),
    bg="#eaf2f8",
    padx=15,
    pady=10
)
form_frame.pack(fill="x", padx=20, pady=10)

# Name
tk.Label(form_frame, text="Name:", bg="#eaf2f8").grid(
    row=0, column=0, padx=10, pady=8, sticky="w"
)
name_entry = tk.Entry(form_frame, width=30)
name_entry.grid(row=0, column=1, padx=10, pady=8)

# Email
tk.Label(form_frame, text="Email:", bg="#eaf2f8").grid(
    row=1, column=0, padx=10, pady=8, sticky="w"
)
email_entry = tk.Entry(form_frame, width=30)
email_entry.grid(row=1, column=1, padx=10, pady=8)

# Department
tk.Label(form_frame, text="Department:", bg="#eaf2f8").grid(
    row=0, column=2, padx=10, pady=8, sticky="w"
)
department_entry = tk.Entry(form_frame, width=30)
department_entry.grid(row=0, column=3, padx=10, pady=8)

# Semester
tk.Label(form_frame, text="Semester:", bg="#eaf2f8").grid(
    row=1, column=2, padx=10, pady=8, sticky="w"
)
semester_entry = tk.Entry(form_frame, width=30)
semester_entry.grid(row=1, column=3, padx=10, pady=8)

# Buttons
button_frame = tk.Frame(root, bg="#eaf2f8")
button_frame.pack(pady=10)

tk.Button(
    button_frame, text="Add Student",
    width=15, bg="#27ae60", fg="white",
    command=add_student
).grid(row=0, column=0, padx=5)

tk.Button(
    button_frame, text="Update Student",
    width=15, bg="#2980b9", fg="white",
    command=update_student
).grid(row=0, column=1, padx=5)

tk.Button(
    button_frame, text="Delete Student",
    width=15, bg="#c0392b", fg="white",
    command=delete_student
).grid(row=0, column=2, padx=5)

tk.Button(
    button_frame, text="Clear",
    width=15, bg="#7f8c8d", fg="white",
    command=clear_form
).grid(row=0, column=3, padx=5)

# Search section
search_frame = tk.Frame(root, bg="#eaf2f8")
search_frame.pack(pady=10)

tk.Label(
    search_frame, text="Search by Name:",
    bg="#eaf2f8", font=("Arial", 11)
).grid(row=0, column=0, padx=5)

search_entry = tk.Entry(search_frame, width=30)
search_entry.grid(row=0, column=1, padx=5)

tk.Button(
    search_frame, text="Search",
    bg="#8e44ad", fg="white",
    command=search_student
).grid(row=0, column=2, padx=5)

tk.Button(
    search_frame, text="Show All",
    command=display_students
).grid(row=0, column=3, padx=5)

# Student records table
table_frame = tk.Frame(root)
table_frame.pack(fill="both", expand=True, padx=20, pady=10)

columns = ("ID", "Name", "Email", "Department", "Semester")

student_list = ttk.Treeview(
    table_frame,
    columns=columns,
    show="headings"
)

for col in columns:
    student_list.heading(col, text=col)
    student_list.column(col, width=140)

student_list.pack(fill="both", expand=True)

# Select student event
student_list.bind("<<TreeviewSelect>>", select_student)

# Display existing records
display_students()

# Run application
root.mainloop()

# Close database connection when application exits
conn.close()
