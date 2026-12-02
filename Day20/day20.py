import tkinter as tk
from tkinter import ttk, messagebox
import time
import sys

# Optional Windows audio support; falls back to terminal bell on macOS/Linux
try:
    import winsound
    HAS_WINSOUND = True
except ImportError:
    HAS_WINSOUND = False


class AlarmClockApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Python Alarm Clock")
        self.root.geometry("420x420")
        self.root.resizable(False, False)
        self.root.configure(bg="#1e1e2e")

        self.alarm_time = None
        self.alarm_active = False

        self.setup_ui()
        self.update_clock()

    def setup_ui(self):
        # Header Title
        title_label = tk.Label(
            self.root,
            text="ALARM CLOCK",
            font=("Arial", 12, "bold"),
            bg="#1e1e2e",
            fg="#a6adc8"
        )
        title_label.pack(pady=(20, 5))

        # Live Current Time Display
        self.clock_label = tk.Label(
            self.root,
            text="",
            font=("Arial", 36, "bold"),
            bg="#1e1e2e",
            fg="#89b4fa"
        )
        self.clock_label.pack(pady=10)

        # Alarm Time Selector Container
        selector_frame = tk.LabelFrame(
            self.root,
            text=" Set Alarm Time ",
            font=("Arial", 10, "bold"),
            bg="#1e1e2e",
            fg="#cdd6f4",
            padx=15,
            pady=15
        )
        selector_frame.pack(fill="x", padx=30, pady=10)

        dropdown_container = tk.Frame(selector_frame, bg="#1e1e2e")
        dropdown_container.pack()

        # Hours Dropdown (01 - 12)
        hours = [f"{i:02d}" for i in range(1, 13)]
        self.hour_var = tk.StringVar(value="07")
        hour_cb = ttk.Combobox(dropdown_container, textvariable=self.hour_var, values=hours, width=4, state="readonly", font=("Arial", 12))
        hour_cb.pack(side="left", padx=5)

        tk.Label(dropdown_container, text=":", font=("Arial", 14, "bold"), bg="#1e1e2e", fg="#cdd6f4").pack(side="left")

        # Minutes Dropdown (00 - 59)
        minutes = [f"{i:02d}" for i in range(0, 60)]
        self.min_var = tk.StringVar(value="00")
        min_cb = ttk.Combobox(dropdown_container, textvariable=self.min_var, values=minutes, width=4, state="readonly", font=("Arial", 12))
        min_cb.pack(side="left", padx=5)

        # AM/PM Dropdown
        self.ampm_var = tk.StringVar(value="AM")
        ampm_cb = ttk.Combobox(dropdown_container, textvariable=self.ampm_var, values=["AM", "PM"], width=4, state="readonly", font=("Arial", 12))
        ampm_cb.pack(side="left", padx=5)

        # Status Label
        self.status_label = tk.Label(
            self.root,
            text="No alarm set",
            font=("Arial", 11, "italic"),
            bg="#1e1e2e",
            fg="#a6adc8"
        )
        self.status_label.pack(pady=10)

        # Action Buttons
        btn_frame = tk.Frame(self.root, bg="#1e1e2e")
        btn_frame.pack(fill="x", padx=30, pady=10)

        set_btn = tk.Button(
            btn_frame,
            text="Set Alarm",
            font=("Arial", 11, "bold"),
            bg="#a6e3a1",
            fg="#11111b",
            activebackground="#94e2d5",
            bd=0,
            pady=8,
            cursor="hand2",
            command=self.set_alarm
        )
        set_btn.pack(side="left", expand=True, fill="x", padx=(0, 5))

        cancel_btn = tk.Button(
            btn_frame,
            text="Cancel Alarm",
            font=("Arial", 11, "bold"),
            bg="#f38ba8",
            fg="#11111b",
            activebackground="#eba0ac",
            bd=0,
            pady=8,
            cursor="hand2",
            command=self.cancel_alarm
        )
        cancel_btn.pack(side="right", expand=True, fill="x", padx=(5, 0))

    def set_alarm(self):
        """Activates the alarm for the chosen time."""
        hour = self.hour_var.get()
        minute = self.min_var.get()
        ampm = self.ampm_var.get()

        self.alarm_time = f"{hour}:{minute}:00 {ampm}"
        self.alarm_active = True
        self.status_label.config(text=f"⏰ Alarm set for {hour}:{minute} {ampm}", fg="#a6e3a1")

    def cancel_alarm(self):
        """Disables any active alarm."""
        self.alarm_active = False
        self.alarm_time = None
        self.status_label.config(text="Alarm canceled", fg="#f38ba8")

    def trigger_alarm(self):
        """Plays an audio alert and shows a notification popup."""
        self.alarm_active = False
        self.status_label.config(text="Alarm triggered!", fg="#f9e2af")

        # Play sound alert
        if HAS_WINSOUND:
            for _ in range(3):
                winsound.Beep(1000, 400)
        else:
            sys.stdout.write('\a')
            sys.stdout.flush()

        messagebox.showinfo("Alarm!", f"⏰ Wake up! It is {self.alarm_time}!")
        self.status_label.config(text="No alarm set", fg="#a6adc8")

    def update_clock(self):
        """Updates the live clock every second and checks if the alarm matches."""
        current_time = time.strftime("%I:%M:%S %p")
        self.clock_label.config(text=current_time)

        if self.alarm_active and current_time == self.alarm_time:
            self.trigger_alarm()

        self.root.after(1000, self.update_clock)


if __name__ == "__main__":
    root = tk.Tk()
    app = AlarmClockApp(root)
    root.mainloop()