
import tkinter as tk
import random
import math

# ================= MAIN WINDOW =================
root = tk.Tk()
root.title("Catch the Star - Mini Game")
root.geometry("750x620")
root.resizable(False, False)

# ================= FRAMES =================
title_frame = tk.Frame(root, pady=8)
title_frame.pack()

canvas_frame = tk.Frame(root, padx=10, pady=5)
canvas_frame.pack()

controls_frame = tk.Frame(root, pady=8)
controls_frame.pack()

status_frame = tk.Frame(root, padx=10, pady=5)
status_frame.pack(fill="x")

tk.Label(
    title_frame,
    text="CATCH THE STAR",
    font=("Arial", 18, "bold"),
    fg="navy"
).pack()

# ================= CANVAS =================
WIDTH = 700
HEIGHT = 400

canvas = tk.Canvas(
    canvas_frame,
    width=WIDTH,
    height=HEIGHT,
    bg="#f0f8ff",
    highlightthickness=2,
    highlightbackground="gray"
)
canvas.pack()

# ================= PLAYER =================
PLAYER_SIZE = 30
PLAYER_STEP = 15

player_x = 60
player_y = 180

player = canvas.create_rectangle(
    player_x, player_y,
    player_x + PLAYER_SIZE, player_y + PLAYER_SIZE,
    fill="blue",
    outline="darkblue",
    width=2,
    tags=("player", "movable")
)

# ================= MOVING BALL =================
BALL_RADIUS = 18
ball_x = 300
ball_y = 150
dx = 4
dy = 3

ball = canvas.create_oval(
    ball_x - BALL_RADIUS, ball_y - BALL_RADIUS,
    ball_x + BALL_RADIUS, ball_y + BALL_RADIUS,
    fill="tomato",
    outline="darkred",
    tags=("ball", "moving")
)

# ================= STAR TARGET =================
STAR_RADIUS = 15
star_x = 520
star_y = 200

star = canvas.create_text(
    star_x, star_y,
    text="★",
    font=("Arial", 30),
    fill="orange",
    tags=("target", "star")
)

# Bonus object
bonus = canvas.create_oval(
    590, 70, 620, 100,
    fill="limegreen",
    outline="darkgreen",
    tags=("bonus", "target")
)

# ================= GAME VARIABLES =================
score = 0
running = False
after_id = None
dragging_player = False

# ================= STATUS FRAME =================
score_label = tk.Label(
    status_frame,
    text="Score: 0",
    font=("Arial", 12, "bold")
)
score_label.pack(anchor="w")

position_label = tk.Label(
    status_frame,
    text="Player X: 60, Y: 180"
)
position_label.pack(anchor="w")

status_label = tk.Label(
    status_frame,
    text="Status: Paused",
    fg="darkred"
)
status_label.pack(anchor="w")


# ================= STATUS HANDLER =================
def update_status():
    coords = canvas.coords(player)

    if len(coords) == 4:
        px = int(coords[0])
        py = int(coords[1])

        position_label.config(
            text=f"Player X: {px}, Y: {py} | "
                 f"Ball velocity: ({dx}, {dy})"
        )

    score_label.config(text=f"Score: {score}")

    if running:
        status_label.config(text="Status: Running", fg="green")
    else:
        status_label.config(text="Status: Paused", fg="darkred")


# ================= PLAYER MOVEMENT =================
def move_player(event):
    global player_x, player_y

    if event.keysym == "Left":
        player_x -= PLAYER_STEP
    elif event.keysym == "Right":
        player_x += PLAYER_STEP
    elif event.keysym == "Up":
        player_y -= PLAYER_STEP
    elif event.keysym == "Down":
        player_y += PLAYER_STEP

    # Keep player inside the canvas
    player_x = max(0, min(player_x, WIDTH - PLAYER_SIZE))
    player_y = max(0, min(player_y, HEIGHT - PLAYER_SIZE))

    canvas.coords(
        player,
        player_x, player_y,
        player_x + PLAYER_SIZE,
        player_y + PLAYER_SIZE
    )

    check_player_collision()
    update_status()


