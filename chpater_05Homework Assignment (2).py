import tkinter as tk

# Create the root window
root = tk.Tk()
root.title("Advanced Programming Lab")

# Set initial size and minimum size
root.geometry("500x300")
root.minsize(400, 250)

# Add a heading label
heading = tk.Label(
    root,
    text="Advanced Programming Lab",
    font=("Arial", 20, "bold")
)
heading.pack(pady=20)

# Add three buttons
button1 = tk.Button(root, text="Button 1")
button2 = tk.Button(root, text="Button 2")
button3 = tk.Button(root, text="Button 3")

# Pack buttons with padding
button1.pack(pady=5)
button2.pack(pady=5)
button3.pack(pady=5)

# Make one region fill horizontally
entry = tk.Entry(root)
entry.pack(fill="x", padx=20, pady=15)

# Start the application
# The window can be closed normally using its window controls.
root.mainloop()