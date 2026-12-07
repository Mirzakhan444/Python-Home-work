import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk


# ==========================================
# MAIN WINDOW
# ==========================================

root = tk.Tk()
root.title("Contact Form")
root.geometry("650x600")
root.minsize(500, 500)

root.columnconfigure(0, weight=1)
root.rowconfigure(1, weight=1)


# ==========================================
# FRAME 1: HEADER
# ==========================================

header_frame = tk.Frame(
    root,
    bg="#2c3e50",
    padx=20,
    pady=15
)

header_frame.grid(
    row=0,
    column=0,
    sticky="ew"
)

header_frame.columnconfigure(1, weight=1)


# Logo
try:
    logo_image = Image.open(
        r"C:\Users\dell\Desktop\pic\profile.png.png"
    )

    logo_image = logo_image.resize((50, 50))

    logo_photo = ImageTk.PhotoImage(logo_image)

    logo_label = tk.Label(
        header_frame,
        image=logo_photo,
        bg="#2c3e50"
    )

    logo_label.grid(
        row=0,
        column=0,
        padx=10
    )

except:
    logo_label = tk.Label(
        header_frame,
        text="LOGO",
        font=("Arial", 12, "bold"),
        fg="white",
        bg="#2c3e50"
    )

    logo_label.grid(
        row=0,
        column=0,
        padx=10
    )


# Header title
title_label = tk.Label(
    header_frame,
    text="Contact Form",
    font=("Arial", 22, "bold"),
    fg="white",
    bg="#2c3e50"
)

title_label.grid(
    row=0,
    column=1,
    sticky="w",
    padx=10
)


# ==========================================
# FRAME 2: MAIN CONTENT
# ==========================================

main_frame = tk.Frame(
    root,
    padx=30,
    pady=20
)

main_frame.grid(
    row=1,
    column=0,
    sticky="nsew"
)

main_frame.columnconfigure(0, weight=1)
main_frame.rowconfigure(3, weight=1)


# ==========================================
# FRAME 3: CONTACT INFORMATION
# ==========================================

info_frame = tk.LabelFrame(
    main_frame,
    text="Contact Information",
    font=("Arial", 11, "bold"),
    padx=15,
    pady=15
)

info_frame.grid(
    row=0,
    column=0,
    sticky="ew",
    pady=10
)

info_frame.columnconfigure(1, weight=1)


# Name
name_label = tk.Label(
    info_frame,
    text="Name:"
)

name_label.grid(
    row=0,
    column=0,
    sticky="w",
    padx=5,
    pady=5
)

name_entry = tk.Entry(
    info_frame
)

name_entry.grid(
    row=0,
    column=1,
    sticky="ew",
    padx=5,
    pady=5
)


# Email
email_label = tk.Label(
    info_frame,
    text="Email:"
)

email_label.grid(
    row=1,
    column=0,
    sticky="w",
    padx=5,
    pady=5
)

email_entry = tk.Entry(
    info_frame
)

email_entry.grid(
    row=1,
    column=1,
    sticky="ew",
    padx=5,
    pady=5
)


# Subject
subject_label = tk.Label(
    info_frame,
    text="Subject:"
)

subject_label.grid(
    row=2,
    column=0,
    sticky="w",
    padx=5,
    pady=5
)

subject_entry = tk.Entry(
    info_frame
)

subject_entry.grid(
    row=2,
    column=1,
    sticky="ew",
    padx=5,
    pady=5
)


# ==========================================
# FRAME 4: MESSAGE
# ==========================================

message_frame = tk.LabelFrame(
    main_frame,
    text="Message",
    font=("Arial", 11, "bold"),
    padx=15,
    pady=15
)

message_frame.grid(
    row=1,
    column=0,
    sticky="nsew",
    pady=10
)

message_frame.columnconfigure(0, weight=1)
message_frame.rowconfigure(0, weight=1)


# Message Text widget
message_text = tk.Text(
    message_frame,
    height=8,
    wrap="word",
    font=("Arial", 11)
)

message_text.grid(
    row=0,
    column=0,
    sticky="nsew"
)


# ==========================================
# FRAME 5: STATUS
# ==========================================

status_frame = tk.Frame(
    main_frame
)

status_frame.grid(
    row=2,
    column=0,
    sticky="ew",
    pady=5
)

status_label = tk.Label(
    status_frame,
    text="Please fill in all fields.",
    fg="gray",
    font=("Arial", 9)
)

status_label.pack(
    anchor="w"
)


# ==========================================
# VALIDATION FUNCTION
# ==========================================

def check_form():
    name = name_entry.get().strip()
    email = email_entry.get().strip()
    subject = subject_entry.get().strip()
    message = message_text.get("1.0", tk.END).strip()

    if name and email and subject and message:
        send_button.config(
            state="normal"
        )

        status_label.config(
            text="Form is valid. You can send the message.",
            fg="green"
        )

    else:
        send_button.config(
            state="disabled"
        )

        status_label.config(
            text="Please complete all fields.",
            fg="red"
        )


# ==========================================
# SEND FUNCTION
# ==========================================

def send_message():
    name = name_entry.get().strip()
    email = email_entry.get().strip()
    subject = subject_entry.get().strip()
    message = message_text.get("1.0", tk.END).strip()

    if not name or not email or not subject or not message:
        status_label.config(
            text="Please complete all fields.",
            fg="red"
        )
        return

    messagebox.showinfo(
        "Message Sent",
        "Your message has been sent successfully."
    )

    status_label.config(
        text="Message sent successfully!",
        fg="green"
    )


# ==========================================
# CLEAR FUNCTION
# ==========================================

def clear_form():
    name_entry.delete(0, tk.END)
    email_entry.delete(0, tk.END)
    subject_entry.delete(0, tk.END)
    message_text.delete("1.0", tk.END)

    send_button.config(
        state="disabled"
    )

    status_label.config(
        text="Form cleared.",
        fg="blue"
    )


# ==========================================
# FRAME 6: BUTTONS
# ==========================================

button_frame = tk.Frame(
    root,
    padx=30,
    pady=15
)

button_frame.grid(
    row=2,
    column=0,
    sticky="ew"
)

button_frame.columnconfigure(0, weight=1)
button_frame.columnconfigure(1, weight=1)
button_frame.columnconfigure(2, weight=1)


# Check Button
check_button = tk.Button(
    button_frame,
    text="Check",
    font=("Arial", 11, "bold"),
    bg="#3498db",
    fg="white",
    padx=20,
    pady=8,
    command=check_form
)

check_button.grid(
    row=0,
    column=0,
    sticky="ew",
    padx=5
)


# Send Button
send_button = tk.Button(
    button_frame,
    text="Send",
    font=("Arial", 11, "bold"),
    bg="#27ae60",
    fg="white",
    padx=20,
    pady=8,
    state="disabled",
    command=send_message
)

send_button.grid(
    row=0,
    column=1,
    sticky="ew",
    padx=5
)


# Clear Button
clear_button = tk.Button(
    button_frame,
    text="Clear",
    font=("Arial", 11, "bold"),
    bg="#e67e22",
    fg="white",
    padx=20,
    pady=8,
    command=clear_form
)

clear_button.grid(
    row=0,
    column=2,
    sticky="ew",
    padx=5
)


# ==========================================
# START APPLICATION
# ==========================================

root.mainloop()