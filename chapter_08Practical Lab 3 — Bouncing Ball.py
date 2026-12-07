
import tkinter as tk

# Create the main window
root = tk.Tk()
root.title("Bouncing Ball Animation")
root.geometry("600x450")

# Create canvas
canvas = tk.Canvas(root, width=580, height=330, bg="white")
canvas.pack(pady=10)

# Ball properties
radius = 20
x, y = 100, 100
dx, dy = 4, 3
speed = 20
running = False
after_id = None

# Draw the ball
ball = canvas.create_oval(
    x - radius, y - radius,
    x + radius, y + radius,
    fill="blue"
)

def animate():
    global dx, dy, after_id

    if not running:
        return

    # Move the ball using dx and dy
    canvas.move(ball, dx, dy)

    # Get the current ball position
    x1, y1, x2, y2 = canvas.coords(ball)

    # Reverse horizontal velocity at boundaries
    if x1 <= 0 or x2 >= canvas.winfo_width():
        dx = -dx

    # Reverse vertical velocity at boundaries
    if y1 <= 0 or y2 >= canvas.winfo_height():
        dy = -dy

    # Schedule the next animation frame
    after_id = root.after(speed, animate)

def start():
    global running
    if not running:
        running = True
        animate()

def pause():
    global running, after_id
    running = False

    if after_id is not None:
        root.after_cancel(after_id)
        after_id = None

def reset():
    global x, y, dx, dy, running, after_id

    pause()

    # Return the ball to its starting position
    canvas.coords(
        ball,
        100 - radius, 100 - radius,
        100 + radius, 100 + radius
    )

    x, y = 100, 100
    dx, dy = 4, 3

def faster():
    global speed
    speed = max(1, speed - 5)

def slower():
    global speed
    speed += 5

# Create control buttons
buttons = tk.Frame(root)
buttons.pack(pady=5)

tk.Button(buttons, text="Start", command=start).pack(side="left", padx=4)
tk.Button(buttons, text="Pause", command=pause).pack(side="left", padx=4)
tk.Button(buttons, text="Reset", command=reset).pack(side="left", padx=4)
tk.Button(buttons, text="Faster", command=faster).pack(side="left", padx=4)
tk.Button(buttons, text="Slower", command=slower).pack(side="left", padx=4)

root.mainloop()