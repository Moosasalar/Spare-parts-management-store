from tkinter import *
from tkinter import ttk, messagebox

from manage_spare import Spare
from search_spare import Search
from sell_spare import SELL
from buy_spare import BUY
from report import Report
from registration import RegistrationWindow
from about import AboutWindow
from dashboard_report import DashboardApp
import datetime

class SparePartsManagement:
    def __init__(self, root, role):
        self.root = root
        self.role = role
        self.root.title("Spare Parts Management System")
        self.root.geometry("1150x700")
        self.root.resizable(True, True)

        # Top Frame with Title and Time
        self.top_frame = Frame(self.root, bg="#3c3f41", height=80)
        self.top_frame.pack(fill=X)

        self.label_title = Label(self.top_frame, text="Spare Parts Management System", bg="#3c3f41", fg="#f2a365",
                                 font=("Times New Roman", 30, "bold"))
        self.label_title.pack(side=LEFT, padx=20)

        self.label_time = Label(self.top_frame, text="", bg="#3c3f41", fg="white", font=("Times New Roman", 18))
        self.label_time.pack(side=RIGHT, padx=20)
        self.update_time()

        # New Frame for Buttons Below Top Label
        self.navigation_frame = Frame(self.root, bg="#2b2b2b", height=60)
        self.navigation_frame.pack(fill=X, padx=10, pady=5)

        self.button_about = Button(self.navigation_frame, text="About", command=self.show_about, bg="#45494d",
                                   fg="white", bd=0, font=("Times New Roman", 10, "bold"))
        self.button_about.pack(side=RIGHT, padx=10)

        self.button_dashboard = Button(self.navigation_frame, text="Dashboard", command=self.show_dashboard, bg="#45494d", fg="white", bd=0, font=("Times New Roman", 10, "bold"))
        self.button_dashboard.pack(side=RIGHT, padx=10)

        # Main Content Frame
        self.main_frame = Frame(self.root, bg="#2b2b2b")
        self.main_frame.pack(fill=BOTH, expand=True, padx=10, pady=10)

        # Buttons Frame
        self.buttons_frame = Frame(self.main_frame, bg="#2b2b2b")
        self.buttons_frame.pack(fill=BOTH, expand=True)

        # Create and place buttons
        self.create_buttons()

        self.configure_buttons()

    def update_time(self):
        now = datetime.datetime.now()
        self.label_time.config(text=now.strftime("%Y-%m-%d %H:%M"))
        self.root.after(60000, self.update_time)  # Update every minute

    def create_buttons(self):
        button_data = [
            ("Manage Spare", self.MangeSpare_win),
            ("Search Spare", self.SearchSpare_win),
            ("Sell Spare", self.SellSpare_win),
            ("Buy Spare", self.BuySpare_win),
            ("Manage Report", self.report_win),
            ("Register User", self.open_registration),
            ("Logout", self.exit_window)
        ]

        for i, (text, command) in enumerate(button_data):
            btn = Button(self.buttons_frame, text=text, command=command, bg="#45494d", fg="white", bd=0, width=20,
                         font=("Times New Roman", 18, "bold"))
            btn.grid(row=i, column=0, pady=10)

        # Center-align buttons frame in the main content frame
        self.buttons_frame.grid_rowconfigure(len(button_data) // 1, weight=1)
        self.buttons_frame.grid_columnconfigure(0, weight=1)

    def configure_buttons(self):
        if self.role == "USER":
            self.buttons_frame.grid_slaves()  # Get all button widgets
            for btn in self.buttons_frame.grid_slaves():
                if btn.cget("text") in ["Manage Spare", "Manage Report", "Register User"]:
                    btn.config(state=DISABLED)

    def open_registration(self):
        self.new_window = Toplevel(self.root)
        self.app = RegistrationWindow(self.new_window)

    def MangeSpare_win(self):
        self.new_window = Toplevel(self.root)
        self.new_window.transient(self.root)
        self.app = Spare(self.new_window)

    def SearchSpare_win(self):
        self.new_window = Toplevel(self.root)
        self.app = Search(self.new_window)

    def BuySpare_win(self):
        self.new_window = Toplevel(self.root)
        self.app = BUY(self.new_window)

    def SellSpare_win(self):
        self.new_window = Toplevel(self.root)
        self.app = SELL(self.new_window)

    def report_win(self):
        self.new_window = Toplevel(self.root)
        self.app = Report(self.new_window)

    def exit_window(self):
        if messagebox.askyesno("Confirmation", "Are you sure you want to logout?"):
            self.root.destroy()

    def show_about(self):
        about_window = AboutWindow(self.root)
        about_window.show()

    def show_dashboard(self):
        dashboard_report_window = Toplevel(self.root)
        DashboardApp(dashboard_report_window)


if __name__ == "__main__":
    root = Tk()
    role = ""  # Set this according to your application's logic
    app = SparePartsManagement(root, role)
    root.mainloop()
