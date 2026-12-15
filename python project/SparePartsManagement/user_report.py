import tkinter as tk
from tkinter import ttk
import mysql.connector
from tkinter import Tk, Label, Button, Toplevel


class UserReportApp :
    def __init__(self, root):
        self.root = root
        self.root.title("User Report")
        self.root.geometry("800x400")
        self.root.resizable(False, False)
        self.root["bg"] = "cadet blue"
        # Top label
        toplabel = Label(self.root, text="Users Reports", font=("Times New Roman", 20, "bold"), bg="black", fg="gold")
        toplabel.pack(fill="x")

        # Setup the treeview for displaying user report data
        self.setup_treeview()

        # Fetch and display user report data
        self.fetch_user_report_data()

    def setup_treeview(self):
        # Create a style and configure it for the Treeview
        style = ttk.Style()
        style.configure("Treeview", background="lightblue", foreground="black", fieldbackground="lightblue")
        style.configure("Treeview.Heading", font=("Helvetica", 10, "bold"), background="gray", foreground="black")
        # Treeview widget for displaying user reports
        self.tree = ttk.Treeview(self.root, columns=("id", "username", "role"), show="headings",
                                 height=10)
        self.tree.heading("id", text="ID")
        self.tree.heading("username", text="Username")
        self.tree.heading("role", text="Role")


        self.tree.column("id", width=50,anchor="center")
        self.tree.column("username", width=200,anchor="center")
        self.tree.column("role", width=100,anchor="center")


        self.tree.pack(fill=tk.BOTH, expand=True)

    def fetch_user_report_data(self):
        # Connect to MySQL and fetch user report data
        try:
            conn = mysql.connector.connect(
                host="localhost",
                user="root",
                password="1234",
                database="SPAREPARTMANAGE"
            )
            cursor = conn.cursor()
            cursor.execute("SELECT id, username, role FROM users")  # Example query
            rows = cursor.fetchall()

            # Insert data into the Treeview
            for row in rows:
                self.tree.insert("", tk.END, values=row)

            conn.close()
        except mysql.connector.Error as e:
            print(f"Error fetching data from MySQL: {e}")


if __name__ == "__main__":
    root = tk.Tk()
    app = UserReportApp (root)
    root.mainloop()
