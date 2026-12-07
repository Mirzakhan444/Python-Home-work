
import tkinter as tk
import random

# Create the main window
root = tk.Tk()
root.title("Catch the Ball Game")
root.geometry("600x500")

# Canvas settings
WIDTH = 580
HEIGHT = 400
RADIUS = 20

canvas = tk.Canvas(
    root,
    width=WIDTH,
    height=HEIGHT,
    bg="white"
)
canvas.pack(pady=10)

# Score and speed
score = 0
speed = 5
dx = 4
dy = 3

# Create the ball
x = 100
y = 100

ball = canvas.create_oval(
    x - RADIUS, y - RADIUS,
    x + RADIUS, y + RADIUS,
    fill="red",
    outline="darkred",
    tags="ball"
)

# Score label
score_label = tk.Label(
    root,
    text="Score: 0",
    font=("Arial", 16, "bold")
)
score_label.pack()

# Speed label
speed_label = tk.Label(
    root,
    text="Speed: 5",
    font=("Arial", 12)
)
speed_label.pack()

# Move the ball automatically
def move_ball():
    global dx, dy

    canvas.move(ball, dx, dy)

    x1, y1, x2, y2 = canvas.coords(ball)

    # Bounce from left and right boundaries
    if x1 <= 0:
        canvas.move(ball, -x1, 0)
        dx = abs(dx)
    elif x2 >= WIDTH:
        canvas.move(ball, WIDTH - x2, 0)
        dx = -abs(dx)

    # Bounce from top and bottom boundaries
    x1, y1, x2, y2 = canvas.coords(ball)

    if y1 <= 0:
        canvas.move(ball, 0, -y1)
        dy = abs(dy)
    elif y2 >= HEIGHT:
        canvas.move(ball, 0, HEIGHT - y2)
        dy = -abs(dy)

    # Schedule the next movement
    root.after(20, move_ball)

# Handle successful ball clicks
def catch_ball(event):
    global score, dx, dy

    score += 1

    # Update score
    score_label.config(text=f"Score: {score}")

    # Increase speed after every three clicks
    if score % 3 == 0:
        if dx > 0:
            dx += 1
        else:
            dx -= 1

        if dy > 0:
            dy += 1
        else:
            dy -= 1

        speed_label.config(
            text=f"Speed: {(dx**2 + dy**2)**0.5:.1f}"
        )

    # Move the ball to a random new position
    new_x = random.randint(RADIUS, WIDTH - RADIUS)
    new_y = random.randint(RADIUS, HEIGHT - RADIUS)

    canvas.coords(
        ball,
        new_x - RADIUS, new_y - RADIUS,
        new_x + RADIUS, new_y + RADIUS
    )

# Bind clicks directly to the ball
canvas.tag_bind(ball, "<Button-1>", catch_ball)

# Start animation
move_ball()

root.mainloop()