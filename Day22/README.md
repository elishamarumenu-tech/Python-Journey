# Python Expense Tracker

A simple and user-friendly **Expense Tracker desktop application** developed using Python and Tkinter. It helps users record daily expenses, organize spending by category, view expense history, filter transactions, and calculate total spending. All expense records are stored locally in a JSON file.

## Features

- **Add Expenses:** Enter expense descriptions, amounts, and categories.
- **Six Expense Categories:**
  - Food
  - Transport
  - Shopping
  - Bills
  - Entertainment
  - Other
- **View Expense History:** Displays recorded expenses in a table.
- **Category Filtering:** Filter expenses by their selected category.
- **Delete Selected Expense:** Remove an individual expense.
- **Clear All Expenses:** Delete all recorded expenses after confirmation.
- **Automatic Total Calculation:** Calculates total spending for the selected category or all expenses.
- **Entry Counter:** Displays the number of filtered expense records.
- **Data Persistence:** Automatically saves expense records in `expenses.json`.
- **Automatic Data Loading:** Restores previously saved expenses when the application starts.
- **Input Validation:** Handles empty, invalid, and non-positive amounts.
- **Modern GUI:** Attractive dark-themed interface.

## Technologies Used

- **Python 3** – Core programming language
- **Tkinter** – GUI development
- **ttk (Themed Tkinter)** – Dropdown menus and Treeview table
- **JSON** – Local data storage
- **OS Module** – Checks whether the data file exists
- **Datetime Module** – Generates expense dates and unique IDs

## Project Structure

```text
Python-Expense-Tracker/
│
├── expense_tracker.py
├── expenses.json
└── README.md
```

**Note:** The `expenses.json` file is automatically created when the first expense is saved.

## How to Run

### 1. Clone the Repository

```bash
git clone https://github.com/elishamarumenu-tech/Python-Journey.git
```

### 2. Navigate to the Project Folder

```bash
cd Python-Journey
```

### 3. Run the Program

```bash
python expense_tracker.py
```

**Requirements:**
- Python 3 must be installed.
- Tkinter is included with most standard Python installations.
- No external Python packages are required.

## How to Use

1. Open the Expense Tracker application.
2. Enter an expense description.
3. Enter the expense amount.
4. Select an expense category.
5. Click **Add Expense** to save the record.
6. View all expenses in the table.
7. Use **Filter by Category** to view specific expenses.
8. Select an expense and click **Delete Selected** to remove it.
9. Click **Clear All** to remove all saved expenses after confirmation.
10. View the total spending and number of entries in the summary section.

## Example Expense Records

| Date | Description | Category | Amount |
|---|---|---|---:|
| 2026-12-17 | Lunch | Food | 150.00 |
| 2026-12-17 | Bus Ticket | Transport | 50.00 |
| 2026-12-17 | Notebook | Shopping | 100.00 |
| 2026-12-17 | Electricity | Bills | 500.00 |

**Total Spent:** 800.00

*Example data for demonstration purposes.*

## Data Storage

The application stores expense records in a local JSON file named `expenses.json`.

Example:

```json
[
    {
        "id": "20261217120000123456",
        "date": "2026-12-17",
        "description": "Lunch",
        "category": "Food",
        "amount": 150.0
    }
]
```

The application automatically:
- Saves expenses when a new record is added.
- Updates the file when an expense is deleted.
- Saves changes when all expenses are cleared.
- Loads previously saved records when the application starts.

## Main Functions

| Function | Description |
|---|---|
| `setup_ui()` | Creates the graphical user interface. |
| `add_expense()` | Validates and adds a new expense. |
| `delete_expense()` | Deletes the selected expense. |
| `clear_all()` | Removes all recorded expenses after confirmation. |
| `refresh_table()` | Updates the expense table and calculates totals. |
| `save_expenses()` | Saves expense records to the JSON file. |
| `load_expenses()` | Loads previously saved expense records. |

## Concepts Learned

- Python Object-Oriented Programming (OOP)
- Tkinter GUI development
- Lists and dictionaries
- JSON file handling
- Reading and writing files
- CRUD operations (Create, Read, Update-related display, Delete)
- Data filtering using list comprehension
- Input validation
- Exception handling using `try-except`
- Date and time handling
- Automatic data persistence
- Table management using Treeview
- Mathematical calculations

## Future Improvements

- Add monthly and yearly expense reports.
- Add expense editing functionality.
- Display category-wise spending charts.
- Add a monthly budget feature.
- Add search functionality.
- Support CSV and Excel exports.
- Add date-range filtering.
- Add customizable expense categories.
- Add income tracking and savings calculation.

## Author

**JOY ELISHA**

GitHub: [elishamarumenu-tech](https://github.com/elishamarumenu-tech)

---

If you find this project useful, consider giving the repository a ⭐!

