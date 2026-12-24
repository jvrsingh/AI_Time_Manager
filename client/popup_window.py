import tkinter as tk
from tkinter import messagebox, ttk
from client.api_client import ApiClientError, TimeManagerApiClient


class CheckInPopup:
    CATEGORIES = ("Learning", "Work", "Project", "Break", "Distraction")

    def __init__(self, api_client: TimeManagerApiClient, default_minutes: int) -> None:
        self._api_client = api_client
        self._default_minutes = default_minutes
        self._status = "dismissed"

    def show(self) -> str:
        self._status = "dismissed"
        self._window = tk.Tk()
        self._window.title("AI Time Manager - Check-In")
        self._window.geometry("400x380")
        self._window.attributes("-topmost", True)

        self._build_form()
        self._window.mainloop()
        return self._status

    def _build_form(self) -> None:
        tk.Label(self._window, text="What did you work on?").pack(pady=(12, 0))
        self._task_input = tk.Entry(self._window, width=45)
        self._task_input.pack(pady=5)
        self._task_input.focus()

        tk.Label(self._window, text="Category:").pack()
        self._category_input = ttk.Combobox(self._window, values=self.CATEGORIES, state="readonly", width=42)
        self._category_input.set("Learning")
        self._category_input.pack(pady=5)

        tk.Label(self._window, text="Duration (minutes):").pack()
        self._duration_input = tk.Entry(self._window, width=45)
        self._duration_input.insert(0, str(self._default_minutes))
        self._duration_input.pack(pady=5)

        tk.Label(self._window, text="Focus Score (1 to 5):").pack()
        self._focus_input = ttk.Combobox(self._window, values=("1", "2", "3", "4", "5"), state="readonly", width=42)
        self._focus_input.set("4")
        self._focus_input.pack(pady=5)

        tk.Label(self._window, text="Notes (optional):").pack()
        self._notes_input = tk.Entry(self._window, width=45)
        self._notes_input.pack(pady=5)

        tk.Button(self._window, text="Save Log", command=self._on_save, width=16).pack(pady=(14, 5))
        tk.Button(self._window, text="Snooze 10 min", command=self._on_snooze, width=16).pack()

    def _on_save(self) -> None:
        task_name = self._task_input.get().strip()
        if not task_name:
            messagebox.showwarning("Missing Task", "Please enter what you worked on.", parent=self._window)
            return

        try:
            duration = int(self._duration_input.get().strip())
            focus = int(self._focus_input.get())
            if duration <= 0 or duration > 720:
                raise ValueError
        except ValueError:
            messagebox.showwarning("Invalid Duration", "Duration must be a whole number between 1 and 720.", parent=self._window)
            return

        notes = self._notes_input.get().strip()

        try:
            saved = self._api_client.create_log(task_name, self._category_input.get(), duration, focus, notes)
        except ApiClientError as exc:
            messagebox.showerror("API Error", str(exc), parent=self._window)
            return

        self._status = "saved"
        messagebox.showinfo("Saved", f"Logged '{saved['task_name']}' (ID #{saved['id']}).", parent=self._window)
        self._window.destroy()

    def _on_snooze(self) -> None:
        self._status = "snoozed"
        self._window.destroy()


# ==============================================================================
# FILE EXPLANATION: client/popup_window.py
# ==============================================================================
# 1. PROJECT ASPECT COMPLETED:
#    - This file provides the Desktop Check-In Form that asks you what you
#      worked on during the last hour/interval.
#    - Operation performed: Collects and validates new task input (task name,
#      category, duration, focus score, notes) from the user, then triggers
#      saving that new Activity Log to the backend.
#    - Also allows the user to "Snooze" (delay check-in) or close ("dismissed").
#
# 2. FLOW POSITION:
#    [tracker.py] --(calls show())--> [popup_window.py] --(user clicks Save)--> [api_client.py]
#    [popup_window.py] --(returns "saved" / "snoozed" / "dismissed")--> [tracker.py]
#
# 3. CLASS & METHOD BREAKDOWN:
#    - class CheckInPopup:
#        Manages one single check-in window lifecycle and its form inputs.
#    - CATEGORIES:
#        Fixed dropdown options matching CategoryType in your backend domain.
#    - def __init__(self, api_client, default_minutes):
#        Receives the HTTP client (Dependency Injection) and default duration to pre-fill.
#    - def show(self):
#        Creates the always-on-top Tkinter window, draws the form, pauses until the
#        window closes (mainloop), and returns the final action status to tracker.py.
#    - def _build_form(self):
#        Places all labels, text boxes, dropdowns, and Save/Snooze buttons on the window.
#    - def _on_save(self):
#        Runs when "Save Log" is clicked: validates empty task & numeric duration,
#        calls api_client.create_log(...), shows the saved DB ID, and closes the window.
#    - def _on_snooze(self):
#        Runs when "Snooze 10 min" is clicked: sets status to "snoozed" and closes
#        the window without calling the API.
# ==============================================================================