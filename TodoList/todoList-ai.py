import tkinter as tk
from tkinter import messagebox


BACKGROUND = "#f0f0f0"
TEXT = "#111111"
BUTTON_BACKGROUND = "#d9d9d9"
tasks = []


class TodoApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Todo List")
        self.geometry("400x500")
        self.resizable(False, False)
        self.configure(bg=BACKGROUND)
        self.current_page = None
        self.show_menu()

    def clear_page(self):
        if self.current_page is not None:
            self.current_page.destroy()

    def show_menu(self, message=""):
        self.clear_page()
        self.title("Menu")
        self.current_page = tk.Frame(self, bg=BACKGROUND)
        self.current_page.pack(fill="both", expand=True)

        tk.Label(
            self.current_page,
            text="Todo List",
            font=("Helvetica", 24),
            bg=BACKGROUND,
            fg=TEXT,
        ).pack(pady=(40, 30))

        if message:
            tk.Label(
                self.current_page,
                text=message,
                bg=BACKGROUND,
                fg=TEXT,
                wraplength=360,
            ).pack(pady=(0, 15))

        tk.Button(
            self.current_page,
            text="Ajouter",
            width=20,
            bg=BUTTON_BACKGROUND,
            fg=TEXT,
            activebackground="#c8c8c8",
            activeforeground=TEXT,
            command=self.show_add_page,
        ).pack(pady=8)
        tk.Button(
            self.current_page,
            text="Afficher",
            width=20,
            bg=BUTTON_BACKGROUND,
            fg=TEXT,
            activebackground="#c8c8c8",
            activeforeground=TEXT,
            command=self.show_list,
        ).pack(pady=8)
        tk.Button(
            self.current_page,
            text="Quitter",
            width=20,
            bg=BUTTON_BACKGROUND,
            fg=TEXT,
            activebackground="#c8c8c8",
            activeforeground=TEXT,
            command=self.quit_app,
        ).pack(pady=8)

    def show_add_page(self):
        self.clear_page()
        self.title("Ajouter une tâche")
        self.current_page = tk.Frame(self, bg=BACKGROUND)
        self.current_page.pack(fill="both", expand=True)

        tk.Label(
            self.current_page,
            text="Nouvelle tâche",
            font=("Helvetica", 20),
            bg=BACKGROUND,
            fg=TEXT,
        ).pack(pady=(40, 20))

        task_entry = tk.Entry(
            self.current_page,
            width=35,
            bg="#ffffff",
            fg=TEXT,
            insertbackground=TEXT,
        )
        task_entry.pack(pady=10)

        tk.Button(
            self.current_page,
            text="Create",
            width=20,
            bg=BUTTON_BACKGROUND,
            fg=TEXT,
            activebackground="#c8c8c8",
            activeforeground=TEXT,
            command=lambda: self.create_task(task_entry),
        ).pack(pady=8)
        tk.Button(
            self.current_page,
            text="Return to menu",
            width=20,
            bg=BUTTON_BACKGROUND,
            fg=TEXT,
            activebackground="#c8c8c8",
            activeforeground=TEXT,
            command=self.show_menu,
        ).pack(pady=8)
        task_entry.focus_set()

    def validate_task(self, text, original=None):
        task = text.strip()
        if not task:
            return None, "La tâche ne peut pas être vide."
        if any(not (char.isalpha() or char.isdigit() or char == " ") for char in task):
            return None, "La tâche ne peut contenir que des lettres, des chiffres et des espaces."

        for existing in tasks:
            if existing == task and task != original:
                return None, "Cette tâche existe déjà dans la liste."

        if original is not None and task == original:
            return task, None
        if original is not None:
            for existing in tasks:
                if existing == task:
                    return None, "Cette tâche existe déjà dans la liste."
        return task, None

    def create_task(self, task_entry):
        task, error = self.validate_task(task_entry.get())
        if error:
            messagebox.showerror("Erreur", error, parent=self)
            return
        tasks.append(task)
        messagebox.showinfo("Succès", "Tâche ajoutée.", parent=self)
        task_entry.delete(0, tk.END)

    def show_list(self):
        if not tasks:
            self.show_menu("La liste est vide.")
            return

        self.clear_page()
        self.title("Liste des tâches")
        self.current_page = tk.Frame(self, bg=BACKGROUND)
        self.current_page.pack(fill="both", expand=True)

        tk.Label(
            self.current_page,
            text="Tâches",
            font=("Helvetica", 20),
            bg=BACKGROUND,
            fg=TEXT,
        ).pack(pady=(15, 10))

        list_frame = tk.Frame(self.current_page, bg=BACKGROUND)
        list_frame.pack(fill="both", expand=True, padx=10)

        canvas = tk.Canvas(list_frame, bg=BACKGROUND, highlightthickness=0)
        scrollbar = tk.Scrollbar(list_frame, orient="vertical", command=canvas.yview)
        items_frame = tk.Frame(canvas, bg=BACKGROUND)

        items_frame.bind(
            "<Configure>",
            lambda event: canvas.configure(scrollregion=canvas.bbox("all")),
        )
        canvas.create_window((0, 0), window=items_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        for index, task in enumerate(tasks):
            row = tk.Frame(items_frame, bg=BACKGROUND)
            row.pack(fill="x", pady=4)
            tk.Label(
                row,
                text=task,
                bg=BACKGROUND,
                fg=TEXT,
                wraplength=210,
                justify="left",
            ).pack(side="left", fill="x", expand=True)
            tk.Button(
                row,
                text="Update",
                bg=BUTTON_BACKGROUND,
                fg=TEXT,
                activebackground="#c8c8c8",
                activeforeground=TEXT,
                command=lambda i=index: self.show_update_page(i),
            ).pack(side="left", padx=2)
            tk.Button(
                row,
                text="Delete",
                bg=BUTTON_BACKGROUND,
                fg=TEXT,
                activebackground="#c8c8c8",
                activeforeground=TEXT,
                command=lambda i=index: self.delete_task(i),
            ).pack(side="left", padx=2)

        tk.Button(
            self.current_page,
            text="Menu",
            width=20,
            bg=BUTTON_BACKGROUND,
            fg=TEXT,
            activebackground="#c8c8c8",
            activeforeground=TEXT,
            command=self.show_menu,
        ).pack(pady=10)

    def show_update_page(self, index):
        if index < 0 or index >= len(tasks):
            self.show_list()
            return

        self.clear_page()
        self.title("Modifier une tâche")
        self.current_page = tk.Frame(self, bg=BACKGROUND)
        self.current_page.pack(fill="both", expand=True)

        tk.Label(
            self.current_page,
            text="Modifier la tâche",
            font=("Helvetica", 20),
            bg=BACKGROUND,
            fg=TEXT,
        ).pack(pady=(40, 20))

        task_entry = tk.Entry(
            self.current_page,
            width=35,
            bg="#ffffff",
            fg=TEXT,
            insertbackground=TEXT,
        )
        task_entry.insert(0, tasks[index])
        task_entry.pack(pady=10)

        tk.Button(
            self.current_page,
            text="Update",
            width=20,
            bg=BUTTON_BACKGROUND,
            fg=TEXT,
            activebackground="#c8c8c8",
            activeforeground=TEXT,
            command=lambda: self.update_task(index, task_entry),
        ).pack(pady=8)
        tk.Button(
            self.current_page,
            text="Menu",
            width=20,
            bg=BUTTON_BACKGROUND,
            fg=TEXT,
            activebackground="#c8c8c8",
            activeforeground=TEXT,
            command=self.show_menu,
        ).pack(pady=8)
        task_entry.focus_set()

    def update_task(self, index, task_entry):
        if index < 0 or index >= len(tasks):
            self.show_list()
            return

        original = tasks[index]
        task, error = self.validate_task(task_entry.get(), original)
        if error:
            messagebox.showerror("Erreur", error, parent=self)
            return
        tasks[index] = task
        messagebox.showinfo("Succès", "Tâche mise à jour.", parent=self)
        self.show_list()

    def delete_task(self, index):
        if index < 0 or index >= len(tasks):
            self.show_list()
            return

        task = tasks[index]
        tasks.pop(index)

        self.clear_page()
        self.title("Tâche supprimée")
        self.current_page = tk.Frame(self, bg=BACKGROUND)
        self.current_page.pack(fill="both", expand=True)
        tk.Label(
            self.current_page,
            text="Tâche supprimée :\n" + task,
            font=("Helvetica", 16),
            bg=BACKGROUND,
            fg=TEXT,
            wraplength=360,
        ).pack(pady=(100, 30))

        if tasks:
            tk.Button(
                self.current_page,
                text="Retour à la liste",
                width=20,
                bg=BUTTON_BACKGROUND,
                fg=TEXT,
                activebackground="#c8c8c8",
                activeforeground=TEXT,
                command=self.show_list,
            ).pack(pady=8)
        else:
            tk.Button(
                self.current_page,
                text="Menu",
                width=20,
                bg=BUTTON_BACKGROUND,
                fg=TEXT,
                activebackground="#c8c8c8",
                activeforeground=TEXT,
                command=self.show_menu,
            ).pack(pady=8)

    def quit_app(self):
        self.destroy()


if __name__ == "__main__":
    app = TodoApp()
    app.mainloop()
