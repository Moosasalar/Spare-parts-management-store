from datetime import datetime
from tkinter import *
from tkinter import Tk
from tkinter import ttk
import tkinter as tk
from tkinter import messagebox
import mysql.connector

class SELL:
    def __init__(self, root):
        self.root = root
        self.root.title("Spare Parts Management System")
        self.root.geometry("1000x500+200+50")
        self.root.resizable(False, False)
        self.root["bg"] = "#3c3f41"

        label = Label(self.root, text="SELL SPARE PARTS", bg="#3c3f41", fg="#f2a365",
                      font=("Time New Roman", 20, "bold"))
        label.pack(fill=X)

        # Entry fields for spare part details
        self.id_value = IntVar()
        label_id = Label(self.root, text="ID", font=("Time New Roman", 12, "bold"), bg="cadet blue", fg="white").place(
            x=20, y=50)
        id_entry = Entry(self.root, width=30, textvariable=self.id_value, state="readonly").place(x=160, y=55)

        self.name = StringVar()
        label_name = Label(self.root, text="Name", font=("Time New Roman", 12, "bold"), bg="cadet blue",
                           fg="white").place(x=20, y=100)
        name_entry = Entry(self.root, width=30, textvariable=self.name, state="readonly").place(x=160, y=105)

        self.buy_qty = StringVar()
        label_qty = Label(self.root, text=" Sale Quantity", font=("Time New Roman", 12, "bold"), bg="cadet blue",
                          fg="white").place(x=20, y=150)
        qty_entry = Entry(self.root, width=30, textvariable=self.buy_qty).place(x=160, y=155)

        self.price = StringVar()
        label_price = Label(self.root, text="Price", font=("Time New Roman", 12, "bold"), bg="cadet blue",
                            fg="white").place(x=20, y=200)
        price_entry = Entry(self.root, width=30, textvariable=self.price, state="readonly").place(x=160, y=205)

        self.date = StringVar(value=datetime.now().strftime("%d/%m/%Y"))
        label_date = Label(self.root, text="Date", font=("Time New Roman", 12, "bold"), bg="cadet blue",
                           fg="white").place(x=20, y=250)
        date_entry = Entry(self.root, width=30, textvariable=self.date, state="readonly").place(x=160, y=255)

        # Search field and button
        self.search_value = StringVar()
        search_label = Label(self.root, text="Search by ID/Name", font=("Time New Roman", 12, "bold"), bg="cadet blue",
                             fg="white").place(x=400, y=50)
        search_entry = Entry(self.root, width=30, textvariable=self.search_value).place(x=580, y=55)

        search_button = Button(self.root, text="Search", command=self.search_data,
                               font=("Time New Roman", 12, "bold"), bg="black", fg="gold")
        search_button.place(x=800, y=50)

        # Separator frame
        sep_frame = Frame(self.root, bd=5, width=4, height=500, bg="black")
        sep_frame.place(x=360, y=60)

        # Treeview frame
        Tree_frame = Frame(self.root, bd=5, width=700, height=450, bg="cadet blue", relief=RIDGE)
        Tree_frame.place(x=380, y=100)

        scroll_x = Scrollbar(Tree_frame, orient=HORIZONTAL)
        scroll_y = Scrollbar(Tree_frame, orient=VERTICAL)

        self.spare_tree = ttk.Treeview(Tree_frame, columns=("ID", "Name", "Qty", "Sale Price"), xscrollcommand=scroll_x.set,
                                       yscrollcommand=scroll_y.set)

        scroll_x.pack(side=BOTTOM, fill=X)
        scroll_y.pack(side=RIGHT, fill=Y)

        self.spare_tree.heading("ID", text="ID")
        self.spare_tree.heading("Name", text="Name")
        self.spare_tree.heading("Qty", text="Quantity")
        self.spare_tree.heading("Sale Price", text="Sale Price")

        self.spare_tree["show"] = "headings"
        self.spare_tree.column("ID", width=100)
        self.spare_tree.column("Name", width=200)
        self.spare_tree.column("Qty", width=100)
        self.spare_tree.column("Sale Price", width=100)

        self.spare_tree.pack(fill=BOTH, expand=1)
        self.spare_tree.bind("<ButtonRelease-1>", self.on_spare_select)

        self.fetch_data()

        # Buttons for functionality
        sell_button = Button(self.root, text="Sell Spare", command=self.generate_bill,
                             font=("Time New Roman", 14, "bold"), bg="black", fg="gold")
        sell_button.place(x=160, y=320)

        clear_button = Button(self.root, text="Clear", command=self.clear_entry, font=("Time New Roman", 14, "bold"),
                              bg="black", fg="gold")
        clear_button.place(x=160, y=380)

    def fetch_data(self):
        """Fetch all spare parts data from the database and display in the treeview."""
        try:
            conn = mysql.connector.connect(host="localhost", user="root", password="1234", database="SPAREPARTMANAGE")
            cursor = conn.cursor()
            cursor.execute("SELECT ID, Name, Quantity, sale_price FROM SPARE")
            rows = cursor.fetchall()
            if rows:
                self.spare_tree.delete(*self.spare_tree.get_children())
                for row in rows:
                    self.spare_tree.insert("", END, values=row)
            conn.close()
        except mysql.connector.Error as e:
            messagebox.showerror("Error", f"Error fetching data: {e}")

    def search_data(self):
        """Search for spare parts by ID or Name and display the results in the treeview."""
        search_text = self.search_value.get()
        try:
            conn = mysql.connector.connect(host="localhost", user="root", password="1234", database="SPAREPARTMANAGE")
            cursor = conn.cursor()

            # Search by ID or Name
            query = "SELECT ID, Name, Quantity, sale_price FROM SPARE WHERE ID LIKE %s OR Name LIKE %s"
            cursor.execute(query, ('%' + search_text + '%', '%' + search_text + '%'))
            rows = cursor.fetchall()

            if rows:
                self.spare_tree.delete(*self.spare_tree.get_children())  # Clear existing treeview data
                for row in rows:
                    self.spare_tree.insert("", END, values=row)  # Insert the new search results
            else:
                messagebox.showinfo("Info", "No matching spare parts found.")

            conn.close()
        except mysql.connector.Error as e:
            messagebox.showerror("Error", f"Error searching data: {e}")

    def on_spare_select(self, event):
        """Handle selection of a spare part from the treeview."""
        selected_item = self.spare_tree.focus()
        item_data = self.spare_tree.item(selected_item)
        row = item_data["values"]
        if row:
            self.id_value.set(row[0])
            self.name.set(row[1])
            self.price.set(row[3])  # Use sale_price from the selected item
            print("Selected Item Data:", row)  # Debug statement

    def generate_bill(self):
        """Process the selling of the selected spare part."""
        try:
            buy_qty = int(self.buy_qty.get())
            sale_price = float(self.price.get())
            total_cost = buy_qty * sale_price

            selected_id = self.id_value.get()
            print("Selected ID for Sale:", selected_id)  # Debug statement
            print("Buy Quantity:", buy_qty)  # Debug statement
            print("Sale Price:", sale_price)  # Debug statement

            # Check if the selected ID is valid and greater than 0
            if not selected_id or selected_id <= 0:
                messagebox.showwarning("Warning", "Please select a valid spare part to sell.")
                return

            conn = mysql.connector.connect(host="localhost", user="root", password="1234", database="SPAREPARTMANAGE")
            cursor = conn.cursor()

            # Fetch available quantity of selected spare part
            cursor.execute("SELECT Quantity FROM SPARE WHERE ID = %s", (selected_id,))
            result = cursor.fetchone()
            print("Database Query Result:", result)  # Debug statement

            if result:
                available_qty = result[0]

                if buy_qty > available_qty:
                    messagebox.showerror("Error", "Insufficient quantity in stock.")
                else:
                    # Update the new quantity in the SPARE table
                    new_qty = available_qty - buy_qty
                    cursor.execute("UPDATE SPARE SET Quantity = %s WHERE ID = %s", (new_qty, selected_id))

                    # Insert the transaction into Sell_Bill table
                    buying_date = datetime.now().strftime("%Y-%m-%d")  # MySQL-compatible date format
                    cursor.execute(
                        "INSERT INTO Sell_Bill (name, buy_qty, total_price, buying_date) VALUES (%s, %s, %s, %s)",
                        (self.name.get(), buy_qty, total_cost, buying_date))

                    conn.commit()
                    messagebox.showinfo("Success", f"Transaction Successful! Total Cost: {total_cost}")

                    # Refresh the spare parts list and clear input fields
                    self.fetch_data()
                    self.clear_entry()
            else:
                messagebox.showwarning("Warning", "No spare part found with the selected ID.")

            conn.close()
        except Exception as e:
            messagebox.showerror("Error", f"Error in transaction: {e}")

    def clear_entry(self):
        """Clear all input fields."""
        self.id_value.set("")
        self.name.set("")
        self.buy_qty.set("")
        self.price.set("")
        self.date.set(datetime.now().strftime("%d/%m/%Y"))
        self.fetch_data()

if __name__ == "__main__":
    root = Tk()
    obj = SELL(root)
    root.mainloop()
