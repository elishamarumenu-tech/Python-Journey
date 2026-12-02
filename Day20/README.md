# Python Alarm Clock

A simple and interactive **Alarm Clock desktop application** built using Python and Tkinter. It displays the current system time, allows users to set an alarm using hour, minute, and AM/PM selections, and provides an audio alert when the selected time is reached.

## Features

- **Live Digital Clock:** Displays the current time in 12-hour format.
- **Set Alarm:** Choose the desired hour, minute, and AM/PM.
- **Cancel Alarm:** Cancel an active alarm at any time.
- **Audio Alert:** Plays three beep sounds when the alarm triggers on Windows.
- **Cross-Platform Fallback:** Uses the terminal bell on macOS/Linux when Windows audio support is unavailable.
- **Alarm Notification:** Displays a popup message when the alarm goes off.
- **Alarm Status:** Shows whether an alarm is set, canceled, or triggered.
- **Automatic Updates:** Refreshes the clock every second.
- **Modern GUI:** Attractive dark-themed interface.

## Technologies Used

- **Python 3**
- **Tkinter** – GUI development
- **ttk (Themed Tkinter)** – Dropdown menus
- **Time Module** – Retrieves and formats the current system time
- **Winsound** – Windows beep sound support
- **Sys Module** – Terminal bell fallback
- **Messagebox** – Alarm notification popup

## Project Structure

```text
Python-Alarm-Clock/
│
├── alarm_clock.py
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
python alarm_clock.py
```

**Note:** Python 3 must be installed. Tkinter is included with most standard Python installations. The `winsound` module is available only on Windows.

## How to Use

1. Open the Alarm Clock application.
2. View the current time displayed on the screen.
3. Select the desired hour.
4. Select the desired minute.
5. Choose AM or PM.
6. Click **Set Alarm** to activate the alarm.
7. The application checks the current time every second.
8. When the selected time is reached, an audio alert and notification popup appear.
9. Click **Cancel Alarm** to disable an active alarm.

## Example

Suppose the current time is 06:45:00 AM and you set the alarm for 06:46 AM.

| Setting | Value |
|---|---|
| Hour | 06 |
| Minute | 46 |
| Period | AM |
| Alarm Time | 06:46:00 AM |

When the system clock reaches 06:46:00 AM, the alarm triggers.

## Main Functions

| Function | Description |
|---|---|
| `setup_ui()` | Creates the graphical user interface. |
| `set_alarm()` | Activates the alarm for the selected time. |
| `cancel_alarm()` | Disables the active alarm. |
| `trigger_alarm()` | Plays the sound alert and displays a notification. |
| `update_clock()` | Updates the digital clock and checks the alarm every second. |

## Concepts Learned

- Python Object-Oriented Programming (OOP)
- Tkinter GUI development
- Labels, buttons, frames, and dropdown menus
- Python `time` module
- Time formatting using `strftime()`
- Repeated scheduling using `root.after()`
- Conditional statements
- Boolean variables and application states
- Cross-platform module handling using `try-except`
- Sound alerts using `winsound`
- Event-driven programming

## Important Notes

- The alarm uses your computer's system clock.
- The application must remain open for the alarm to trigger.
- On Windows, the application uses `winsound.Beep()` for audio alerts.
- On macOS and Linux, it uses a terminal bell, which may not produce an audible sound depending on terminal settings.
- The application supports one active alarm at a time.

## Future Improvements

- Add multiple alarms.
- Add custom alarm sounds.
- Add a Snooze button.
- Add a 24-hour clock option.
- Add recurring alarms for selected days.
- Add an alarm history feature.
- Improve the interface with additional themes.

## Author

**JOY ELISHA**

GitHub: [elishamarumenu-tech](https://github.com/elishamarumenu-tech)

---

If you find this project useful, consider giving the repository a ⭐!

