
import tkinter as tk
from tkinter import ttk

# ================= MAIN WINDOW =================
root = tk.Tk()
root.title("Notification Settings")
root.geometry("500x420")
root.resizable(False, False)

# ================= CONTROL VARIABLES =================
notifications_var = tk.BooleanVar(value=True)
frequency_var = tk.StringVar(value="Daily")
volume_var = tk.DoubleVar(value=50)

DEFAULT_ENABLED = True
DEFAULT_FREQUENCY = "Daily"
DEFAULT_VOLUME = 50

# ================= MAIN FRAME =================
main_frame = ttk.Frame(root, padding=20)
main_frame.pack(fill="both", expand=True)

ttk.Label(
    main_frame,
    text="Notification Settings",
    font=("Arial", 18, "bold")
).pack(pady=(0, 15))

# ================= NOTIFICATION CHECKBUTTON =================
notification_frame = ttk.LabelFrame(
    main_frame,
    text="Notifications",
    padding=12
)
notification_frame.pack(fill="x", pady=5)

notification_check = ttk.Checkbutton(
    notification_frame,
    text="Enable Notifications",
    variable=notifications_var,
    #command=update_controls
)
notification_check.pack(anchor="w")

# ================= FREQUENCY CONTROL =================
frequency_frame = ttk.LabelFrame(
    main_frame,
    text="Notification Frequency",
    padding=12
)
frequency_frame.pack(fill="x", pady=5)

frequency_combo = ttk.Combobox(
    frequency_frame,
    textvariable=frequency_var,
    values=["Immediately", "Hourly", "Daily", "Weekly"],
    state="readonly"
)
frequency_combo.pack(fill="x")

# ================= VOLUME CONTROL =================
volume_frame = ttk.LabelFrame(
    main_frame,
    text="Notification Volume",
    padding=12
)
volume_frame.pack(fill="x", pady=5)

volume_value_label = ttk.Label(
    volume_frame,
    text="Volume: 50%"
)
volume_value_label.pack(anchor="w")

volume_scale = ttk.Scale(
    volume_frame,
    from_=0,
    to=100,
    variable=volume_var,
    orient="horizontal",
    #command=update_status""""""
)
volume_scale.pack(fill="x", pady=5)

# ================= STATUS AREA =================
status_frame = ttk.LabelFrame(
    main_frame,
    text="Current Configuration",
    padding=12
)
status_frame.pack(fill="x", pady=10)

status_label = ttk.Label(
    status_frame,
    text=""
)
status_label.pack(anchor="w")

# ================= UPDATE STATUS =================
def update_status(value=None):
    volume = int(round(volume_var.get()))
    volume_value_label.config(text=f"Volume: {volume}%")

    if notifications_var.get():
        status = (
            "Notifications: Enabled\n"
            f"Frequency: {frequency_var.get()}\n"
            f"Volume: {volume}%"
        )
    else:
        status = (
            "Notifications: Disabled\n"
            "Frequency: Inactive\n"
            "Volume: Inactive"
        )

    status_label.config(text=status)

# ================= ENABLE / DISABLE CONTROLS =================
def update_controls():
    if notifications_var.get():
        frequency_combo.config(state="readonly")
        volume_scale.state(["!disabled"])
    else:
        frequency_combo.config(state="disabled")
        volume_scale.state(["disabled"])

    update_status()

# ================= RESET SETTINGS =================
def reset_settings():
    notifications_var.set(DEFAULT_ENABLED)
    frequency_var.set(DEFAULT_FREQUENCY)
    volume_var.set(DEFAULT_VOLUME)

    update_controls()

# ================= BUTTONS =================
button_frame = ttk.Frame(main_frame)
button_frame.pack(pady=5)

ttk.Button(
    button_frame,
    text="Reset",
    command=reset_settings
).pack(side="left", padx=8)

ttk.Button(
    button_frame,
    text="Exit",
    command=root.destroy
).pack(side="left", padx=8)

# ================= INITIALIZE =================
update_controls()

root.mainloop()