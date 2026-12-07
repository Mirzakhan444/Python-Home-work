import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import sqlite3
import csv

# ==================================
# 1. DATABASE INITIALIZATION
# ==================================

conn = sqlite3.connect("university.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    email TEXT NOT NULL UNIQUE,
    department TEXT NOT NULL,
    semester INTEGER NOT NULL CHECK(semester BETWEEN 1 AND 12)
)
""")

conn.commit()


# ==================================
# 2. DATABASE FUNCTIONS
# ==================================

def get_students(search=""):
    cursor.execute("""
        SELECT * FROM students
        WHERE name LIKE ?
        ORDER BY id
    """, ('%' + search + '%',))

    return cursor.fetchall()


def add_student(name, email, department, semester):
    try:
        conn.execute("BEGIN")

        cursor.execute("""
            INSERT INTO students (name, email, department, semester)
            VALUES (?, ?, ?, ?)
        """, (name, email, department, semester))

        conn.commit()
        return True

    except sqlite3.IntegrityError as e:
        conn.rollback()
        messagebox.showerror("Database Error", str(e))
        return False

    except sqlite3.Error as e:
        conn.rollback()
        messagebox.showerror("Database Error", str(e))
        return False


def update_student(student_id, name, email, department, semester):
    try:
        conn.execute("BEGIN")

        cursor.execute("""
            UPDATE students
            SET name=?, email=?, department=?, semester=?
            WHERE id=?
        """, (name, email, department, semester, student_id))

        if cursor.rowcount == 0:
            raise ValueError("Student record not found!")

        conn.commit()
        return True

    except (sqlite3.Error, ValueError) as e:
        conn.rollback()
        messagebox.showerror("Update Error", str(e))
        return False


def delete_student(student_id):
    try:
        conn.execute("BEGIN")

        cursor.execute(
            "DELETE FROM students WHERE id=?",
            (student_id,)
        )

        if cursor.rowcount == 0:
            raise ValueError("Student record not found!")

        conn.commit()
        return True

    except (sqlite3.Error, ValueError) as e:
        conn.rollback()
        messagebox.showerror("Delete Error", str(e))
        return False


# ==================================
# 3. MAIN WINDOW
# ==================================

root = tk.Tk()
root.title("Student Management System")
root.geometry("1000x700")
root.configure(bg="#eaf2f8")


# ==================================
# 4. HEADING
# ==================================

title = tk.Label(
    root,
    text="STUDENT MANAGEMENT SYSTEM",
    font=("Arial", 22, "bold"),
    bg="#154360",
    fg="white",
    pady=15
)
title.pack(fill="x")


# ==================================
# 5. STUDENT FORM
# ==================================

form_frame = tk.LabelFrame(
    root,
    text="Student Information",
    font=("Arial", 12, "bold"),
    bg="#eaf2f8",
    padx=20,
    pady=15
)

form_frame.pack(fill="x", padx=20, pady=15)

selected_id = None

# Name
tk.Label(form_frame, text="Name:", bg="#eaf2f8").grid(
    row=0, column=0, padx=10, pady=10
)

name_entry = tk.Entry(form_frame, width=30)
name_entry.grid(row=0, column=1, padx=10, pady=10)

# Email
tk.Label(form_frame, text="Email:", bg="#eaf2f8").grid(
    row=0, column=2, padx=10, pady=10
)

email_entry = tk.Entry(form_frame, width=30)
email_entry.grid(row=0, column=3, padx=10, pady=10)

# Department
tk.Label(form_frame, text="Department:", bg="#eaf2f8").grid(
    row=1, column=0, padx=10, pady=10
)

department_entry = tk.Entry(form_frame, width=30)
department_entry.grid(row=1, column=1, padx=10, pady=10)

# Semester
tk.Label(form_frame, text="Semester:", bg="#eaf2f8").grid(
    row=1, column=2, padx=10, pady=10
)

semester_entry = tk.Entry(form_frame, width=30)
semester_entry.grid(row=1, column=3, padx=10, pady=10)


# ==================================
# 6. FORM FUNCTIONS
# ==================================

def clear_form():
    global selected_id

    selected_id = None

    name_entry.delete(0, tk.END)
    email_entry.delete(0, tk.END)
    department_entry.delete(0, tk.END)
    semester_entry.delete(0, tk.END)

    tree.selection_remove(tree.selection())


def validate_form():
    name = name_entry.get().strip()
    email = email_entry.get().strip()
    department = department_entry.get().strip()
    semester = semester_entry.get().strip()

    if not name or not email or not department or not semester:
        messagebox.showwarning(
            "Validation Error",
            "Please fill in all fields!"
        )
        return None

    if "@" not in email or "." not in email:
        messagebox.showwarning(
            "Validation Error",
            "Please enter a valid email!"
        )
        return None

    if not semester.isdigit() or not 1 <= int(semester) <= 12:
        messagebox.showwarning(
            "Validation Error",
            "Semester must be between 1 and 12!"
        )
        return None

    return name, email, department, int(semester)


# ==================================
# 7. CREATE STUDENT
# ==================================

def add_record():
    data = validate_form()

    if data is None:
        return

    if add_student(*data):
        messagebox.showinfo("Success", "Student added successfully!")
        clear_form()
        refresh_list()


# ==================================
# 8. READ STUDENTS
# ==================================

def refresh_list(search=""):
    for item in tree.get_children():
        tree.delete(item)

    records = get_students(search)

    for record in records:
        tree.insert("", tk.END, values=record)


# ==================================
# 9. SELECT STUDENT
# ==================================

def select_student(event):
    global selected_id

    selected = tree.focus()

    if not selected:
        return

    record = tree.item(selected, "values")

    if not record:
        return

    selected_id = int(record[0])

    clear_entries()

    name_entry.insert(0, record[1])
    email_entry.insert(0, record[2])
    department_entry.insert(0, record[3])
    semester_entry.insert(0, record[4])


def clear_entries():
    name_entry.delete(0, tk.END)
    email_entry.delete(0, tk.END)
    department_entry.delete(0, tk.END)
    semester_entry.delete(0, tk.END)


# ==================================
# 10. UPDATE STUDENT
# ==================================

def update_record():
    if selected_id is None:
        messagebox.showwarning(
            "Warning",
            "Please select a student first!"
        )
        return

    data = validate_form()

    if data is None:
        return

    if update_student(selected_id, *data):
        messagebox.showinfo("Success", "Student updated successfully!")
        clear_form()
        refresh_list()


# ==================================
# 11. DELETE STUDENT
# ==================================

def delete_record():
    if selected_id is None:
        messagebox.showwarning(
            "Warning",
            "Please select a student first!"
        )
        return

    confirm = messagebox.askyesno(
        "Confirm Delete",
        "Are you sure you want to delete this student?"
    )

    if confirm:
        if delete_student(selected_id):
            messagebox.showinfo("Success", "Student deleted successfully!")
            clear_form()
            refresh_list()


# ==================================
# 12. SEARCH STUDENT
# ==================================

def search_record():
    search = search_entry.get().strip()
    refresh_list(search)


# ==================================
# 13. EXPORT TO CSV
# ==================================

def export_csv():
    selected = tree.selection()

    if not selected:
        messagebox.showwarning(
            "Warning",
            "Please select a student to export!"
        )
        return

    file_path = filedialog.asksaveasfilename(
        defaultextension=".csv",
        filetypes=[("CSV Files", "*.csv")]
    )

    if not file_path:
        return

    try:
        with open(file_path, "w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)

            writer.writerow([
                "ID", "Name", "Email", "Department", "Semester"
            ])

            for item in selected:
                writer.writerow(tree.item(item, "values"))

        messagebox.showinfo("Success", "Student exported successfully!")

    except OSError as e:
        messagebox.showerror("Export Error", str(e))


# ==================================
# 14. BUTTON FRAME
# ==================================

button_frame = tk.Frame(root, bg="#eaf2f8")
button_frame.pack(pady=10)

tk.Button(
    button_frame,
    text="Add Student",
    width=15,
    bg="#27ae60",
    fg="white",
    command=add_record
).grid(row=0, column=0, padx=5)

tk.Button(
    button_frame,
    text="Update Student",
    width=15,
    bg="#2980b9",
    fg="white",
    command=update_record
).grid(row=0, column=1, padx=5)

tk.Button(
    button_frame,
    text="Delete Student",
    width=15,
    bg="#c0392b",
    fg="white",
    command=delete_record
).grid(row=0, column=2, padx=5)

tk.Button(
    button_frame,
    text="Clear",
    width=15,
    bg="#7f8c8d",
    fg="white",
    command=clear_form
).grid(row=0, column=3, padx=5)


# ==================================
# 15. SEARCH FRAME
# ==================================

search_frame = tk.LabelFrame(
    root,
    text="Search Students",
    bg="#eaf2f8",
    padx=10,
    pady=10
)

search_frame.pack(fill="x", padx=20, pady=10)

search_entry = tk.Entry(search_frame, width=35)
search_entry.pack(side="left", padx=10)

tk.Button(
    search_frame,
    text="Search",
    command=search_record,
    bg="#8e44ad",
    fg="white"
).pack(side="left", padx=5)

tk.Button(
    search_frame,
    text="Show All",
    command=lambda: refresh_list()
).pack(side="left", padx=5)

tk.Button(
    search_frame,
    text="Export Selected CSV",
    command=export_csv
).pack(side="left", padx=5)


# ==================================
# 16. STUDENT TABLE
# ==================================

table_frame = tk.LabelFrame(
    root,
    text="Student Records",
    bg="#eaf2f8",
    padx=10,
    pady=10
)

table_frame.pack(fill="both", expand=True, padx=20, pady=10)

columns = (
    "ID",
    "Name",
    "Email",
    "Department",
    "Semester"
)

tree = ttk.Treeview(
    table_frame,
    columns=columns,
    show="headings"
)

for col in columns:
    tree.heading(col, text=col)
    tree.column(col, width=160)

tree.pack(fill="both", expand=True)

tree.bind("<<TreeviewSelect>>", select_student)


# ==================================
# 17. START APPLICATION
# ==================================

refresh_list()

root.mainloop()

# Close database connection
conn.close()