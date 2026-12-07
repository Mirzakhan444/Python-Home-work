
import tkinter as tk

# Create the main window
root = tk.Tk()
root.title("Player Movement")
root.geometry("600x450")

# Canvas settings
canvas_width = 500
canvas_height = 350
player_size = 30

canvas = tk.Canvas(
    root,
    width=canvas_width,
    height=canvas_height,
    bg="white"
)
canvas.pack(pady=10)

# Initial player position
start_x = 100
start_y = 100

x = start_x
y = start_y

normal_speed = 10
fast_speed = 20

# Create the player rectangle
player = canvas.create_rectangle(
    x, y,
    x + player_size, y + player_size,
    fill="blue"
)

# Display coordinates
coordinate_label = tk.Label(root, text="")
coordinate_label.pack()

def update_coordinates():
    global x, y
    coordinate_label.config(
        text=f"X: {x}   Y: {y}"
    )

def move_player(event):
    global x, y

    # Determine movement speed
    speed = fast_speed if event.state & 0x0001 else normal_speed

    # Get current player position
    x1, y1, x2, y2 = canvas.coords(player)

    # Arrow-key movement
    if event.keysym == "Left":
        x1 -= speed
        x2 -= speed

    elif event.keysym == "Right":
        x1 += speed
        x2 += speed

    elif event.keysym == "Up":
        y1 -= speed
        y2 -= speed

    elif event.keysym == "Down":
        y1 += speed
        y2 += speed

    # Keep player inside canvas boundaries
    x1 = max(0, min(x1, canvas_width - player_size))
    y1 = max(0, min(y1, canvas_height - player_size))

    # Update player position
    canvas.coords(
        player,
        x1, y1,
        x1 + player_size, y1 + player_size
    )

    # Update displayed coordinates
    x, y = int(x1), int(y1)
    update_coordinates()

def reset_player(event=None):
    global x, y

    x = start_x
    y = start_y

    canvas.coords(
        player,
        x, y,
        x + player_size, y + player_size
    )

    update_coordinates()

# Bind keyboard controls
root.bind("<Left>", move_player)
root.bind("<Right>", move_player)
root.bind("<Up>", move_player)
root.bind("<Down>", move_player)
root.bind("<r>", reset_player)
root.bind("<R>", reset_player)

# Set initial coordinate display
update_coordinates()

# Give keyboard focus to the window
root.focus_set()

root.mainloop()