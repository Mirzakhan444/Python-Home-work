
import tkinter as tk

# Create the main window
root = tk.Tk()
root.title("Simple Paint Application")
root.geometry("700x550")

# Brush size variable
brush_size = tk.IntVar(value=5)

# Create the canvas
canvas = tk.Canvas(
    root,
    width=680,
    height=400,
    bg="white",
    cursor="cross"
)
canvas.pack(pady=10)

# Display mouse coordinates
coordinate_label = tk.Label(root, text="X: 0, Y: 0")
coordinate_label.pack()

def update_coordinates(event):
    coordinate_label.config(
        text=f"X: {event.x}, Y: {event.y}"
    )

def draw(event):
    size = brush_size.get()

    # Draw a small circle at the mouse position
    canvas.create_oval(
        event.x - size,
        event.y - size,
        event.x + size,
        event.y + size,
        fill="black",
        outline="black"
    )

def erase(event):
    # Find marks near the mouse position
    radius = 15
    items = canvas.find_overlapping(
        event.x - radius,
        event.y - radius,
        event.x + radius,
        event.y + radius
    )

    # Remove the nearby marks
    for item in items:
        canvas.delete(item)

def clear_canvas():
    canvas.delete("all")

def change_brush(value):
    brush_size.set(int(float(value)))

# Bind mouse events
canvas.bind("<B1-Motion>", draw)
canvas.bind("<Motion>", update_coordinates)
canvas.bind("<Button-3>", erase)
canvas.bind("<B3-Motion>", erase)

# Controls
controls = tk.Frame(root)
controls.pack(pady=10)

tk.Label(controls, text="Brush Size:").pack(side="left", padx=5)

brush_slider = tk.Scale(
    controls,
    from_=1,
    to=20,
    orient="horizontal",
    variable=brush_size,
    command=change_brush
)
brush_slider.pack(side="left", padx=5)

tk.Button(
    controls,
    text="Clear Canvas",
    command=clear_canvas
).pack(side="left", padx=10)

root.mainloop()