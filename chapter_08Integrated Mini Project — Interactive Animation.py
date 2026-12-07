
import tkinter as tk
import math

# ---------------- Main Window ----------------
root = tk.Tk()
root.title("Canvas Mini Game")
root.geometry("700x560")
root.resizable(False, False)

# ---------------- Frames ----------------
canvas_frame = tk.Frame(root, padx=10, pady=10)
canvas_frame.pack()

controls_frame = tk.Frame(root, pady=5)
controls_frame.pack()

status_frame = tk.Frame(root, padx=10, pady=10)
status_frame.pack(fill="x")

# ---------------- Canvas ----------------
WIDTH = 660
HEIGHT = 380

canvas = tk.Canvas(
    canvas_frame,
    width=WIDTH,
    height=HEIGHT,
    bg="white",
    highlightthickness=1,
    highlightbackground="gray"
)
canvas.pack()

# ---------------- Player ----------------
PLAYER_SIZE = 30
player_x = 60
player_y = 60
PLAYER_SPEED = 10

player = canvas.create_rectangle(
    player_x, player_y,
    player_x + PLAYER_SIZE,
    player_y + PLAYER_SIZE,
    fill="blue",
    outline="darkblue"
)

# ---------------- Automatic Ball ----------------
BALL_RADIUS = 15
ball_x = 250
ball_y = 180
dx = 4
dy = 3

ball = canvas.create_oval(
    ball_x - BALL_RADIUS,
    ball_y - BALL_RADIUS,
    ball_x + BALL_RADIUS,
    ball_y + BALL_RADIUS,
    fill="red",
    outline="darkred"
)

# ---------------- Target ----------------
target = None
target_x = None
target_y = None
dragging_target = False

# ---------------- Game State ----------------
running = False
after_id = None

# ---------------- Status Display ----------------
status_label = tk.Label(
    status_frame,
    text="Status: Paused",
    font=("Arial", 11, "bold")
)
status_label.pack(anchor="w")

coordinates_label = tk.Label(
    status_frame,
    text="Player: X=60, Y=60 | Ball: X=250, Y=180"
)
coordinates_label.pack(anchor="w")

speed_label = tk.Label(
    status_frame,
    text="Player speed: 10 | Ball speed: 5.0"
)
speed_label.pack(anchor="w")


def update_status():
    px1, py1, px2, py2 = canvas.coords(player)
    bx1, by1, bx2, by2 = canvas.coords(ball)

    px = int((px1 + px2) / 2)
    py = int((py1 + py2) / 2)
    bx = int((bx1 + bx2) / 2)
    by = int((by1 + by2) / 2)

    coordinates_label.config(
        text=f"Player: X={px}, Y={py} | Ball: X={bx}, Y={by}"
    )

    ball_speed = math.sqrt(dx**2 + dy**2)

    speed_label.config(
        text=f"Player speed: {PLAYER_SPEED} | "
             f"Ball speed: {ball_speed:.1f}"
    )

    status_label.config(
        text="Status: Running" if running else "Status: Paused"
    )


# ---------------- Arrow Key Movement ----------------
def move_player(event):
    global player_x, player_y

    if event.keysym == "Left":
        player_x -= PLAYER_SPEED
    elif event.keysym == "Right":
        player_x += PLAYER_SPEED
    elif event.keysym == "Up":
        player_y -= PLAYER_SPEED
    elif event.keysym == "Down":
        player_y += PLAYER_SPEED

    # Keep the player inside the canvas
    player_x = max(0, min(player_x, WIDTH - PLAYER_SIZE))
    player_y = max(0, min(player_y, HEIGHT - PLAYER_SIZE))

    canvas.coords(
        player,
        player_x, player_y,
        player_x + PLAYER_SIZE,
        player_y + PLAYER_SIZE
    )

    update_status()


