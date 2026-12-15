from tkinter import Tk, Label, Button, Toplevel
from daily_report import MySQLTkinterApp as DailyReportApp
from weekly_report import MySQLTkinterApp as WeeklyReportApp
from yearly_report import MySQLTkinterApp as YearlyReportApp
from user_report import UserReportApp  # Import the User Report class
from profit_loss_report import ProfitLossReportApp  # Import the Profit/Loss Report class
from graph_report import GraphReportApp  # Import the Graph Report class
from dashboard_report import DashboardApp  # Import the Dashboard Report class

class Report:
    def __init__(self, root):
        self.root = root
        self.root.title("Manage Reports")
        self.root.geometry("1100x615+250+82")
        self.root.resizable(False, False)
        self.root["bg"] = "cadet blue"

        # Top label
        toplabel = Label(self.root, text="Manage Reports", font=("Times New Roman", 20, "bold"), bg="black", fg="gold")
        toplabel.pack(fill="x")

        # Buttons for different reports
        Button(self.root, text="Daily Report", width=17, font=("Times New Roman", 14, "bold"), command=self.daily).place(x=145, y=48)
        Button(self.root, text="Weekly Report", width=17, font=("Times New Roman", 14, "bold"), command=self.weekly).place(x=445, y=48)
        Button(self.root, text="Yearly Report", width=17, font=("Times New Roman", 14, "bold"), command=self.yearly).place(x=745, y=48)
        Button(self.root, text="User Report", width=17, font=("Times New Roman", 14, "bold"), command=self.user_report).place(x=145, y=120)
        Button(self.root, text="Profit/Loss Report", width=17, font=("Times New Roman", 14, "bold"), command=self.profit_loss_report).place(x=445, y=120)
        Button(self.root, text="Graph Report", width=17, font=("Times New Roman", 14, "bold"), command=self.graph_report).place(x=745, y=120)
        Button(self.root, text="Dashboard Report", width=17, font=("Times New Roman", 14, "bold"), command=self.dashboard_report).place(x=445, y=190)  # New Dashboard Report button

    def daily(self):
        daily_report_window = Toplevel(self.root)
        DailyReportApp(daily_report_window)

    def weekly(self):
        weekly_report_window = Toplevel(self.root)
        WeeklyReportApp(weekly_report_window)

    def yearly(self):
        yearly_report_window = Toplevel(self.root)
        YearlyReportApp(yearly_report_window)

    def user_report(self):  # User Report
        user_report_window = Toplevel(self.root)
        UserReportApp(user_report_window)

    def profit_loss_report(self):  # Profit/Loss Report
        profit_loss_report_window = Toplevel(self.root)
        ProfitLossReportApp(profit_loss_report_window)

    def graph_report(self):  # Graph Report
        graph_report_window = Toplevel(self.root)
        GraphReportApp(graph_report_window)

    def dashboard_report(self):  # Dashboard Report
        dashboard_report_window = Toplevel(self.root)
        DashboardApp(dashboard_report_window)

if __name__ == "__main__":
    root = Tk()
    obj = Report(root)
    root.mainloop()
