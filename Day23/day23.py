import tkinter as tk
from tkinter import ttk, messagebox
import json
import os

FILENAME = "students.json"


class StudentManagementApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Student Management System")
        self.root.geometry("820x560")
        self.root.resizable(False, False)
        self.root.configure(bg="#1e1e2e")

        self.students = []

        self.setup_ui()
        self.load_students()

    def setup_ui(self):
        # Header Title
        title_label = tk.Label(
            self.root,
            text="Student Management System",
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
            text=" Student Details ",
            font=("Arial", 11, "bold"),
            bg="#1e1e2e",
            fg="#a6adc8",
            padx=12,
            pady=12
        )
        form_frame.pack(side="left", fill="y", padx=(0, 15))

        # Roll Number
        tk.Label(form_frame, text="Roll Number:", font=("Arial", 10), bg="#1e1e2e", fg="#cdd6f4").pack(anchor="w", pady=(2, 0))
        self.roll_entry = tk.Entry(form_frame, font=("Arial", 11), bg="#313244", fg="#f5e0dc", insertbackground="white", relief="flat")
        self.roll_entry.pack(fill="x", ipady=5, pady=(2, 8))

        # Full Name
        tk.Label(form_frame, text="Full Name:", font=("Arial", 10), bg="#1e1e2e", fg="#cdd6f4").pack(anchor="w")
        self.name_entry = tk.Entry(form_frame, font=("Arial", 11), bg="#313244", fg="#f5e0dc", insertbackground="white", relief="flat")
        self.name_entry.pack(fill="x", ipady=5, pady=(2, 8))

        # Branch / Section
        tk.Label(form_frame, text="Branch / Section:", font=("Arial", 10), bg="#1e1e2e", fg="#cdd6f4").pack(anchor="w")
        self.branch_entry = tk.Entry(form_frame, font=("Arial", 11), bg="#313244", fg="#f5e0dc", insertbackground="white", relief="flat")
        self.branch_entry.pack(fill="x", ipady=5, pady=(2, 8))

        # Email
        tk.Label(form_frame, text="Email:", font=("Arial", 10), bg="#1e1e2e", fg="#cdd6f4").pack(anchor="w")
        self.email_entry = tk.Entry(form_frame, font=("Arial", 11), bg="#313244", fg="#f5e0dc", insertbackground="white", relief="flat")
        self.email_entry.pack(fill="x", ipady=5, pady=(2, 8))

        # CGPA / Score
        tk.Label(form_frame, text="CGPA (0 - 10):", font=("Arial", 10), bg="#1e1e2e", fg="#cdd6f4").pack(anchor="w")
        self.cgpa_entry = tk.Entry(form_frame, font=("Arial", 11), bg="#313244", fg="#f5e0dc", insertbackground="white", relief="flat")
        self.cgpa_entry.pack(fill="x", ipady=5, pady=(2, 12))

        # Form Buttons
        tk.Button(
            form_frame, text="Add Student", font=("Arial", 10, "bold"),
            bg="#a6e3a1", fg="#11111b", activebackground="#94e2d5",
            bd=0, pady=7, cursor="hand2", command=self.add_student
        ).pack(fill="x", pady=3)

        tk.Button(
            form_frame, text="Update Selected", font=("Arial", 10, "bold"),
            bg="#89b4fa", fg="#11111b", activebackground="#74c7ec",
            bd=0, pady=7, cursor="hand2", command=self.update_student
        ).pack(fill="x", pady=3)

        tk.Button(
            form_frame, text="Delete Selected", font=("Arial", 10, "bold"),
            bg="#f38ba8", fg="#11111b", activebackground="#eba0ac",
            bd=0, pady=7, cursor="hand2", command=self.delete_student
        ).pack(fill="x", pady=3)

        tk.Button(
            form_frame, text="Clear Form", font=("Arial", 10, "bold"),
            bg="#f9e2af", fg="#11111b", activebackground="#fab387",
            bd=0, pady=7, cursor="hand2", command=self.clear_form
        ).pack(fill="x", pady=3)

        # Right Panel: Search & Table
        right_frame = tk.Frame(main_frame, bg="#1e1e2e")
        right_frame.pack(side="right", fill="both", expand=True)

        # Search Bar
        search_frame = tk.Frame(right_frame, bg="#1e1e2e")
        search_frame.pack(fill="x", pady=(0, 8))

        tk.Label(search_frame, text="Search:", font=("Arial", 10), bg="#1e1e2e", fg="#cdd6f4").pack(side="left", padx=(0, 6))
        self.search_entry = tk.Entry(search_frame, font=("Arial", 11), bg="#313244", fg="#f5e0dc", insertbackground="white", relief="flat")
        self.search_entry.pack(side="left", fill="x", expand=True, ipady=4)
        self.search_entry.bind("<KeyRelease>", self.search_students)

        # Table Container
        table_frame = tk.Frame(right_frame, bg="#1e1e2e")
        table_frame.pack(fill="both", expand=True)

        columns = ("Roll No", "Name", "Branch", "Email", "CGPA")
        self.tree = ttk.Treeview(table_frame, columns=columns, show="headings", selectmode="browse")

        widths = {"Roll No": 115, "Name": 140, "Branch": 85, "Email": 150, "CGPA": 60}
        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=widths[col], anchor="center" if col in ("Roll No", "Branch", "CGPA") else "w")

        scrollbar = ttk.Scrollbar(table_frame, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)

        self.tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        self.tree.bind("<<TreeviewSelect>>", self.on_row_select)

        # Bottom Summary Bar
        summary_frame = tk.Frame(self.root, bg="#313244", padx=20, pady=10)
        summary_frame.pack(fill="x", padx=20, pady=(10, 16))

        self.count_label = tk.Label(summary_frame, text="Total Students: 0", font=("Arial", 11, "bold"), bg="#313244", fg="#cdd6f4")
        self.count_label.pack(side="left")

        self.avg_label = tk.Label(summary_frame, text="Average CGPA: 0.00", font=("Arial", 11, "bold"), bg="#313244", fg="#a6e3a1")
        self.avg_label.pack(side="right")

    def validate_inputs(self):
        roll = self.roll_entry.get().strip()
        name = self.name_entry.get().strip()
        branch = self.branch_entry.get().strip()
        email = self.email_entry.get().strip()
        cgpa_str = self.cgpa_entry.get().strip()

        if not roll or not name or not branch or not cgpa_str:
            messagebox.showwarning("Input Required", "Roll Number, Name, Branch, and CGPA are required.")
            return None

        try:
            cgpa = float(cgpa_str)
            if not (0.0 <= cgpa <= 10.0):
                messagebox.showwarning("Invalid CGPA", "CGPA must be between 0.0 and 10.0.")
                return None
        except ValueError:
            messagebox.showerror("Invalid Input", "CGPA must be a valid number.")
            return None

        return {"roll": roll, "name": name, "branch": branch, "email": email, "cgpa": cgpa}

    def add_student(self):
        record = self.validate_inputs()
        if not record:
            return

        if any(s["roll"].lower() == record["roll"].lower() for s in self.students):
            messagebox.showwarning("Duplicate Roll No", f"Roll number '{record['roll']}' already exists.")
            return

        self.students.append(record)
        self.save_students()
        self.refresh_table()
        self.clear_form()
        messagebox.showinfo("Success", "Student record added.")

    def update_student(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("Selection Required", "Select a student row to update.")
            return

        record = self.validate_inputs()
        if not record:
            return

        original_roll = selected[0]
        if any(s["roll"].lower() == record["roll"].lower() and s["roll"] != original_roll for s in self.students):
            messagebox.showwarning("Duplicate Roll No", f"Roll number '{record['roll']}' is used by another student.")
            return

        for i, s in enumerate(self.students):
            if s["roll"] == original_roll:
                self.students[i] = record
                break

        self.save_students()
        self.refresh_table()
        self.clear_form()
        messagebox.showinfo("Success", "Student record updated.")

    def delete_student(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("Selection Required", "Select a student row to delete.")
            return

        roll = selected[0]
        if messagebox.askyesno("Confirm Delete", f"Delete student with Roll No '{roll}'?"):
            self.students = [s for s in self.students if s["roll"] != roll]
            self.save_students()
            self.refresh_table()
            self.clear_form()

    def on_row_select(self, event):
        selected = self.tree.selection()
        if not selected:
            return
        values = self.tree.item(selected[0], "values")
        self.clear_form()
        self.roll_entry.insert(0, values[0])
        self.name_entry.insert(0, values[1])
        self.branch_entry.insert(0, values[2])
        self.email_entry.insert(0, values[3])
        self.cgpa_entry.insert(0, values[4])

    def search_students(self, event=None):
        query = self.search_entry.get().strip().lower()
        if not query:
            self.refresh_table()
            return

        filtered = [
            s for s in self.students
            if query in s["roll"].lower()
            or query in s["name"].lower()
            or query in s["branch"].lower()
            or query in s["email"].lower()
        ]
        self.refresh_table(filtered)

    def refresh_table(self, data=None):
        for row in self.tree.get_children():
            self.tree.delete(row)

        rows = data if data is not None else self.students
        for s in rows:
            self.tree.insert(
                "",
                "end",
                iid=s["roll"],
                values=(s["roll"], s["name"], s["branch"], s["email"], f"{s['cgpa']:.2f}")
            )

        total = len(rows)
        avg_cgpa = (sum(s["cgpa"] for s in rows) / total) if total else 0.0
        self.count_label.config(text=f"Total Students: {total}")
        self.avg_label.config(text=f"Average CGPA: {avg_cgpa:.2f}")

    def clear_form(self):
        for entry in (self.roll_entry, self.name_entry, self.branch_entry, self.email_entry, self.cgpa_entry):
            entry.delete(0, tk.END)

    def save_students(self):
        try:
            with open(FILENAME, "w", encoding="utf-8") as f:
                json.dump(self.students, f, indent=4)
        except OSError as e:
            messagebox.showerror("Save Error", f"Failed to save records: {e}")

    def load_students(self):
        if os.path.exists(FILENAME):
            try:
                with open(FILENAME, "r", encoding="utf-8") as f:
                    self.students = json.load(f)
            except (OSError, json.JSONDecodeError) as e:
                messagebox.showerror("Load Error", f"Failed to load records: {e}")
                self.students = []
        self.refresh_table()


if __name__ == "__main__":
    root = tk.Tk()
    app = StudentManagementApp(root)
    root.mainloop()