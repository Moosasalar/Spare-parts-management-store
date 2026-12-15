import tkinter as tk
from tkinter import ttk
import mysql.connector
import pandas as pd
from tkinter import Tk, Label, Button, Toplevel

class ProfitLossReportApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Profit/Loss Report")
        self.root.geometry("800x400")
        self.root.resizable(False, False)
        toplabel = Label(self.root, text="Profit/Loss Reports", font=("Times New Roman", 20, "bold"), bg="black", fg="gold")
        toplabel.pack(fill="x")

        # Setup the treeview for displaying profit/loss report data
        self.setup_treeview()

        # Fetch and display profit/loss report data
        self.fetch_profit_loss_report_data()

        # Add export button
        Button(self.root, text="Export to CSV", command=self.export_to_csv).pack(pady=10)

    def setup_treeview(self):
        # Create a style and configure it for the Treeview
        style = ttk.Style()
        style.configure("Treeview", background="lightblue", foreground="black", fieldbackground="lightblue")
        style.configure("Treeview.Heading", font=("Helvetica", 10, "bold"), background="gray", foreground="black")

        # Treeview widget for displaying profit/loss reports
        self.tree = ttk.Treeview(self.root, columns=("name", "quantity_sold", "total_revenue", "total_cost", "profit_loss"), show="headings", height=10)
        self.tree.heading("name", text="Product Name")
        self.tree.heading("quantity_sold", text="Quantity Sold")
        self.tree.heading("total_revenue", text="Total Revenue")
        self.tree.heading("total_cost", text="Total Cost")
        self.tree.heading("profit_loss", text="Profit/Loss")

        self.tree.column("name", width=200, anchor="center")
        self.tree.column("quantity_sold", width=150, anchor="center")
        self.tree.column("total_revenue", width=150, anchor="center")
        self.tree.column("total_cost", width=150, anchor="center")
        self.tree.column("profit_loss", width=150, anchor="center")

        self.tree.pack(fill=tk.BOTH, expand=True)

    def fetch_profit_loss_report_data(self):
        try:
            conn = mysql.connector.connect(
                host="localhost",
                user="root",
                password="1234",
                database="SPAREPARTMANAGE"
            )
            cursor = conn.cursor()

            query = """
            SELECT
                sb.name AS product_name,
                SUM(sb.buy_qty) AS quantity_sold,
                SUM(sb.total_price) AS total_revenue,
                SUM(sp.buy_price * sb.buy_qty) AS total_cost,
                SUM(sb.total_price - sp.buy_price * sb.buy_qty) AS profit_loss
            FROM
                sell_bill sb
            JOIN
                spare sp ON sb.name = sp.Name
            GROUP BY
                sb.name;
            """
            cursor.execute(query)
            rows = cursor.fetchall()

            for row in rows:
                color = 'green' if row[4] > 0 else 'red'
                self.tree.insert("", tk.END, values=row, tags=("profit" if row[4] > 0 else "loss"))

            self.tree.tag_configure("profit", background="lightgreen")
            self.tree.tag_configure("loss", background="lightcoral")

            conn.close()
        except mysql.connector.Error as e:
            print(f"Error fetching data from MySQL: {e}")

    def export_to_csv(self):
        # Collect data from the Treeview
        rows = self.tree.get_children()
        data = [self.tree.item(row)["values"] for row in rows]

        # Create a DataFrame and save it to a CSV file
        df = pd.DataFrame(data, columns=["Product Name", "Quantity Sold", "Total Revenue", "Total Cost", "Profit/Loss"])
        df.to_csv("profit_loss_report.csv", index=False)

        print("Report exported to profit_loss_report.csv")

if __name__ == "__main__":
    root = tk.Tk()
    app = ProfitLossReportApp(root)
    root.mainloop()
