# Student Management System

A beginner-friendly **Student Management System** developed using Python and Tkinter. This desktop application allows users to add, view, update, delete, and search student records through a simple graphical user interface. Student details are stored locally in a JSON file for future use.

## Features

- **Add Students:** Add student details, including roll number, name, branch/section, email, and CGPA.
- **View Students:** Display student records in a structured table.
- **Update Records:** Modify the details of an existing student.
- **Delete Students:** Delete selected student records with confirmation.
- **Search Students:** Search records by roll number, name, branch, or email.
- **Input Validation:** Check required fields and ensure CGPA is between 0 and 10.
- **Duplicate Prevention:** Prevent duplicate roll numbers.
- **Automatic Data Storage:** Save records in a JSON file.
- **Automatic Data Loading:** Load previously saved records when the application starts.
- **Student Statistics:** Display the total number of students and average CGPA.
- **Dark Theme:** Simple dark-themed graphical interface.

## Technologies Used

- Python
- Tkinter
- Tkinter ttk (Treeview and Scrollbar)
- JSON
- OS module

## Project Structure

```text
Student-Management-System/
│
├── student_management.py
├── students.json
└── README.md
```

**Note:** `students.json` is automatically created when student records are saved for the first time.

## Requirements

- Python 3.x
- Tkinter (usually included with standard Python installations)

## How to Run

1. Clone or download this project.
2. Open the project folder in VS Code or another Python editor.
3. Open the terminal.
4. Run the following command:

```bash
python student_management.py
```

## How to Use

1. Launch the application.
2. Enter the student's roll number.
3. Enter the student's full name.
4. Enter the branch or section.
5. Enter the email address (optional).
6. Enter the CGPA between 0 and 10.
7. Click **Add Student** to save the record.
8. Select a student from the table to view their details in the form.
9. Use **Update Selected** to modify the selected record.
10. Use **Delete Selected** to remove a student.
11. Use the search box to find student records.
12. Click **Clear Form** to clear the input fields.

## Data Storage

Student records are stored in `students.json` using JSON format.

Example:

```json
[
    {
        "roll": "101",
        "name": "John",
        "branch": "AIML",
        "email": "john@example.com",
        "cgpa": 8.5
    }
]
```

The application automatically saves changes and loads existing records when it starts.

## Student Statistics

The application displays:

- Total Students: Number of records currently displayed.
- Average CGPA: Average CGPA of the displayed student records.

When searching, these statistics reflect the filtered results.

## Python Concepts Used

- Object-Oriented Programming (Classes and Objects)
- Tkinter GUI Development
- Functions and Methods
- Lists and Dictionaries
- File Handling
- JSON Serialization and Deserialization
- Exception Handling
- Input Validation
- List Comprehensions
- Searching and Updating Records

## Future Improvements

- Export student records to Excel or CSV.
- Add student photo support.
- Generate student performance reports.
- Add sorting by name, roll number, and CGPA.
- Add login and authentication.
- Add a database such as SQLite or MySQL.

## Author

**JOY ELISHA**

## Support

If you find this project useful, consider giving the repository a ⭐ on GitHub!