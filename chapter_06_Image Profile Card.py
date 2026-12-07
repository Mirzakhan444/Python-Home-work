import tkinter as tk
from PIL import Image, ImageTk

# Main window
root = tk.Tk()
root.title("Profile Card")
root.geometry("400x500")
root.configure(bg="lightgray")


# =========================
# PROFILE CARD
# =========================

profile_frame = tk.Frame(
    root,
    bg="white",
    padx=30,
    pady=30
)

profile_frame.pack(padx=30, pady=30)


# =========================
# PHOTO
# =========================

image = Image.open(
    r"C:\Users\dell\Desktop\pic\profile.png.png"
)

image = image.resize((150, 150))

photo_image = ImageTk.PhotoImage(image)

photo_label = tk.Label(
    profile_frame,
    image=photo_image,
    bg="white"
)

photo_label.pack(pady=10)


# =========================
# NAME
# =========================

name_label = tk.Label(
    profile_frame,
    text="Your Name",
    font=("Arial", 18, "bold"),
    bg="white"
)

name_label.pack(pady=5)


# =========================
# DEPARTMENT
# =========================

department_label = tk.Label(
    profile_frame,
    text="Computer Science",
    font=("Arial", 12),
    bg="white"
)

department_label.pack(pady=5)


# =========================
# EMAIL
# =========================

email_label = tk.Label(
    profile_frame,
    text="your@email.com",
    font=("Arial", 11),
    bg="white"
)

email_label.pack(pady=5)


# =========================
# BUTTONS
# =========================

button_frame = tk.Frame(
    profile_frame,
    bg="white"
)

button_frame.pack(pady=20)


edit_button = tk.Button(
    button_frame,
    text="Edit",
    font=("Arial", 11),
    padx=20,
    pady=5
)

edit_button.pack(side="left", padx=5)


close_button = tk.Button(
    button_frame,
    text="Close",
    font=("Arial", 11),
    padx=20,
    pady=5,
    command=root.destroy
)

close_button.pack(side="left", padx=5)


# Keep image reference alive
root.photo_image = photo_image


# Run the application
root.mainloop()