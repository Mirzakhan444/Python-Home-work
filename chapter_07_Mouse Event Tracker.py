import tkinter as tk


class MouseEventApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Mouse Event Demo")
        self.root.geometry("700x500")

        self.double_click_count = 0

        # Title
        title = tk.Label(
            root,
            text="Mouse Event Demonstration",
            font=("Arial", 18, "bold")
        )
        title.pack(pady=10)

        # Large frame
        self.frame = tk.Frame(
            root,
            width=600,
            height=350,
            bg="lightblue",
            relief="solid",
            borderwidth=2
        )
        self.frame.pack(padx=20, pady=10)

        # Prevent the frame from shrinking to its contents
        self.frame.pack_propagate(False)

        # Status label
        self.status_label = tk.Label(
            root,
            text="Move the mouse into the frame",
            font=("Arial", 12),
            fg="blue"
        )
        self.status_label.pack(pady=10)

        # Feedback label
        self.feedback_label = tk.Label(
            root,
            text="Coordinates: X = -, Y = -\nLeft Clicks: 0\nDouble Clicks: 0",
            font=("Arial", 12),
            justify="left"
        )
        self.feedback_label.pack(pady=5)

        # Event bindings
        self.frame.bind("<Motion>", self.show_coordinates)
        self.frame.bind("<Button-1>", self.left_click)
        self.frame.bind("<Double-Button-1>", self.double_click)
        self.frame.bind("<Enter>", self.mouse_enter)
        self.frame.bind("<Leave>", self.mouse_leave)

        self.left_click_count = 0

    # <Motion>
    def show_coordinates(self, event):
        self.feedback_label.config(
            text=(
                f"Coordinates: X = {event.x}, Y = {event.y}\n"
                f"Left Clicks: {self.left_click_count}\n"
                f"Double Clicks: {self.double_click_count}"
            )
        )

    # <Button-1>
    def left_click(self, event):
        self.left_click_count += 1

        self.feedback_label.config(
            text=(
                f"Coordinates: X = {event.x}, Y = {event.y}\n"
                f"Feedback: Left Click\n"
                f"Left Clicks: {self.left_click_count}\n"
                f"Double Clicks: {self.double_click_count}"
            )
        )

    # <Double-Button-1>
    def double_click(self, event):
        self.double_click_count += 1

        self.feedback_label.config(
            text=(
                f"Coordinates: X = {event.x}, Y = {event.y}\n"
                f"Feedback: Double Click\n"
                f"Left Clicks: {self.left_click_count}\n"
                f"Double Clicks: {self.double_click_count}"
            )
        )

    # <Enter>
    def mouse_enter(self, event):
        self.status_label.config(
            text="Mouse entered the frame",
            fg="green"
        )

    # <Leave>
    def mouse_leave(self, event):
        self.status_label.config(
            text="Mouse left the frame",
            fg="red"
        )


# Create window
root = tk.Tk()

# Run application
app = MouseEventApp(root)
root.mainloop()