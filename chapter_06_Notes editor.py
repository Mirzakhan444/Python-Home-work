import tkinter as tk
from tkinter import filedialog


class TextEditor:
    def __init__(self, root):
        self.root = root
        self.root.title("Simple Text Editor")
        self.root.geometry("700x500")
        self.root.minsize(500, 350)

        # ================= HEADER FRAME =================
        self.header_frame = tk.Frame(
            root,
            bg="darkblue"
        )
        self.header_frame.pack(
            fill="x",
            padx=10,
            pady=10
        )

        self.title_label = tk.Label(
            self.header_frame,
            text="Simple Text Editor",
            bg="darkblue",
            fg="white",
            font=("Arial", 20, "bold")
        )
        self.title_label.pack(pady=12)

        # ================= TEXT EDITOR =================
        self.editor_frame = tk.Frame(root)
        self.editor_frame.pack(
            fill="both",
            expand=True,
            padx=10,
            pady=5
        )

        # Make the editor expand
        self.editor_frame.grid_rowconfigure(0, weight=1)
        self.editor_frame.grid_columnconfigure(0, weight=1)

        self.text_editor = tk.Text(
            self.editor_frame,
            font=("Arial", 12),
            wrap="word"
        )

        self.text_editor.grid(
            row=0,
            column=0,
            sticky="nsew"
        )

        # Scrollbar
        self.scrollbar = tk.Scrollbar(
            self.editor_frame,
            command=self.text_editor.yview
        )
        self.scrollbar.grid(
            row=0,
            column=1,
            sticky="ns"
        )

        self.text_editor.config(
            yscrollcommand=self.scrollbar.set
        )

        # ================= ACTION FRAME =================
        self.action_frame = tk.Frame(root)
        self.action_frame.pack(
            fill="x",
            padx=10,
            pady=10
        )

        # Clear button
        self.clear_button = tk.Button(
            self.action_frame,
            text="Clear",
            width=12,
            command=self.clear_text
        )
        self.clear_button.pack(
            side="left",
            padx=5
        )

        # Insert Sample Text button
        self.sample_button = tk.Button(
            self.action_frame,
            text="Insert Sample Text",
            width=18,
            command=self.insert_sample_text
        )
        self.sample_button.pack(
            side="left",
            padx=5
        )

        # Disable/Enable button
        self.toggle_button = tk.Button(
            self.action_frame,
            text="Disable",
            width=12,
            command=self.toggle_editor
        )
        self.toggle_button.pack(
            side="left",
            padx=5
        )

        # Save button
        self.save_button = tk.Button(
            self.action_frame,
            text="Save",
            width=10,
            command=self.save_file
        )
        self.save_button.pack(
            side="left",
            padx=5
        )

        # Load button
        self.load_button = tk.Button(
            self.action_frame,
            text="Load",
            width=10,
            command=self.load_file
        )
        self.load_button.pack(
            side="left",
            padx=5
        )

        # Status Label
        self.status_label = tk.Label(
            self.action_frame,
            text="Status: Ready",
            fg="green"
        )
        self.status_label.pack(
            side="right",
            padx=10
        )

        # Editor starts enabled
        self.editor_enabled = True

    # ================= CLEAR =================
    def clear_text(self):
        self.text_editor.config(state="normal")
        self.editor_enabled = True
        self.text_editor.delete("1.0", tk.END)

        self.toggle_button.config(text="Disable")

        self.status_label.config(
            text="Status: Text cleared",
            fg="blue"
        )

    # ================= SAMPLE TEXT =================
    def insert_sample_text(self):
        self.text_editor.config(state="normal")
        self.editor_enabled = True
        self.toggle_button.config(text="Disable")

        sample_text = (
            "Welcome to the Simple Text Editor.\n\n"
            "This is sample text inserted using Tkinter.\n"
            "You can edit, clear, save, and load your notes."
        )

        self.text_editor.delete("1.0", tk.END)
        self.text_editor.insert("1.0", sample_text)

        self.status_label.config(
            text="Status: Sample text inserted",
            fg="blue"
        )

    # ================= ENABLE/DISABLE =================
    def toggle_editor(self):

        if self.editor_enabled:
            self.text_editor.config(state="disabled")
            self.toggle_button.config(text="Enable")

            self.status_label.config(
                text="Status: Editor disabled",
                fg="red"
            )

            self.editor_enabled = False

        else:
            self.text_editor.config(state="normal")
            self.toggle_button.config(text="Disable")

            self.status_label.config(
                text="Status: Editor enabled",
                fg="green"
            )

            self.editor_enabled = True

    # ================= SAVE FILE =================
    def save_file(self):

        file_name = filedialog.asksaveasfilename(
            defaultextension=".txt",
            filetypes=[
                ("Text Files", "*.txt"),
                ("All Files", "*.*")
            ]
        )

        if file_name:
            content = self.text_editor.get("1.0", tk.END)

            with open(file_name, "w", encoding="utf-8") as file:
                file.write(content)

            self.status_label.config(
                text="Status: File saved",
                fg="green"
            )

    # ================= LOAD FILE =================
    def load_file(self):

        file_name = filedialog.askopenfilename(
            filetypes=[
                ("Text Files", "*.txt"),
                ("All Files", "*.*")
            ]
        )

        if file_name:
            with open(file_name, "r", encoding="utf-8") as file:
                content = file.read()

            self.text_editor.config(state="normal")
            self.editor_enabled = True
            self.toggle_button.config(text="Disable")

            self.text_editor.delete("1.0", tk.END)
            self.text_editor.insert("1.0", content)

            self.status_label.config(
                text="Status: File loaded",
                fg="green"
            )


# ================= MAIN PROGRAM =================

root = tk.Tk()

app = TextEditor(root)

root.mainloop()