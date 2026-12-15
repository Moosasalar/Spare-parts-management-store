import tkinter as tk
from tkinter import ttk
import mysql.connector
from mysql.connector import Error
from datetime import datetime, timedelta
from tkinter import messagebox
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
import os

class MySQLTkinterApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Weekly Report")
        self.root.geometry("1100x480+250+215")
        self.root.resizable(False, False)

        # Connect to MySQL database
        try:
            self.connection = mysql.connector.connect(
                host="localhost",
                user="root",
                password="1234",
                database="SPAREPARTMANAGE"
            )
            self.cursor = self.connection.cursor()
        except Error as e:
            messagebox.showerror("Database Error", f"Error connecting to database: {e}")
            self.root.quit()

        # Get current date and calculate the start of the week (7 days ago)
        today_date = datetime.now()
        week_start_date = today_date - timedelta(days=7)

        # Create the top label with the date range for the weekly report
        toplabel = tk.Label(self.root, text=f"Weekly Report ({week_start_date.strftime('%Y-%m-%d')} - {today_date.strftime('%Y-%m-%d')})",
                            font=("Times New Roman", 14, "bold"), bg="black", width=400, fg="gold")
        toplabel.pack()

        self.std_label = ttk.Label(root, text="Total Available Stock Amount: 0")
        self.std_label.pack(pady=20)
        self.total_sale_label = ttk.Label(root, text="Total Sale: 0")
        self.total_sale_label.pack(pady=20)
        self.total_purchase_label = ttk.Label(root, text="Total Purchase: 0")
        self.total_purchase_label.pack(pady=20)

        # Save button
        save_button = tk.Button(self.root, text="Save Report", command=self.save_report,
                                font=("Times New Roman", 14, "bold"), bg="black", fg="gold")
        save_button.pack(pady=20)

        # Update labels with actual data
        self.update_report()

    def update_report(self):
        """Update the report labels with data from the database."""
        self.total_stock_amount()
        self.total_sale()
        self.total_purchase()

    def total_stock_amount(self):
        """Fetch and display the total stock amount."""
        try:
            query = "SELECT SUM(Quantity * buy_price) FROM SPARE"
            self.cursor.execute(query)
            result = self.cursor.fetchone()
            total_stock = result[0] if result[0] else 0
            self.std_label.config(text=f"Total Available Stock Amount: {total_stock:.2f}")
        except Error as e:
            messagebox.showerror("Query Error", f"Error fetching total stock amount: {e}")

    def total_sale(self):
        """Fetch and display the total sale amount for the past 7 days."""
        try:
            today_date = datetime.now().strftime("%Y-%m-%d")
            week_start_date = (datetime.now() - timedelta(days=7)).strftime("%Y-%m-%d")
            query = """SELECT SUM(total_price) FROM SELL_BILL
                       WHERE buying_date BETWEEN %s AND %s"""
            self.cursor.execute(query, (week_start_date, today_date))
            result = self.cursor.fetchone()
            total_sale = result[0] if result[0] else 0
            self.total_sale_label.config(text=f"Total Sale: {total_sale:.2f}")
        except Error as e:
            messagebox.showerror("Query Error", f"Error fetching total sale amount: {e}")

    def total_purchase(self):
        """Fetch and display the total purchase amount for the past 7 days."""
        try:
            today_date = datetime.now().strftime("%Y-%m-%d")
            week_start_date = (datetime.now() - timedelta(days=7)).strftime("%Y-%m-%d")
            query = """SELECT SUM(total_price) FROM BUY_BILL
                       WHERE buying_date BETWEEN %s AND %s"""
            self.cursor.execute(query, (week_start_date, today_date))
            result = self.cursor.fetchone()
            total_purchase = result[0] if result[0] else 0
            self.total_purchase_label.config(text=f"Total Purchase: {total_purchase:.2f}")
        except Error as e:
            messagebox.showerror("Query Error", f"Error fetching total purchase amount: {e}")

    def save_report(self):
        """Generate a PDF report and save it to the desktop."""
        try:
            # Get the current date and week start date
            today_date = datetime.now()
            week_start_date = today_date - timedelta(days=7)

            # Set up PDF file path
            desktop_path = os.path.expanduser("~/Desktop")
            pdf_path = os.path.join(desktop_path, f"Weekly_Report_{week_start_date.strftime('%Y-%m-%d')}_to_{today_date.strftime('%Y-%m-%d')}.pdf")

            # Create a PDF document
            c = canvas.Canvas(pdf_path, pagesize=letter)
            width, height = letter

            # Add content to the PDF
            c.setFont("Helvetica", 12)
            c.drawString(50, height - 50, f"Weekly Report ({week_start_date.strftime('%Y-%m-%d')} - {today_date.strftime('%Y-%m-%d')})")
            c.drawString(50, height - 80, f"Total Available Stock Amount: {self.std_label.cget('text').split(': ')[1]}")
            c.drawString(50, height - 110, f"Total Sale: {self.total_sale_label.cget('text').split(': ')[1]}")
            c.drawString(50, height - 140, f"Total Purchase: {self.total_purchase_label.cget('text').split(': ')[1]}")

            c.save()

            messagebox.showinfo("Success", f"Report saved as PDF on your desktop: {pdf_path}")
        except Exception as e:
            messagebox.showerror("Error", f"Error saving report as PDF: {e}")

    def run(self):
        # Run the Tkinter event loop
        self.root.mainloop()

    def cleanup(self):
        # Close the cursor and connection
        if hasattr(self, 'cursor') and self.cursor:
            self.cursor.close()
        if hasattr(self, 'connection') and self.connection:
            self.connection.close()
