import tkinter as tk

# Create the main window
root = tk.Tk()
root.title("Calculator Layout")
root.geometry("350x450")
root.minsize(300, 400)

# ---------------- DISPLAY ----------------

display = tk.Entry(
    root,
    font=("Arial", 24),
    justify="right"
)

# Make the display span all 4 columns
display.grid(
    row=0,
    column=0,
    columnspan=4,
    padx=10,
    pady=15,
    sticky="ew"
)


# ---------------- BUTTONS ----------------

# Calculator buttons
buttons = [
    ("7", 1, 0),
    ("8", 1, 1),
    ("9", 1, 2),
    ("/", 1, 3),

    ("4", 2, 0),
    ("5", 2, 1),
    ("6", 2, 2),
    ("*", 2, 3),

    ("1", 3, 0),
    ("2", 3, 1),
    ("3", 3, 2),
    ("-", 3, 3),

    ("0", 4, 0),
    ("C", 4, 1),
    ("=", 4, 2),
    ("+", 4, 3)
]


# Create the buttons
for text, row, column in buttons:
    button = tk.Button(
        root,
        text=text,
        font=("Arial", 18),
        width=5,
        height=2
    )
    button.grid(
        row=row,
        column=column,
        padx=5,
        pady=5,
        sticky="nsew"
    )


# ---------------- EXPANDING COLUMNS ----------------

# Make all 4 columns expand evenly
for column in range(4):
    root.grid_columnconfigure(column, weight=1)

# Make keypad rows expand as well
for row in range(1, 5):
    root.grid_rowconfigure(row, weight=1)


# Start the application
root.mainloop()