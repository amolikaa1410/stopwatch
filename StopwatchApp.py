import tkinter as tk
from datetime import datetime
import time

class StopwatchApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Stopwatch")
        self.root.geometry("400x350")
        self.running = False
        self.start_time = 0
        self.elapsed_time = 0
        self.lap_count = 0

        # Display Label
        self.time_label = tk.Label(root, text="00:00:00", font=("Helvetica", 30), fg="black")
        self.time_label.pack(pady=10)

        # Buttons Frame
        button_frame = tk.Frame(root)
        button_frame.pack()

        self.start_button = tk.Button(button_frame, text="Start", command=self.start, width=10)
        self.start_button.grid(row=0, column=0, padx=5, pady=5)

        self.stop_button = tk.Button(button_frame, text="Stop", command=self.stop, width=10, state=tk.DISABLED)
        self.stop_button.grid(row=0, column=1, padx=5, pady=5)

        self.reset_button = tk.Button(button_frame, text="Reset", command=self.reset, width=10, state=tk.DISABLED)
        self.reset_button.grid(row=0, column=2, padx=5, pady=5)

        self.lap_button = tk.Button(button_frame, text="Lap", command=self.lap, width=10, state=tk.DISABLED)
        self.lap_button.grid(row=1, column=1, padx=5, pady=5)

        # Lap Times Display Box
        self.lap_box = tk.Listbox(root, width=40, height=10)
        self.lap_box.pack(pady=10)

    def update_time(self):
        if self.running:
            current_time = time.time()
            self.elapsed_time = current_time - self.start_time
            formatted_time = self.format_time(self.elapsed_time)
            self.time_label.config(text=formatted_time)
            self.root.after(50, self.update_time)

    def format_time(self, elapsed):
        hours = int(elapsed // 3600)
        minutes = int((elapsed % 3600) // 60)
        seconds = int(elapsed % 60)
        milliseconds = int((elapsed - int(elapsed)) * 100)
        return f"{hours:02d}:{minutes:02d}:{seconds:02d}:{milliseconds:02d}"

    def start(self):
        if not self.running:
            self.running = True
            self.start_time = time.time() - self.elapsed_time
            self.update_time()
            self.start_button.config(state=tk.DISABLED)
            self.stop_button.config(state=tk.NORMAL)
            self.reset_button.config(state=tk.NORMAL)
            self.lap_button.config(state=tk.NORMAL)

    def stop(self):
        if self.running:
            self.running = False
            self.start_button.config(state=tk.NORMAL)
            self.stop_button.config(state=tk.DISABLED)
            self.lap_button.config(state=tk.DISABLED)

    def reset(self):
        self.running = False
        self.elapsed_time = 0
        self.time_label.config(text="00:00:00")
        self.lap_box.delete(0, tk.END)
        self.lap_count = 0
        self.start_button.config(state=tk.NORMAL)
        self.stop_button.config(state=tk.DISABLED)
        self.reset_button.config(state=tk.DISABLED)
        self.lap_button.config(state=tk.DISABLED)

    def lap(self):
        if self.running:
            self.lap_count += 1
            lap_time = self.format_time(self.elapsed_time)
            self.lap_box.insert(tk.END, f"Lap {self.lap_count}: {lap_time}")

# Main Application Driver
root = tk.Tk()
app = StopwatchApp(root)
root.mainloop()
