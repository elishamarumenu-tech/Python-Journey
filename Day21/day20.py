import tkinter as tk
from tkinter import ttk, messagebox
import random

# Curated Quote Database organized by category
QUOTES = [
    {"text": "The only way to do great work is to love what you do.", "author": "Steve Jobs", "category": "Inspiration"},
    {"text": "In the middle of difficulty lies opportunity.", "author": "Albert Einstein", "category": "Wisdom"},
    {"text": "First, solve the problem. Then, write the code.", "author": "John Johnson", "category": "Tech & Coding"},
    {"text": "Simplicity is the soul of efficiency.", "author": "Austin Freeman", "category": "Tech & Coding"},
    {"text": "Believe you can and you're halfway there.", "author": "Theodore Roosevelt", "category": "Inspiration"},
    {"text": "It does not matter how slowly you go as long as you do not stop.", "author": "Confucius", "category": "Wisdom"},
    {"text": "Code is like humor. When you have to explain it, it’s bad.", "author": "Cory House", "category": "Tech & Coding"},
    {"text": "Success is not final, failure is not fatal: it is the courage to continue that counts.", "author": "Winston Churchill", "category": "Inspiration"},
    {"text": "The best error message is the one that never shows up.", "author": "Thomas Fuchs", "category": "Tech & Coding"},
    {"text": "Knowing yourself is the beginning of all wisdom.", "author": "Aristotle", "category": "Wisdom"}
]


class QuoteGeneratorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Python Random Quote Generator")
        self.root.geometry("520x420")
        self.root.resizable(False, False)
        self.root.configure(bg="#1e1e2e")

        self.current_quote = None

        self.setup_ui()
        self.generate_quote()

    def setup_ui(self):
        # Header Title
        title_label = tk.Label(
            self.root,
            text="Random Quote Generator",
            font=("Arial", 18, "bold"),
            bg="#1e1e2e",
            fg="#cdd6f4"
        )
        title_label.pack(pady=(20, 10))

        # Category Filter Frame
        filter_frame = tk.Frame(self.root, bg="#1e1e2e")
        filter_frame.pack(pady=(0, 15))

        tk.Label(
            filter_frame,
            text="Category:",
            font=("Arial", 11),
            bg="#1e1e2e",
            fg="#a6adc8"
        ).pack(side="left", padx=(0, 8))

        self.category_var = tk.StringVar(value="All")
        categories = ["All", "Inspiration", "Tech & Coding", "Wisdom"]
        self.category_cb = ttk.Combobox(
            filter_frame,
            textvariable=self.category_var,
            values=categories,
            state="readonly",
            font=("Arial", 10),
            width=16
        )
        self.category_cb.pack(side="left")
        self.category_cb.bind("<<ComboboxSelected>>", lambda e: self.generate_quote())

        # Quote Display Card
        card_frame = tk.Frame(self.root, bg="#313244", padx=25, pady=25)
        card_frame.pack(fill="both", expand=True, padx=30, pady=5)

        self.quote_label = tk.Label(
            card_frame,
            text="",
            font=("Georgia", 13, "italic"),
            bg="#313244",
            fg="#f5e0dc",
            wraplength=410,
            justify="center"
        )
        self.quote_label.pack(expand=True)

        self.author_label = tk.Label(
            card_frame,
            text="",
            font=("Arial", 11, "bold"),
            bg="#313244",
            fg="#89b4fa"
        )
        self.author_label.pack(pady=(12, 0))

        # Action Buttons Frame
        btn_frame = tk.Frame(self.root, bg="#1e1e2e")
        btn_frame.pack(fill="x", padx=30, pady=20)

        new_btn = tk.Button(
            btn_frame,
            text="New Quote",
            font=("Arial", 11, "bold"),
            bg="#89b4fa",
            fg="#11111b",
            activebackground="#74c7ec",
            bd=0,
            pady=8,
            cursor="hand2",
            command=self.generate_quote
        )
        new_btn.pack(side="left", expand=True, fill="x", padx=(0, 6))

        copy_btn = tk.Button(
            btn_frame,
            text="Copy Quote",
            font=("Arial", 11, "bold"),
            bg="#a6e3a1",
            fg="#11111b",
            activebackground="#94e2d5",
            bd=0,
            pady=8,
            cursor="hand2",
            command=self.copy_to_clipboard
        )
        copy_btn.pack(side="right", expand=True, fill="x", padx=(6, 0))

    def generate_quote(self):
        """Selects and displays a random quote based on the chosen category."""
        selected_cat = self.category_var.get()

        if selected_cat == "All":
            pool = QUOTES
        else:
            pool = [q for q in QUOTES if q["category"] == selected_cat]

        # Avoid repeating the exact same quote consecutively if multiple options exist
        if len(pool) > 1 and self.current_quote in pool:
            pool = [q for q in pool if q != self.current_quote]

        self.current_quote = random.choice(pool)
        self.quote_label.config(text=f'"{self.current_quote["text"]}"')
        self.author_label.config(text=f"— {self.current_quote['author']}")

    def copy_to_clipboard(self):
        """Copies the currently displayed quote and author to the system clipboard."""
        if self.current_quote:
            formatted = f'"{self.current_quote["text"]}" — {self.current_quote["author"]}'
            self.root.clipboard_clear()
            self.root.clipboard_append(formatted)
            messagebox.showinfo("Copied", "Quote copied to clipboard!")


if __name__ == "__main__":
    root = tk.Tk()
    app = QuoteGeneratorApp(root)
    root.mainloop()       