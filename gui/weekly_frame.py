import customtkinter as ctk
from core.time_calculator import calculate_worktime
import re

DEBUG = False


class WeeklyFrame(ctk.CTkFrame):

    DAYS = ["Mo", "Di", "Mi", "Do", "Fr", "Sa", "So"]

    def __init__(self, parent):
        super().__init__(parent)
        self.entries = {}
        self.setup_layout()

    def setup_layout(self):

        self.grid_columnconfigure(4, weight=1)

        title = ctk.CTkLabel(
            self, text="Wochenübersicht", font=ctk.CTkFont(size=22, weight="bold")
        )
        title.grid(row=0, column=0, columnspan=5, pady=20)

        # Header
        headers = ["Tag", "Start", "Ende", "Pause", "Stunden"]

        for col, header in enumerate(headers):
            ctk.CTkLabel(self, text=header).grid(row=1, column=col, padx=10, pady=5)

        # Eingabefelder pro Tag
        for row, day in enumerate(self.DAYS, start=2):

            ctk.CTkLabel(self, text=day).grid(row=row, column=0, padx=10, pady=5)

            start_entry = ctk.CTkEntry(self, width=80)
            start_entry.grid(row=row, column=1, padx=5)

            end_entry = ctk.CTkEntry(self, width=80)
            end_entry.grid(row=row, column=2, padx=5)

            pause_entry = ctk.CTkEntry(self, width=60)
            pause_entry.grid(row=row, column=3, padx=5)

            hours_label = ctk.CTkLabel(self, text="0.00")
            hours_label.grid(row=row, column=4, padx=5)

            self.entries[day] = {
                "start": start_entry,
                "end": end_entry,
                "pause": pause_entry,
                "hours": hours_label,
            }

        # Button
        calc_button = ctk.CTkButton(
            self, text="Woche berechnen", command=self.calculate_week
        )
        calc_button.grid(row=10, column=0, columnspan=5, pady=20)

        # Ergebnis
        self.total_label = ctk.CTkLabel(
            self, text="Wochenstunden: 0.00", font=ctk.CTkFont(size=18, weight="bold")
        )
        self.total_label.grid(row=11, column=0, columnspan=5, pady=(20, 5))

        self.overtime_label = ctk.CTkLabel(
            self, text="Wochen-Überstunden: 0.00", font=ctk.CTkFont(size=16)
        )
        self.overtime_label.grid(row=12, column=0, columnspan=5)

    # -------------------------------------------------
    # Berechnung
    # -------------------------------------------------

    def calculate_week(self):

        total_hours = 0.0

        for day, widgets in self.entries.items():

            start = widgets["start"].get().strip()
            end = widgets["end"].get().strip()
            pause_str = widgets["pause"].get().strip()

            widgets["hours"].configure(text_color="white")

            # Wenn alles leer → ignorieren
            if start == "" and end == "" and pause_str == "":
                widgets["hours"].configure(text="0.00")
                continue

            try:
                # Teilweise ausgefüllt → Fehler
                if not start or not end or not pause_str:
                    raise ValueError("Incomplete input")

                if not self.is_valid_time(start) or not self.is_valid_time(end):
                    raise ValueError("Invalid time format")

                if not pause_str.isdigit():
                    raise ValueError("Pause must be number")

                pause = int(pause_str)

                # Ende muss nach Start liegen
                if self.time_to_minutes(end) <= self.time_to_minutes(start):
                    raise ValueError("End before start")

                hours = calculate_worktime(start, end, pause)

                if hours < 0 or hours > 24:
                    raise ValueError("Invalid hours result")

                widgets["hours"].configure(text=f"{hours:.2f}")
                total_hours += hours

            except Exception:
                widgets["hours"].configure(text="Error", text_color="#E53935")

        # Wochenberechnung
        target_week = 40.0
        overtime = total_hours - target_week

        self.total_label.configure(text=f"Wochenstunden: {total_hours:.2f}")

        self.overtime_label.configure(text=f"Wochen-Überstunden: {overtime:+.2f}")

        if overtime > 0:
            self.overtime_label.configure(text_color="#4CAF50")
        elif overtime < 0:
            self.overtime_label.configure(text_color="#E53935")
        else:
            self.overtime_label.configure(text_color="white")

    # -------------------------------------------------
    # Helper
    # -------------------------------------------------

    def is_valid_time(self, time_str):
        pattern = r"^\d{2}:\d{2}$"
        if not re.match(pattern, time_str):
            return False

        hours, minutes = map(int, time_str.split(":"))
        return 0 <= hours <= 23 and 0 <= minutes <= 59

    def time_to_minutes(self, time_str):
        hours, minutes = map(int, time_str.split(":"))
        return hours * 60 + minutes
