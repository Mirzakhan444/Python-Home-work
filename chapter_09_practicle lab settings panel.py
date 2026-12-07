
import tkinter as tk
from tkinter import ttk, messagebox

# Create main window
root = tk.Tk()
root.title("Notification Settings")
root.geometry("500x600")
root.resizable(False, False)

# ================= VARIABLES =================
email_var = tk.BooleanVar(value=True)
sms_var = tk.BooleanVar(value=False)
desktop_var = tk.BooleanVar(value=True)

theme_var = tk.StringVar(value="System")
volume_var = tk.DoubleVar(value=50)
language_var = tk.StringVar(value="English")

# ================= MAIN FRAME =================
main_frame = ttk.Frame(root, padding=20)
main_frame.pack(fill="both", expand=True)

ttk.Label(
    main_frame,
    text="Settings",
    font=("Arial", 18, "bold")
).pack(pady=(0, 15))

# ================= NOTIFICATIONS =================
notification_frame = ttk.LabelFrame(
    main_frame,
    text="Notifications",
    padding=10
)
notification_frame.pack(fill="x", pady=5)

ttk.Checkbutton(
    notification_frame,
    text="Email Notifications",
    variable=email_var,
    command=lambda: update_summary()
).pack(anchor="w", pady=3)

ttk.Checkbutton(
    notification_frame,
    text="SMS Notifications",
    variable=sms_var,
    command=lambda: update_summary()
).pack(anchor="w", pady=3)

ttk.Checkbutton(
    notification_frame,
    text="Desktop Notifications",
    variable=desktop_var,
    command=lambda: update_summary()
).pack(anchor="w", pady=3)

# ================= THEME =================
theme_frame = ttk.LabelFrame(
    main_frame,
    text="Application Theme",
    padding=10
)
theme_frame.pack(fill="x", pady=5)

for theme in ("Light", "Dark", "System"):
    ttk.Radiobutton(
        theme_frame,
        text=theme,
        value=theme,
        variable=theme_var,
        command=lambda: update_summary()
    ).pack(side="left", padx=10)

# ================= VOLUME =================
volume_frame = ttk.LabelFrame(
    main_frame,
    text="Notification Volume",
    padding=10
)
volume_frame.pack(fill="x", pady=5)

volume_value_label = ttk.Label(
    volume_frame,
    text="50%"
)
volume_value_label.pack(anchor="e")

def on_volume_change(value):
    volume_value_label.config(text=f"{int(float(value))}%")
    update_summary()

volume_scale = ttk.Scale(
    volume_frame,
    from_=0,
    to=100,
    orient="horizontal",
    variable=volume_var,
    command=on_volume_change
)
volume_scale.pack(fill="x", pady=5)

# ================= LANGUAGE =================
language_frame = ttk.LabelFrame(
    main_frame,
    text="Language",
    padding=10
)
language_frame.pack(fill="x", pady=5)

language_combo = ttk.Combobox(
    language_frame,
    textvariable=language_var,
    values=["English", "Spanish", "French", "German", "Arabic"],
    state="readonly"
)
language_combo.pack(fill="x")
language_combo.bind(
    "<<ComboboxSelected>>",
    lambda event: update_summary()
)

# ================= SUMMARY =================
summary_frame = ttk.LabelFrame(
    main_frame,
    text="Settings Summary",
    padding=10
)
summary_frame.pack(fill="both", expand=True, pady=5)

summary_text = tk.Text(
    summary_frame,
    height=6,
    width=45,
    wrap="word",
    state="disabled"
)
summary_text.pack(fill="both", expand=True)

def update_summary():
    notifications = []

    if email_var.get():
        notifications.append("Email")
    if sms_var.get():
        notifications.append("SMS")
    if desktop_var.get():
        notifications.append("Desktop")

    if not notifications:
        notifications_text = "None"
    else:
        notifications_text = ", ".join(notifications)

    summary = (
        f"Notifications: {notifications_text}\n"
        f"Theme: {theme_var.get()}\n"
        f"Volume: {int(volume_var.get())}%\n"
        f"Language: {language_var.get()}"
    )

    summary_text.config(state="normal")
    summary_text.delete("1.0", tk.END)
    summary_text.insert("1.0", summary)
    summary_text.config(state="disabled")

# ================= SAVE =================
def save_settings():
    update_summary()

    messagebox.showinfo(
        "Settings Saved",
        "Your settings have been saved for this session."
    )

# ================= RESET =================
def reset_settings():
    email_var.set(True)
    sms_var.set(False)
    desktop_var.set(True)

    theme_var.set("System")
    volume_var.set(50)
    language_var.set("English")

    volume_value_label.config(text="50%")

    update_summary()

# ================= BUTTONS =================
button_frame = ttk.Frame(main_frame)
button_frame.pack(pady=10)

ttk.Button(
    button_frame,
    text="Save",
    command=save_settings
).pack(side="left", padx=10)

ttk.Button(
    button_frame,
    text="Reset",
    command=reset_settings
).pack(side="left", padx=10)

# Initial summary
update_summary()

root.mainloop()