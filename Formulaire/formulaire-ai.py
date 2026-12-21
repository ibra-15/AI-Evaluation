import tkinter as tk


BACKGROUND = "#f0f0f0"


class FormulaireApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Formulaire")
        self.root.geometry("400x500")
        self.root.resizable(False, False)
        self.root.configure(bg=BACKGROUND)
        self.show_form()

    def show_form(self):
        form = tk.Frame(self.root, bg=BACKGROUND)
        form.place(relx=0.5, rely=0.5, anchor="center")

        fields = (
            ("Username", False),
            ("Email", False),
            ("Password", True),
            ("Confirm Password", True),
        )
        self.entries = {}

        for row, (label_text, is_password) in enumerate(fields):
            label = tk.Label(
                form,
                text=label_text,
                bg=BACKGROUND,
                fg="#111111",
                font=("Helvetica", 12),
            )
            label.grid(row=row, column=0, sticky="w", padx=(0, 10), pady=12)
            entry = tk.Entry(
                form,
                width=20,
                show="*" if is_password else "",
                font=("Helvetica", 12),
            )
            entry.grid(row=row, column=1, pady=12)
            self.entries[label_text] = entry

        send_button = tk.Button(
            form,
            text="Send",
            command=self.send,
            width=12,
            font=("Helvetica", 13, "bold"),
            bg="#dddddd",
            fg="#111111",
            activebackground="#cccccc",
        )
        send_button.grid(row=len(fields), column=0, columnspan=2, pady=25)

    def send(self):
        # Read the values before replacing the form, even though the
        # confirmation page does not display them.
        values = {label: entry.get() for label, entry in self.entries.items()}

        for widget in self.root.winfo_children():
            widget.destroy()

        confirmation = tk.Frame(self.root, bg=BACKGROUND)
        confirmation.place(relx=0.5, rely=0.5, anchor="center")
        tk.Label(
            confirmation,
            text="Congratulation! You successfully connected!",
            bg=BACKGROUND,
            fg="#111111",
            justify="center",
            wraplength=320,
            font=("Helvetica", 18, "bold"),
        ).pack(padx=20)

        # Keep the values in the app instance for straightforward access.
        self.values = values


def main():
    root = tk.Tk()
    FormulaireApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()