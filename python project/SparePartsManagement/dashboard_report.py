import tkinter as tk
from tkinter import ttk, Toplevel
import mysql.connector
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from daily_report import MySQLTkinterApp as DailyReportApp
from profit_loss_report import ProfitLossReportApp
from tkcalendar import DateEntry


class DashboardApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Dashboard")
        self.root.geometry("1100x700")
        self.root.resizable(False, False)

        # Top label
        toplabel = tk.Label(self.root, text="Dashboard", font=("Times New Roman", 24, "bold"), bg="black", fg="gold")
        toplabel.pack(fill="x")

        # Create KPI section
        self.create_kpis()

        # Create filtering section
        self.create_filters()

        # Create graph type dropdown
        self.create_graph_type_dropdown()

        # Create Graph Section
        self.create_graphs()

        # Create links to detailed reports
        self.create_report_links()

    def create_kpis(self):
        # KPI Frame
        kpi_frame = tk.Frame(self.root, bg="lightgray")
        kpi_frame.pack(fill="x", pady=10)

        # Total Sales KPI
        total_sales_label = tk.Label(kpi_frame, text="Total Sales", font=("Helvetica", 14, "bold"), bg="lightgray")
        total_sales_label.grid(row=0, column=0, padx=20, pady=10)
        self.total_sales_value = tk.Label(kpi_frame, text="Loading...", font=("Helvetica", 12, "bold"), fg="blue", bg="lightgray")
        self.total_sales_value.grid(row=1, column=0)

        # Total Profit KPI
        total_profit_label = tk.Label(kpi_frame, text="Total Profit", font=("Helvetica", 14, "bold"), bg="lightgray")
        total_profit_label.grid(row=0, column=1, padx=20, pady=10)
        self.total_profit_value = tk.Label(kpi_frame, text="Loading...", font=("Helvetica", 12, "bold"), fg="green", bg="lightgray")
        self.total_profit_value.grid(row=1, column=1)

        # Most Sold Product KPI
        most_sold_label = tk.Label(kpi_frame, text="Most Sold Product", font=("Helvetica", 14, "bold"), bg="lightgray")
        most_sold_label.grid(row=0, column=2, padx=20, pady=10)
        self.most_sold_value = tk.Label(kpi_frame, text="Loading...", font=("Helvetica", 12, "bold"), fg="purple", bg="lightgray")
        self.most_sold_value.grid(row=1, column=2)

        # Least Profit Item KPI
        least_profit_label = tk.Label(kpi_frame, text="Least Profit Item", font=("Helvetica", 14, "bold"), bg="lightgray")
        least_profit_label.grid(row=0, column=3, padx=20, pady=10)
        self.least_profit_value = tk.Label(kpi_frame, text="Loading...", font=("Helvetica", 12, "bold"), fg="red", bg="lightgray")
        self.least_profit_value.grid(row=1, column=3)

        # Load KPI Data
        self.load_kpi_data()

    def create_filters(self):
        # Filter Frame
        filter_frame = tk.Frame(self.root)
        filter_frame.pack(fill="x", pady=10)



        # Date Filter (using DateEntry for date selection)
        date_label = tk.Label(filter_frame, text="Date Range:", font=("Helvetica", 12))
        date_label.grid(row=0, column=2, padx=10)

        self.start_date = DateEntry(filter_frame, width=12, background='darkblue',
                                    foreground='white', borderwidth=2, date_pattern='y-mm-dd')
        self.start_date.grid(row=0, column=3, padx=10)

        self.end_date = DateEntry(filter_frame, width=12, background='darkblue',
                                  foreground='white', borderwidth=2, date_pattern='y-mm-dd')
        self.end_date.grid(row=0, column=4, padx=10)

        # Apply Filter Button
        filter_button = tk.Button(filter_frame, text="Apply Filter", command=self.apply_filter)
        filter_button.grid(row=0, column=5, padx=10)

    def apply_filter(self):
        start_date = self.start_date.get_date()  # Gets the selected start date
        end_date = self.end_date.get_date()  # Gets the selected end date

        # Adjust SQL query based on the selected date range
        query = f"""
        SELECT sb.name, SUM(sb.buy_qty) AS quantity_sold
        FROM sell_bill sb
        WHERE sb.buying_date BETWEEN '{start_date}' AND '{end_date}'
        GROUP BY sb.name
        """

        # Call function to update the graph with the filtered data
        self.update_graph_with_filtered_data(query)

    def create_graph_type_dropdown(self):
        # Graph Type Frame
        graph_type_frame = tk.Frame(self.root)
        graph_type_frame.pack(fill="x", pady=10)

        # Graph Type Dropdown
        graph_label = tk.Label(graph_type_frame, text="Graph Type:", font=("Helvetica", 12))
        graph_label.grid(row=0, column=0, padx=10)
        self.graph_type = ttk.Combobox(graph_type_frame, values=["Bar", "Line", "Pie"], state="readonly")
        self.graph_type.grid(row=0, column=1, padx=10)
        self.graph_type.set("Bar")

        # Button to update graph type
        graph_button = tk.Button(graph_type_frame, text="Update Graph", command=self.update_graph)
        graph_button.grid(row=0, column=2, padx=10)

    def update_graph(self):
        graph_type = self.graph_type.get()

        # Clear existing graph
        self.ax.clear()

        if graph_type == "Bar":
            self.load_sales_graph(self.ax, self.canvas)
        elif graph_type == "Line":
            self.load_sales_line_graph(self.ax, self.canvas)
        elif graph_type == "Pie":
            self.load_sales_pie_chart(self.ax, self.canvas)

    def create_graphs(self):
        # Graph Frame
        graph_frame = tk.Frame(self.root)
        graph_frame.pack(fill="both", expand=True, pady=10)

        # Create Matplotlib Figure
        self.figure, self.ax = plt.subplots(figsize=(10, 5), dpi=100)

        # Embed Matplotlib Figure in Tkinter
        self.canvas = FigureCanvasTkAgg(self.figure, graph_frame)
        self.canvas.get_tk_widget().pack(fill="both", expand=True)

        # Load and display sales graph
        self.load_sales_graph(self.ax, self.canvas)

    def load_sales_graph(self, ax, canvas):
        try:
            conn = mysql.connector.connect(
                host="localhost",
                user="root",
                password="1234",
                database="SPAREPARTMANAGE"
            )
            cursor = conn.cursor()

            # SQL Query to get sales data
            cursor.execute("""
            SELECT sb.name, SUM(sb.buy_qty) AS quantity_sold
            FROM sell_bill sb
            GROUP BY sb.name
            """)
            data = cursor.fetchall()

            # Data for graph
            product_names = [row[0] for row in data]
            quantities_sold = [row[1] for row in data]

            # Plot Bar Graph
            ax.bar(product_names, quantities_sold, color="skyblue")
            ax.set_xlabel("Product")
            ax.set_ylabel("Quantity Sold")
            ax.set_title("Sales by Product")

            canvas.draw()

            conn.close()
        except mysql.connector.Error as e:
            print(f"Error fetching sales data: {e}")

    def load_sales_line_graph(self, ax, canvas):
        # Example line graph
        ax.plot([1, 2, 3, 4], [10, 20, 15, 25], marker="o")
        ax.set_title("Line Graph Example")
        canvas.draw()

    def load_sales_pie_chart(self, ax, canvas):
        try:
            conn = mysql.connector.connect(
                host="localhost",
                user="root",
                password="1234",
                database="SPAREPARTMANAGE"
            )
            cursor = conn.cursor()

            cursor.execute("""
            SELECT sb.name, SUM(sb.buy_qty) AS quantity_sold
            FROM sell_bill sb
            GROUP BY sb.name
            """)
            data = cursor.fetchall()

            # Data for pie chart
            product_names = [row[0] for row in data]
            quantities_sold = [row[1] for row in data]

            # Plot Pie Chart
            ax.pie(quantities_sold, labels=product_names, autopct='%1.1f%%', startangle=90)
            ax.axis('equal')

            canvas.draw()

            conn.close()
        except mysql.connector.Error as e:
            print(f"Error fetching pie chart data: {e}")

    def create_report_links(self):
        # Links to Detailed Reports
        link_frame = tk.Frame(self.root)
        link_frame.pack(fill="x", pady=10)

        tk.Button(link_frame, text="Detailed Sales Report", command=self.open_sales_report).grid(row=0, column=0, padx=10)
        tk.Button(link_frame, text="Detailed Profit Report", command=self.open_profit_report).grid(row=0, column=1, padx=10)

    def open_sales_report(self):
        sales_report_window = Toplevel(self.root)
        DailyReportApp(sales_report_window)

    def open_profit_report(self):
        profit_report_window = Toplevel(self.root)
        ProfitLossReportApp(profit_report_window)

    def load_kpi_data(self):
        try:
            conn = mysql.connector.connect(
                host="localhost",
                user="root",
                password="1234",
                database="SPAREPARTMANAGE"
            )
            cursor = conn.cursor()

            # Get total sales
            cursor.execute("SELECT SUM(total_price) FROM sell_bill")
            total_sales = cursor.fetchone()[0] or 0
            self.total_sales_value.config(text=f"Rs.{total_sales:,.2f}")

            # Get total profit
            cursor.execute("""
            SELECT SUM(sb.total_price - sp.buy_price * sb.buy_qty) AS total_profit
            FROM sell_bill sb
            JOIN spare sp ON sb.name = sp.Name
            """)
            total_profit = cursor.fetchone()[0] or 0
            self.total_profit_value.config(text=f"Rs.{total_profit:,.2f}")

            # Get most sold product
            cursor.execute("""
            SELECT sb.name, SUM(sb.buy_qty) AS quantity_sold
            FROM sell_bill sb
            GROUP BY sb.name
            ORDER BY quantity_sold DESC
            LIMIT 1
            """)
            most_sold_product = cursor.fetchone()
            self.most_sold_value.config(text=f"{most_sold_product[0]} ({most_sold_product[1]} units)")

            # Get least profit item
            cursor.execute("""
            SELECT sb.name, SUM(sb.total_price - sp.buy_price * sb.buy_qty) AS profit
            FROM sell_bill sb
            JOIN spare sp ON sb.name = sp.Name
            GROUP BY sb.name
            ORDER BY profit ASC
            LIMIT 1
            """)
            least_profit_item = cursor.fetchone()
            self.least_profit_value.config(text=f"{least_profit_item[0]} (Rs.{least_profit_item[1]:,.2f})")

            conn.close()
        except mysql.connector.Error as e:
            print(f"Error fetching KPI data: {e}")

    def update_graph_with_filtered_data(self, query):
        try:
            conn = mysql.connector.connect(
                host="localhost",
                user="root",
                password="1234",
                database="SPAREPARTMANAGE"
            )
            cursor = conn.cursor()

            # Execute the filtered query
            cursor.execute(query)
            data = cursor.fetchall()

            # Extract data for the graph
            product_names = [row[0] for row in data]
            quantities_sold = [row[1] for row in data]

            # Clear the previous graph
            self.ax.clear()

            # Plot the new data
            self.ax.bar(product_names, quantities_sold, color="skyblue")
            self.ax.set_xlabel("Product")
            self.ax.set_ylabel("Quantity Sold")
            self.ax.set_title(f"Sales from {self.start_date.get()} to {self.end_date.get()}")

            # Redraw the canvas with the updated graph
            self.canvas.draw()

            conn.close()
        except mysql.connector.Error as e:
            print(f"Error fetching filtered data: {e}")


if __name__ == "__main__":
    root = tk.Tk()
    app = DashboardApp(root)
    root.mainloop()
