import tkinter as tk
from tkinter import ttk, messagebox
import json
import os
from datetime import datetime

FILENAME = "expenses.json"
CATEGORIES = ["Food", "Transport", "Shopping", "Bills", "Entertainment", "Other"]


class ExpenseTrackerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Python Expense Tracker")
        self.root.geometry("680x540")
        self.root.resizable(False, False)
        self.root.configure(bg="#1e1e2e")

        self.expenses = []

        self.setup_ui()
        self.load_expenses()

    def setup_ui(self):
        # Header Title
        title_label = tk.Label(
            self.root,
            text="Expense Tracker",
            font=("Arial", 18, "bold"),
            bg="#1e1e2e",
            fg="#cdd6f4"
        )
        title_label.pack(pady=(15, 10))

        # Main Container
        main_frame = tk.Frame(self.root, bg="#1e1e2e")
        main_frame.pack(fill="both", expand=True, padx=20, pady=5)

        # Left Panel: Input Form
        form_frame = tk.LabelFrame(
            main_frame,
            text=" Add New Expense ",
            font=("Arial", 11, "bold"),
            bg="#1e1e2e",
            fg="#a6adc8",
            padx=12,
            pady=12
        )
        form_frame.pack(side="left", fill="y", padx=(0, 15))

        # Description Input
        tk.Label(form_frame, text="Description:", font=("Arial", 10), bg="#1e1e2e", fg="#cdd6f4").pack(anchor="w", pady=(4, 0))
        self.desc_entry = tk.Entry(form_frame, font=("Arial", 11), bg="#313244", fg="#f5e0dc", insertbackground="white", relief="flat")
        self.desc_entry.pack(fill="x", ipady=5, pady=(2, 10))

        # Amount Input
        tk.Label(form_frame, text="Amount (₹ / $):", font=("Arial", 10), bg="#1e1e2e", fg="#cdd6f4").pack(anchor="w")
        self.amount_entry = tk.Entry(form_frame, font=("Arial", 11), bg="#313244", fg="#f5e0dc", insertbackground="white", relief="flat")
        self.amount_entry.pack(fill="x", ipady=5, pady=(2, 10))

        # Category Dropdown
        tk.Label(form_frame, text="Category:", font=("Arial", 10), bg="#1e1e2e", fg="#cdd6f4").pack(anchor="w")
        self.category_var = tk.StringVar(value=CATEGORIES[0])
        self.category_cb = ttk.Combobox(form_frame, textvariable=self.category_var, values=CATEGORIES, state="readonly", font=("Arial", 10))
        self.category_cb.pack(fill="x", ipady=3, pady=(2, 15))

        # Add Button
        add_btn = tk.Button(
            form_frame,
            text="Add Expense",
            font=("Arial", 10, "bold"),
            bg="#a6e3a1",
            fg="#11111b",
            activebackground="#94e2d5",
            bd=0,
            pady=7,
            cursor="hand2",
            command=self.add_expense
        )
        add_btn.pack(fill="x", pady=4)

        # Delete Button
        del_btn = tk.Button(
            form_frame,
            text="Delete Selected",
            font=("Arial", 10, "bold"),
            bg="#f38ba8",
            fg="#11111b",
            activebackground="#eba0ac",
            bd=0,
            pady=7,
            cursor="hand2",
            command=self.delete_expense
        )
        del_btn.pack(fill="x", pady=4)

        # Clear All Button
        clear_btn = tk.Button(
            form_frame,
            text="Clear All",
            font=("Arial", 10, "bold"),
            bg="#f9e2af",
            fg="#11111b",
            activebackground="#fab387",
            bd=0,
            pady=7,
            cursor="hand2",
            command=self.clear_all
        )
        clear_btn.pack(fill="x", pady=4)

        # Right Panel: Expense Table & Filter
        right_frame = tk.Frame(main_frame, bg="#1e1e2e")
        right_frame.pack(side="right", fill="both", expand=True)

        # Category Filter Bar
        filter_frame = tk.Frame(right_frame, bg="#1e1e2e")
        filter_frame.pack(fill="x", pady=(0, 8))

        tk.Label(filter_frame, text="Filter by Category:", font=("Arial", 10), bg="#1e1e2e", fg="#cdd6f4").pack(side="left", padx=(0, 8))
        self.filter_var = tk.StringVar(value="All")
        self.filter_cb = ttk.Combobox(filter_frame, textvariable=self.filter_var, values=["All"] + CATEGORIES, state="readonly", width=15, font=("Arial", 10))
        self.filter_cb.pack(side="left")
        self.filter_cb.bind("<<ComboboxSelected>>", lambda e: self.refresh_table())

        # Table (Treeview)
        columns = ("Date", "Description", "Category", "Amount")
        self.tree = ttk.Treeview(right_frame, columns=columns, show="headings", selectmode="browse")

        col_widths = {"Date": 85, "Description": 140, "Category": 95, "Amount": 85}
        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=col_widths[col], anchor="center" if col != "Description" else "w")

        self.tree.pack(side="top", fill="both", expand=True)

        # Summary / Total Bar at Bottom
        summary_frame = tk.Frame(self.root, bg="#313244", padx=20, pady=12)
        summary_frame.pack(fill="x", padx=20, pady=(10, 18))

        self.count_label = tk.Label(
            summary_frame,
            text="Entries: 0",
            font=("Arial", 11),
            bg="#313244",
            fg="#a6adc8"
        )
        self.count_label.pack(side="left")

        self.total_label = tk.Label(
            summary_frame,
            text="Total Spent: 0.00",
            font=("Arial", 14, "bold"),
            bg="#313244",
            fg="#a6e3a1"
        )
        self.total_label.pack(side="right")

    def add_expense(self):
        """Validates input and logs a new expense."""
        desc = self.desc_entry.get().strip()
        amount_str = self.amount_entry.get().strip()
        category = self.category_var.get()

        if not desc or not amount_str:
            messagebox.showwarning("Input Required", "Please enter both a description and an amount.")
            return

        try:
            amount = float(amount_str)
            if amount <= 0:
                messagebox.showwarning("Invalid Amount", "Amount must be greater than zero.")
                return
        except ValueError:
            messagebox.showerror("Invalid Input", "Please enter a valid number for the amount.")
            return

        entry = {
            "id": datetime.now().strftime("%Y%m%d%H%M%S%f"),
            "date": datetime.now().strftime("%Y-%m-%d"),
            "description": desc,
            "category": category,
            "amount": amount
        }

        self.expenses.append(entry)
        self.save_expenses()
        self.refresh_table()

        self.desc_entry.delete(0, tk.END)
        self.amount_entry.delete(0, tk.END)

    def delete_expense(self):
        """Deletes the selected expense from the table and storage."""
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("Selection Required", "Please select an expense to delete.")
            return

        item_id = selected[0]
        if messagebox.askyesno("Confirm Delete", "Delete the selected expense?"):
            self.expenses = [e for e in self.expenses if e["id"] != item_id]
            self.save_expenses()
            self.refresh_table()

    def clear_all(self):
        """Clears all recorded expenses after confirmation."""
        if self.expenses and messagebox.askyesno("Confirm Clear", "Delete all recorded expenses?"):
            self.expenses = []
            self.save_expenses()
            self.refresh_table()

    def refresh_table(self):
        """Refreshes the table rows and recalculates total spending."""
        for row in self.tree.get_children():
            self.tree.delete(row)

        selected_filter = self.filter_var.get()
        if selected_filter == "All":
            filtered = self.expenses
        else:
            filtered = [e for e in self.expenses if e["category"] == selected_filter]

        total = 0.0
        for item in filtered:
            self.tree.insert(
                "",
                "end",
                iid=item["id"],
                values=(item["date"], item["description"], item["category"], f"{item['amount']:,.2f}")
            )
            total += item["amount"]

        self.count_label.config(text=f"Entries: {len(filtered)}")
        self.total_label.config(text=f"Total Spent: {total:,.2f}")

    def save_expenses(self):
        """Saves all expenses to a local JSON file."""
        try:
            with open(FILENAME, "w") as file:
                json.dump(self.expenses, file, indent=4)
        except Exception as e:
            print(f"Error saving expenses: {e}")

    def load_expenses(self):
        """Loads saved expenses from JSON on startup."""
        if os.path.exists(FILENAME):
            try:
                with open(FILENAME, "r") as file:
                    self.expenses = json.load(file)
                self.refresh_table()
            except Exception as e:
                print(f"Error loading expenses: {e}")


if __name__ == "__main__":
    root = tk.Tk()
    app = ExpenseTrackerApp(root)
    root.mainloop()