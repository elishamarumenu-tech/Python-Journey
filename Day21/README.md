# Python Random Quote Generator

A simple and interactive **Random Quote Generator desktop application** built using Python and Tkinter. It displays randomly selected motivational, inspirational, wisdom, and technology-related quotes. Users can filter quotes by category and copy their favorite quotes to the clipboard.

## Features

- **Random Quote Generation:** Displays a random quote from the quote database.
- **Category Filtering:** Choose from four options:
  - All
  - Inspiration
  - Tech & Coding
  - Wisdom
- **New Quote:** Generate another random quote with one click.
- **Copy Quote:** Copy the displayed quote and author's name to the clipboard.
- **Avoid Repetition:** Prevents the same quote from appearing consecutively when multiple quotes are available in the selected category.
- **Author Display:** Shows the author below each quote.
- **Automatic Quote Display:** Generates a quote when the application starts.
- **Modern GUI:** Attractive dark-themed interface with a quote display card.

## Technologies Used

- **Python 3**
- **Tkinter** – GUI development
- **ttk (Themed Tkinter)** – Category dropdown menu
- **Random Module** – Random quote selection
- **Messagebox** – Copy confirmation popup
- **Clipboard Functions** – Copy quotes to the system clipboard

## Project Structure

```text
Python-Random-Quote-Generator/
│
├── quote_generator.py
└── README.md
```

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
python quote_generator.py
```

**Note:** Python 3 must be installed. Tkinter is included with most standard Python installations. No external libraries are required.

## How to Use

1. Open the Random Quote Generator application.
2. A random quote appears automatically.
3. Select a category from the dropdown menu.
4. Click **New Quote** to generate another quote.
5. Click **Copy Quote** to copy the quote and author's name.
6. Paste the copied quote wherever you need it.

## Available Categories

| Category | Description |
|---|---|
| Inspiration | Motivational quotes about success and personal growth. |
| Tech & Coding | Quotes related to programming and software development. |
| Wisdom | Quotes about knowledge, life, and experience. |
| All | Displays quotes from every category. |

## Example Output

```text
"The only way to do great work is to love what you do."

— Steve Jobs
```

## Main Functions

| Function | Description |
|---|---|
| `setup_ui()` | Creates the graphical user interface. |
| `generate_quote()` | Selects and displays a random quote based on the chosen category. |
| `copy_to_clipboard()` | Copies the current quote and author to the clipboard. |

## Concepts Learned

- Python Object-Oriented Programming (OOP)
- Tkinter GUI development
- Lists and dictionaries
- Random selection using `random.choice()`
- List comprehension and filtering
- Conditional statements
- Functions and class methods
- Event handling
- Clipboard operations
- Avoiding consecutive duplicate selections

## Future Improvements

- Add more quotes and categories.
- Add a Favorite Quotes feature.
- Save favorite quotes in a JSON file.
- Add a daily quote notification.
- Add a search option for quotes.
- Add social media sharing.
- Improve the interface with additional themes.

## Author

**JOY ELISHA**

GitHub: [elishamarumenu-tech](https://github.com/elishamarumenu-tech)

---

If you find this project useful, consider giving the repository a ⭐!                 


                                                                
                                                                