import time
from client.api_client import TimeManagerApiClient
from client.popup_window import CheckInPopup


class TrackerApp:
    def __init__(self, api_client: TimeManagerApiClient, interval_minutes: int = 60, snooze_minutes: int = 10, popup_immediately: bool = False) -> None:
        self._api_client = api_client
        self._interval_minutes = interval_minutes
        self._snooze_minutes = snooze_minutes
        self._popup_immediately = popup_immediately

    def run(self) -> None:
        print(f"Tracker started (interval: {self._interval_minutes} min). Press Ctrl+C to stop.")
        first_run = True

        try:
            while True:
                if first_run and self._popup_immediately:
                    first_run = False
                else:
                    print(f"Waiting {self._interval_minutes} minute(s) until next check-in...")
                    time.sleep(self._interval_minutes * 60)

                popup = CheckInPopup(api_client=self._api_client, default_minutes=self._interval_minutes)
                status = popup.show()
                print(f"Check-in finished with status: {status}")

                if status == "snoozed":
                    print(f"Snoozing for {self._snooze_minutes} minutes...")
                    time.sleep(self._snooze_minutes * 60)
        except KeyboardInterrupt:
            print("Tracker stopped cleanly.")


def main() -> None:
    api_client = TimeManagerApiClient(base_url="http://127.0.0.1:8000")
    app = TrackerApp(api_client=api_client, interval_minutes=60, snooze_minutes=10, popup_immediately=True)
    app.run()


if __name__ == "__main__":
    main()


# ==============================================================================
# FILE EXPLANATION: client/tracker.py
# ==============================================================================
# 1. PROJECT ASPECT COMPLETED:
#    - This file is the Background Timer / Scheduler for your desktop check-ins.
#    - Operation performed: Runs continuously in the background, waits for your
#      configured interval (e.g., 60 min), opens the check-in popup, handles
#      snooze delays (10 min), and repeats all day until you press Ctrl+C.
#    - It does NOT draw UI widgets or send HTTP requests directly; it coordinates
#      when popup_window.py should open.
#
# 2. FLOW POSITION:
#    [You run `python -m client.tracker`] --> [main()] --> [TrackerApp.run() loop]
#      --> waits N minutes --> opens [CheckInPopup] --> gets status --> repeats
#
# 3. CLASS & FUNCTION BREAKDOWN:
#    - class TrackerApp:
#        Controls the timer loop and snooze scheduling.
#    - def __init__(self, api_client, interval_minutes, snooze_minutes, popup_immediately):
#        Stores the HTTP client and timer settings (60 min interval, 10 min snooze).
#    - def run(self):
#        Executes the infinite while loop: sleeps for interval_minutes, creates a
#        fresh CheckInPopup, waits for it to finish, and sleeps 10 min if snoozed.
#    - def main():
#        Entry point (Composition Root): wires TimeManagerApiClient into TrackerApp
#        and starts the loop.
#    - if __name__ == "__main__":
#        Ensures main() only runs when you execute this file directly.
# ==============================================================================