# ================= COLLISION DETECTION =================
def check_player_collision():
    global score

    player_box = canvas.bbox(player)

    # Check collision with the star
    star_box = canvas.bbox(star)

    if player_box and star_box:
        if boxes_overlap(player_box, star_box):
            score += 1
            move_star()

    # Check collision with the bonus
    bonus_box = canvas.bbox(bonus)

    if player_box and bonus_box:
        if boxes_overlap(player_box, bonus_box):
            score += 3
            move_bonus()

    update_status()


def boxes_overlap(a, b):
    return (
        a[0] < b[2] and
        a[2] > b[0] and
        a[1] < b[3] and
        a[3] > b[1]
    )


# ================= TARGET MOVEMENT =================
def move_star():
    global star_x, star_y

    star_x = random.randint(30, WIDTH - 30)
    star_y = random.randint(30, HEIGHT - 30)

    canvas.coords(star, star_x, star_y)


def move_bonus():
    x = random.randint(20, WIDTH - 20)
    y = random.randint(20, HEIGHT - 20)

    canvas.coords(
        bonus,
        x - 15, y - 15,
        x + 15, y + 15
    )


# ================= MOUSE INTERACTION =================
def click_target(event):
    global score

    # Find Canvas objects at the clicked location
    items = canvas.find_overlapping(
        event.x, event.y, event.x, event.y
    )

    if star in items:
        score += 1
        move_star()

    elif bonus in items:
        score += 3
        move_bonus()

    update_status()


def start_drag(event):
    global dragging_player
    items = canvas.find_overlapping(
        event.x, event.y, event.x, event.y
    )

    if player in items:
        dragging_player = True


def drag_player(event):
    global player_x, player_y

    if not dragging_player:
        return

    player_x = max(0, min(event.x - PLAYER_SIZE // 2,
                          WIDTH - PLAYER_SIZE))
    player_y = max(0, min(event.y - PLAYER_SIZE // 2,
                          HEIGHT - PLAYER_SIZE))

    canvas.coords(
        player,
        player_x, player_y,
        player_x + PLAYER_SIZE,
        player_y + PLAYER_SIZE
    )

    check_player_collision()
    update_status()


def stop_drag(event):
    global dragging_player
    dragging_player = False


canvas.bind("<Button-1>", click_target)
canvas.bind("<ButtonPress-1>", start_drag)
canvas.bind("<B1-Motion>", drag_player)
canvas.bind("<ButtonRelease-1>", stop_drag)


# ================= ANIMATION =================
def animate():
    global dx, dy, after_id

    if not running:
        return

    canvas.move(ball, dx, dy)

    x1, y1, x2, y2 = canvas.coords(ball)

    # Left and right boundary detection
    if x1 <= 0:
        canvas.move(ball, -x1, 0)
        dx = abs(dx)
    elif x2 >= WIDTH:
        canvas.move(ball, WIDTH - x2, 0)
        dx = -abs(dx)

    # Top and bottom boundary detection
    x1, y1, x2, y2 = canvas.coords(ball)

    if y1 <= 0:
        canvas.move(ball, 0, -y1)
        dy = abs(dy)
    elif y2 >= HEIGHT:
        canvas.move(ball, 0, HEIGHT - y2)
        dy = -abs(dy)

    # Schedule the next animation frame
    after_id = root.after(20, animate)
    update_status()


# ================= GAME CONTROLS =================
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
    global score, player_x, player_y
    global dx, dy, running, after_id

    pause_game()

    score = 0
    player_x = 60
    player_y = 180
    dx = 4
    dy = 3

    canvas.coords(
        player,
        player_x, player_y,
        player_x + PLAYER_SIZE,
        player_y + PLAYER_SIZE
    )

    canvas.coords(
        ball,
        300 - BALL_RADIUS, 150 - BALL_RADIUS,
        300 + BALL_RADIUS, 150 + BALL_RADIUS
    )

    canvas.coords(star, 520, 200)
    canvas.coords(bonus, 590, 70, 620, 100)

    update_status()


# ================= CONTROL BUTTONS =================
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

# Four keyboard controls
root.bind_all("<Left>", move_player)
root.bind_all("<Right>", move_player)
root.bind_all("<Up>", move_player)
root.bind_all("<Down>", move_player)

update_status()
root.mainloop()