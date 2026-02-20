import customtkinter as ctk
from core.time_calculator import calculate_worktime


class ReportFrame(ctk.CTkFrame):

    def __init__(self, parent):
        super().__init__(parent)
        self.setup_layout()

    # ==========================================================
    # UI
    # ==========================================================

    def setup_layout(self):

        self.grid_columnconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=2)

        # Titel
        title = ctk.CTkLabel(
            self, text="Worktime Calculation", font=ctk.CTkFont(size=22, weight="bold")
        )
        title.grid(row=0, column=0, columnspan=2, pady=(30, 20))

        # Start
        ctk.CTkLabel(self, text="Start (HH:MM)").grid(
            row=1, column=0, padx=20, pady=10, sticky="e"
        )

        self.start_entry = ctk.CTkEntry(self)
        self.start_entry.grid(row=1, column=1, padx=20, pady=10, sticky="ew")

        # Ende
        ctk.CTkLabel(self, text="Ende (HH:MM)").grid(
            row=2, column=0, padx=20, pady=10, sticky="e"
        )

        self.end_entry = ctk.CTkEntry(self)
        self.end_entry.grid(row=2, column=1, padx=20, pady=10, sticky="ew")

        # Pause
        ctk.CTkLabel(self, text="Pause (Minuten)").grid(
            row=3, column=0, padx=20, pady=10, sticky="e"
        )

        self.pause_entry = ctk.CTkEntry(self)
        self.pause_entry.grid(row=3, column=1, padx=20, pady=10, sticky="ew")

        # Button
        calc_button = ctk.CTkButton(self, text="Berechnen", command=self.calculate)
        calc_button.grid(row=4, column=0, columnspan=2, pady=20)

        # Ergebnis
        self.result_label = ctk.CTkLabel(
            self, text="", font=ctk.CTkFont(size=16, weight="bold")
        )
        self.result_label.grid(row=5, column=0, columnspan=2, pady=10)

    # ==========================================================
    # LOGIK
    # ==========================================================

    def calculate(self):

        start = self.start_entry.get().strip()
        end = self.end_entry.get().strip()
        pause_raw = self.pause_entry.get().strip()

        # Leere Felder
        if not start or not end or not pause_raw:
            self.result_label.configure(text="Alle Felder ausfüllen.", text_color="red")
            return

        # Format prüfen
        if not self._validate_time(start) or not self._validate_time(end):
            self.result_label.configure(
                text="Zeitformat muss HH:MM sein (z.B. 08:00).", text_color="red"
            )
            return

        # Pause prüfen
        try:
            pause = int(pause_raw)
        except ValueError:
            self.result_label.configure(
                text="Pause muss eine ganze Zahl sein.", text_color="red"
            )
            return

        # Berechnung
        try:
            hours = calculate_worktime(start, end, pause)

            target_hours = 8.0
            diff = hours - target_hours

            if diff > 0:
                overtime_text = f"Überstunden: +{diff:.2f}"
            elif diff < 0:
                overtime_text = f"Minusstunden: {diff:.2f}"
            else:
                overtime_text = "Keine Überstunden"

            self.result_label.configure(
                text=f"Gesamtstunden: {hours:.2f}\n{overtime_text}", text_color="white"
            )

        except Exception:
            self.result_label.configure(text="Zeitangaben ungültig.", text_color="red")

    def _validate_time(self, value: str) -> bool:

        if len(value) != 5:
            return False

        if value[2] != ":":
            return False

        hh, mm = value.split(":")

        if not (hh.isdigit() and mm.isdigit()):
            return False

        h = int(hh)
        m = int(mm)

        if not (0 <= h <= 23):
            return False

        if not (0 <= m <= 59):
            return False

        return True