# ---------------- Mouse Target Interaction ----------------
def canvas_click(event):
    global target, target_x, target_y, dragging_target

    target_x = max(10, min(event.x, WIDTH - 10))
    target_y = max(10, min(event.y, HEIGHT - 10))

    # If clicking an existing target, begin dragging it
    if target is not None:
        distance = math.hypot(
            event.x - target_x,
            event.y - target_y
        )

        # Check actual target position
        coords = canvas.coords(target)
        center_x = (coords[0] + coords[2]) / 2
        center_y = (coords[1] + coords[3]) / 2

        distance = math.hypot(
            event.x - center_x,
            event.y - center_y
        )

        if distance <= 20:
            dragging_target = True
            return

    # Otherwise, create or move the target to the clicked location
    if target is None:
        target = canvas.create_oval(
            target_x - 10, target_y - 10,
            target_x + 10, target_y + 10,
            fill="green",
            outline="darkgreen",
            width=2
        )
    else:
        canvas.coords(
            target,
            target_x - 10, target_y - 10,
            target_x + 10, target_y + 10
        )

    dragging_target = True


def drag_target(event):
    global target_x, target_y

    if not dragging_target or target is None:
        return

    target_x = max(10, min(event.x, WIDTH - 10))
    target_y = max(10, min(event.y, HEIGHT - 10))

    canvas.coords(
        target,
        target_x - 10, target_y - 10,
        target_x + 10, target_y + 10
    )


def stop_drag(event):
    global dragging_target
    dragging_target = False


canvas.bind("<Button-1>", canvas_click)
canvas.bind("<B1-Motion>", drag_target)
canvas.bind("<ButtonRelease-1>", stop_drag)

# ---------------- Animation ----------------
def animate():
    global dx, dy, after_id

    if not running:
        return

    canvas.move(ball, dx, dy)

    x1, y1, x2, y2 = canvas.coords(ball)

    # Horizontal boundary detection
    if x1 <= 0:
        canvas.move(ball, -x1, 0)
        dx = abs(dx)
    elif x2 >= WIDTH:
        canvas.move(ball, WIDTH - x2, 0)
        dx = -abs(dx)

    # Vertical boundary detection
    x1, y1, x2, y2 = canvas.coords(ball)

    if y1 <= 0:
        canvas.move(ball, 0, -y1)
        dy = abs(dy)
    elif y2 >= HEIGHT:
        canvas.move(ball, 0, HEIGHT - y2)
        dy = -abs(dy)

    update_status()

    # Schedule the next frame
    after_id = root.after(20, animate)


# ---------------- Start / Pause / Reset ----------------
def start_game():
    global running

    if not running:
        running = True
        update_status()
        animate()


def pause_game():
    global running, after_id

    running = False

    if after_id is not None:
        root.after_cancel(after_id)
        after_id = None

    update_status()


def reset_game():
    global player_x, player_y
    global dx, dy, running, after_id
    global target, target_x, target_y, dragging_target

    pause_game()

    # Reset player
    player_x = 60
    player_y = 60

    canvas.coords(
        player,
        player_x, player_y,
        player_x + PLAYER_SIZE,
        player_y + PLAYER_SIZE
    )

    # Reset automatic ball
    canvas.coords(
        ball,
        250 - BALL_RADIUS, 180 - BALL_RADIUS,
        250 + BALL_RADIUS, 180 + BALL_RADIUS
    )
    dx = 4
    dy = 3

    # Remove target
    if target is not None:
        canvas.delete(target)

    target = None
    target_x = None
    target_y = None
    dragging_target = False

    update_status()


# ---------------- Control Buttons ----------------
tk.Button(
    controls_frame,
    text="Start",
    width=12,
    command=start_game
).pack(side="left", padx=5)

tk.Button(
    controls_frame,
    text="Pause",
    width=12,
    command=pause_game
).pack(side="left", padx=5)

tk.Button(
    controls_frame,
    text="Reset",
    width=12,
    command=reset_game
).pack(side="left", padx=5)

# Keyboard bindings
root.bind_all("<Left>", move_player)
root.bind_all("<Right>", move_player)
root.bind_all("<Up>", move_player)
root.bind_all("<Down>", move_player)

update_status()
root.mainloop()