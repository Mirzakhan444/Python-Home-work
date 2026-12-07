import tkinter as tk

# Create the main window
root = tk.Tk()
root.title("Nested Frames Example")
root.geometry("500x300")
root.minsize(400, 250)

# ---------------- HEADER ----------------
header = tk.Frame(root, bg="darkblue", height=60)
header.pack(fill="x", padx=10, pady=5)

header_label = tk.Label(
    header,
    text="Advanced Programming Lab",
    bg="darkblue",
    fg="white",
    font=("Arial", 18, "bold")
)
header_label.pack(pady=15)


# ---------------- CONTENT ----------------
content = tk.Frame(root, bg="lightgray")
content.pack(fill="both", expand=True, padx=10, pady=5)

# Configure column 1 to expand
content.grid_columnconfigure(1, weight=1)

# Name label
name_label = tk.Label(content, text="Name:", bg="lightgray")
name_label.grid(row=0, column=0, padx=10, pady=20)

# Entry expands horizontally
name_entry = tk.Entry(content)
name_entry.grid(
    row=0,
    column=1,
    padx=10,
    pady=20,
    sticky="ew"
)

# Department label
department_label = tk.Label(content, text="Department:", bg="lightgray")
department_label.grid(row=1, column=0, padx=10, pady=10)

# Department entry
department_entry = tk.Entry(content)
department_entry.grid(
    row=1,
    column=1,
    padx=10,
    pady=10,
    sticky="ew"
)


# ---------------- FOOTER ----------------
footer = tk.Frame(root, bg="darkgray", height=50)
footer.pack(fill="x", padx=10, pady=5)

footer_label = tk.Label(
    footer,
    text="© Advanced Programming Lab",
    bg="darkgray",
    fg="white"
)
footer_label.pack(pady=10)


# Run the application
root.mainloop()