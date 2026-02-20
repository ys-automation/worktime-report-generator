import customtkinter as ctk
from gui.dashboard_frame import DashboardFrame
from gui.report_frame import ReportFrame
from gui.weekly_frame import WeeklyFrame


class WorktimeApp(ctk.CTk):

    def __init__(self):
        super().__init__()

        self.title("Worktime Report Generator by Yasar Sengül")
        self.geometry("900x600")

        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")

        self.setup_layout()

    def setup_layout(self):

        # Root Grid
        self.grid_columnconfigure(0, weight=0)
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        # Sidebar
        self.sidebar = ctk.CTkFrame(self, width=200)
        self.sidebar.grid(row=0, column=0, sticky="ns")

        self.btn_dashboard = ctk.CTkButton(
            self.sidebar, text="Dashboard", command=lambda: self.show_frame("dashboard")
        )
        self.btn_dashboard.grid(row=0, column=0, padx=20, pady=20)

        self.btn_report = ctk.CTkButton(
            self.sidebar, text="Report", command=lambda: self.show_frame("report")
        )
        self.btn_report.grid(row=1, column=0, padx=20, pady=10)

        self.btn_weekly = ctk.CTkButton(
            self.sidebar, text="Weekly", command=lambda: self.show_frame("weekly")
        )
        self.btn_weekly.grid(row=2, column=0, padx=20, pady=10)

        # Content Container
        self.container = ctk.CTkFrame(self)
        self.container.grid(row=0, column=1, sticky="nsew", padx=20, pady=20)

        self.container.grid_rowconfigure(0, weight=1)
        self.container.grid_columnconfigure(0, weight=1)

        # Frames speichern
        self.frames = {}

        for F, name in [
            (DashboardFrame, "dashboard"),
            (ReportFrame, "report"),
            (WeeklyFrame, "weekly"),
        ]:
            frame = F(self.container)
            self.frames[name] = frame
            frame.grid(row=0, column=0, sticky="nsew")

        self.show_frame("dashboard")

    def show_frame(self, name):
        for frame in self.frames.values():
            frame.grid_remove()

        self.frames[name].grid(row=0, column=0, sticky="nsew")
