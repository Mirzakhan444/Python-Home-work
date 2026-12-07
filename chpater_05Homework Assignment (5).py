import tkinter as tk

# Create the main window
root = tk.Tk()
root.title("Student Information Form")
root.geometry("400x300")

# Function to save and print entered values
def save_data():
    student_id = id_entry.get()
    name = name_entry.get()
    department = department_entry.get()
    semester = semester_entry.get()

    print("Student ID:", student_id)
    print("Name:", name)
    print("Department:", department)
    print("Semester:", semester)
    print("------------------------")


# Function to clear all fields
def clear_data():
    id_entry.delete(0, tk.END)
    name_entry.delete(0, tk.END)
    department_entry.delete(0, tk.END)
    semester_entry.delete(0, tk.END)


# Heading
heading = tk.Label(
    root,
    text="Student Information",
    font=("Arial", 18, "bold")
)
heading.grid(row=0, column=0, columnspan=2, pady=20)


# Student ID
id_label = tk.Label(root, text="Student ID:")
id_label.grid(row=1, column=0, sticky="w", padx=15, pady=8)

id_entry = tk.Entry(root)
id_entry.grid(row=1, column=1, padx=15, pady=8)


# Name
name_label = tk.Label(root, text="Name:")
name_label.grid(row=2, column=0, sticky="w", padx=15, pady=8)

name_entry = tk.Entry(root)
name_entry.grid(row=2, column=1, padx=15, pady=8)


# Department
department_label = tk.Label(root, text="Department:")
department_label.grid(row=3, column=0, sticky="w", padx=15, pady=8)

department_entry = tk.Entry(root)
department_entry.grid(row=3, column=1, padx=15, pady=8)


# Semester
semester_label = tk.Label(root, text="Semester:")
semester_label.grid(row=4, column=0, sticky="w", padx=15, pady=8)

semester_entry = tk.Entry(root)
semester_entry.grid(row=4, column=1, padx=15, pady=8)


# Save button
save_button = tk.Button(
    root,
    text="Save",
    width=10,
    command=save_data
)
save_button.grid(row=5, column=0, pady=20)


# Clear button
clear_button = tk.Button(
    root,
    text="Clear",
    width=10,
    command=clear_data
)
clear_button.grid(row=5, column=1, pady=20)


# Run the application
root.mainloop()