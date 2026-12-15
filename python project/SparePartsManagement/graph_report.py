import tkinter as tk
from tkinter import ttk
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import mysql.connector

class GraphReportApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Graph Report")
        self.root.geometry("800x600")
        self.root.resizable(False, False)

        # Setup the graph
        self.setup_graph()

    def setup_graph(self):
        # Create a frame for the matplotlib plot
        plot_frame = tk.Frame(self.root)
        plot_frame.pack(fill=tk.BOTH, expand=True)

        # Create a matplotlib figure and axis
        self.figure, self.ax = plt.subplots(figsize=(8, 5), dpi=100)
        self.ax.set_title("Sales Data")

        # Create a canvas to embed the matplotlib figure
        self.canvas = FigureCanvasTkAgg(self.figure, master=plot_frame)
        self.canvas.draw()
        self.canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)

        # Fetch and plot data
        self.fetch_and_plot_data()

    def fetch_and_plot_data(self):
        try:
            conn = mysql.connector.connect(
                host="localhost",
                user="root",
                password="1234",
                database="SPAREPARTMANAGE"
            )
            cursor = conn.cursor()

            # SQL query to get sales data
            query = """
            SELECT
                sb.name AS product_name,
                SUM(sb.buy_qty) AS quantity_sold
            FROM
                sell_bill sb
            GROUP BY
                sb.name;
            """
            cursor.execute(query)
            data = cursor.fetchall()

            # Prepare data for plotting
            product_names = [row[0] for row in data]
            quantities_sold = [row[1] for row in data]

            # Clear the previous plot
            self.ax.clear()
            self.ax.bar(product_names, quantities_sold, color='blue')
            self.ax.set_xlabel('Product Name')
            self.ax.set_ylabel('Quantity Sold')
            self.ax.set_title('Sales Data')

            # Draw the updated plot
            self.canvas.draw()

            conn.close()
        except mysql.connector.Error as e:
            print(f"Error fetching data from MySQL: {e}")

if __name__ == "__main__":
    root = tk.Tk()
    app = GraphReportApp(root)
    root.mainloop()
