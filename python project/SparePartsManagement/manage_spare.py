from tkinter import *
from tkinter import ttk
import tkinter as tk
from tkinter import messagebox
import mysql.connector
from tkcalendar import DateEntry
import datetime


class Spare:
    def __init__(self, root):
        self.root = root
        self.root.title("Spare Parts Management System")
        self.root.geometry("1100x715+250+82")
        self.root.resizable(False, False)
        self.root["bg"] = "#3c3f41"

        label = Label(self.root, text="SPARE PARTS MANAGE", bg="#3c3f41", fg="#f2a365", font=("Time New Roman", 20, "bold"))
        label.pack(fill=X)

        label2 = Label(self.root, text="SPARE PART RECORD", font=("Time New Roman", 16, "bold"), bg="#45494d", fg="white")
        label2.place(x=110, y=60)

        # ID Field
        self.id_value = IntVar()
        label_id = Label(self.root, text="ID", font=("Time New Roman", 12, "bold"), bg="#3c3f41", fg="white")
        label_id.place(x=20, y=120)
        id_entry = Entry(self.root, width=30, textvariable=self.id_value, bg="#2b2b2b", fg="white")
        id_entry.place(x=160, y=125)

        # Name Field
        self.name_value = StringVar()
        label_name = Label(self.root, text="Name", font=("Time New Roman", 12, "bold"), bg="#3c3f41", fg="white")
        label_name.place(x=20, y=170)
        name_entry = Entry(self.root, width=30, textvariable=self.name_value, bg="#2b2b2b", fg="white")
        name_entry.place(x=160, y=175)

        # Quantity Field
        self.qty_value = StringVar()
        label_qty = Label(self.root, text="Quantity", font=("Time New Roman", 12, "bold"), bg="#3c3f41", fg="white")
        label_qty.place(x=20, y=220)
        qty_entry = Entry(self.root, width=30, textvariable=self.qty_value, bg="#2b2b2b", fg="white")
        qty_entry.place(x=160, y=225)

        # Buy Price Field
        self.buy_price_value = StringVar()
        label_buy_price = Label(self.root, text="Buy Price", font=("Time New Roman", 12, "bold"), bg="#3c3f41", fg="white")
        label_buy_price.place(x=20, y=270)
        buy_price_entry = Entry(self.root, width=30, textvariable=self.buy_price_value, bg="#2b2b2b", fg="white")
        buy_price_entry.place(x=160, y=275)

        # Sale Price Field
        self.sale_price_value = StringVar()
        label_sale_price = Label(self.root, text="Sale Price", font=("Time New Roman", 12, "bold"), bg="#3c3f41", fg="white")
        label_sale_price.place(x=20, y=320)
        sale_price_entry = Entry(self.root, width=30, textvariable=self.sale_price_value, bg="#2b2b2b", fg="white")
        sale_price_entry.place(x=160, y=325)

        # Addition Date Field
        self.addition_date_value = StringVar()
        label_addition_date = Label(self.root, text="Addition Date", font=("Time New Roman", 12, "bold"), bg="#3c3f41", fg="white")
        label_addition_date.place(x=20, y=370)
        addition_date_entry = DateEntry(self.root, width=25, textvariable=self.addition_date_value, date_pattern="dd/MM/yyyy", state='readonly')
        addition_date_entry.place(x=160, y=375)

        # Buttons
        add_button = Button(self.root, text="Add", bg="#45494d", command=self.add, fg="white", bd=2, width=12, font=("Time New Roman", 14, "bold"))
        add_button.place(x=20, y=510)

        del_button = Button(self.root, text="Delete", command=self.delete_command, bg="#45494d", fg="white", bd=2, width=12, font=("Time New Roman", 14, "bold"))
        del_button.place(x=190, y=510)

        update_button = Button(self.root, text="Update", bg="#45494d", command=self.update_command, fg="white", bd=2, width=12, font=("Time New Roman", 14, "bold"))
        update_button.place(x=20, y=550)

        search_button = Button(self.root, text="Search", bg="#45494d", fg="white", bd=2, width=12, font=("Time New Roman", 14, "bold"), command=self.search_command)
        search_button.place(x=190, y=550)

        reset_button = Button(self.root, text="Reset", bg="#45494d", fg="white", bd=2, width=12, font=("Time New Roman", 14, "bold"), command=self.reset_command)
        reset_button.place(x=100, y=620)

        # Treeview for Spare Parts
        tree_frame = Frame(self.root, bd=5, width=700, height=450, bg="#3c3f41", relief=RIDGE)
        tree_frame.place(x=380, y=60)

        scroll_x = Scrollbar(tree_frame, orient=HORIZONTAL)
        scroll_y = Scrollbar(tree_frame, orient=VERTICAL)

        self.st_detail = ttk.Treeview(tree_frame, height=15, columns=(
            "SpareID", "Name", "Quantity", "BuyPrice", "SalePrice", "AdditionDate"),
                                      xscrollcommand=scroll_x.set, yscrollcommand=scroll_y.set)

        scroll_x.config(command=self.st_detail.xview)
        scroll_y.config(command=self.st_detail.yview)

        scroll_x.pack(side=BOTTOM, fill=X)
        scroll_y.pack(side=RIGHT, fill=Y)

        self.st_detail.heading("SpareID", text="ID")
        self.st_detail.heading("Name", text="Name")
        self.st_detail.heading("Quantity", text="Quantity")
        self.st_detail.heading("BuyPrice", text="Buy Price")
        self.st_detail.heading("SalePrice", text="Sale Price")
        self.st_detail.heading("AdditionDate", text="Addition Date")

        self.st_detail["show"] = "headings"

        self.st_detail.column("SpareID", anchor=tk.CENTER, width=100)
        self.st_detail.column("Name", anchor=tk.CENTER, width=100)
        self.st_detail.column("Quantity", anchor=tk.CENTER, width=100)
        self.st_detail.column("BuyPrice", anchor=tk.CENTER, width=100)
        self.st_detail.column("SalePrice", anchor=tk.CENTER, width=100)
        self.st_detail.column("AdditionDate", anchor=tk.CENTER, width=120)

        self.st_detail.pack(fill=tk.BOTH, expand=1)
        self.view_command()

        # Bind the Treeview selection event to the on_treeview_select method
        self.st_detail.bind("<<TreeviewSelect>>", self.on_treeview_select)

    def add(self):
        ID = self.id_value.get()
        Name = self.name_value.get()
        Qty = self.qty_value.get()
        buy_price = self.buy_price_value.get()
        sale_price = self.sale_price_value.get()
        addition_date = self.addition_date_value.get()

        if ID <= 0:
            messagebox.showwarning("Invalid ID", "ID cannot be zero or negative.")
            return

        formatted_addition_date = (
            datetime.datetime.strptime(addition_date, "%d/%m/%Y").strftime("%Y-%m-%d")
            if addition_date
            else None
        )

        try:
            with mysql.connector.connect(
                    host="localhost",
                    user="root",
                    password="1234",
                    database="SPAREPARTMANAGE"
            ) as conn:
                with conn.cursor() as cursor:
                    query = "INSERT INTO SPARE (ID, Name, Quantity, buy_price, sale_price, addition_date) VALUES (%s, %s, %s, %s, %s, %s)"
                    values = (ID, Name, Qty, buy_price, sale_price, formatted_addition_date)
                    try:
                        cursor.execute(query, values)
                        conn.commit()
                        messagebox.showinfo("Success", "Spare Record added successfully")
                    except mysql.connector.Error as err:
                        messagebox.showerror("Error", f"Error: {err}")

        except mysql.connector.Error as err:
            messagebox.showerror("Error", f"Error: {err}")

        self.view_command()
        self.clear_entry_fields()

    def view_command(self):
        global conn
        try:
            conn = mysql.connector.connect(
                host="localhost",
                user="root",
                password="1234",
                database="SPAREPARTMANAGE"
            )
            cursor = conn.cursor()
            cursor.execute("SELECT ID, Name, Quantity, buy_price, sale_price, addition_date FROM SPARE")
            rows = cursor.fetchall()

            self.st_detail.delete(*self.st_detail.get_children())

            for row in rows:
                self.st_detail.insert('', tk.END, values=row)

        except mysql.connector.Error as err:
            messagebox.showerror("Error", f"Error fetching data: {err}")
        finally:
            if conn.is_connected():
                conn.close()

    def search_command(self):
        search_name = self.name_value.get()

        if not search_name:
            messagebox.showwarning("Input Required", "Please enter a Name to search.")
            return

        query = "SELECT ID, Name, Quantity, buy_price, sale_price, addition_date FROM SPARE WHERE Name LIKE %s"
        values = [f"%{search_name}%"]

        try:
            conn = mysql.connector.connect(
                host="localhost",
                user="root",
                password="1234",
                database="SPAREPARTMANAGE"
            )
            cursor = conn.cursor()
            cursor.execute(query, values)
            rows = cursor.fetchall()

            self.st_detail.delete(*self.st_detail.get_children())

            for row in rows:
                self.st_detail.insert('', tk.END, values=row)

            if not rows:
                messagebox.showinfo("No Results", "No spare parts found matching the search criteria.")

        except mysql.connector.Error as err:
            messagebox.showerror("Error", f"Error: {err}")
        finally:
            if conn.is_connected():
                conn.close()

    def delete_command(self):
        selected_item = self.st_detail.selection()
        if not selected_item:
            messagebox.showwarning("Warning", "Please select a record to delete")
            return

        item_id = self.st_detail.item(selected_item, 'values')[0]

        confirm = messagebox.askyesno("Confirm Deletion",
                                      f"Are you sure you want to delete the record with ID: {item_id}?")
        if not confirm:
            return

        try:
            conn = mysql.connector.connect(
                host="localhost",
                user="root",
                password="1234",
                database="SPAREPARTMANAGE"
            )
            cursor = conn.cursor()
            query = "DELETE FROM SPARE WHERE ID = %s"
            cursor.execute(query, (item_id,))
            conn.commit()

            messagebox.showinfo("Success", "Record deleted successfully")

            self.view_command()

        except mysql.connector.Error as err:
            messagebox.showerror("Error", f"Error deleting record: {err}")

        finally:
            if conn.is_connected():
                conn.close()

    def update_command(self):
        selected_item = self.st_detail.selection()
        if not selected_item:
            messagebox.showwarning("Warning", "Please select a record to update")
            return

        item_id = self.st_detail.item(selected_item, 'values')[0]

        Name = self.name_value.get()
        Qty = self.qty_value.get()
        buy_price = self.buy_price_value.get()
        sale_price = self.sale_price_value.get()
        addition_date = self.addition_date_value.get()





        formatted_addition_date = (
            datetime.datetime.strptime(addition_date, "%d/%m/%Y").strftime("%Y-%m-%d")
            if addition_date
            else None
        )

        if not (Name and Qty and buy_price and sale_price and formatted_addition_date):
            messagebox.showwarning("Input Required", "Please fill in all fields before updating")
            return

        try:
            conn = mysql.connector.connect(
                host="localhost",
                user="root",
                password="1234",
                database="SPAREPARTMANAGE"
            )
            cursor = conn.cursor()
            query = """
            UPDATE SPARE
            SET Name = %s, Quantity = %s, buy_price = %s, sale_price = %s, addition_date = %s
            WHERE ID = %s
            """
            values = (Name, Qty, buy_price, sale_price, formatted_addition_date, item_id)

            cursor.execute(query, values)
            conn.commit()

            messagebox.showinfo("Success", "Record updated successfully")

            self.view_command()

        except mysql.connector.Error as err:
            messagebox.showerror("Error", f"Error updating record: {err}")

        finally:
            if conn.is_connected():
                conn.close()

    def on_treeview_select(self, event):
        self.clear_entry_fields()

        selected_item = self.st_detail.selection()
        if not selected_item:
            return

        item_values = self.st_detail.item(selected_item, 'values')

        if item_values:
            self.id_value.set(item_values[0])  # ID
            self.name_value.set(item_values[1])  # Name
            self.qty_value.set(item_values[2])  # Quantity
            self.buy_price_value.set(item_values[3])  # Buy Price
            self.sale_price_value.set(item_values[4])  # Sale Price
            formatted_addition_date = (
                datetime.datetime.strptime(item_values[5], "%Y-%m-%d").strftime("%d/%m/%Y")
                if item_values[5]
                else ''
            )
            self.addition_date_value.set(formatted_addition_date)  # Addition Date

    def clear_entry_fields(self):
        self.id_value.set('')
        self.name_value.set('')
        self.qty_value.set('')
        self.buy_price_value.set('')
        self.sale_price_value.set('')
        self.addition_date_value.set('')

    def reset_command(self):
        self.clear_entry_fields()
        self.view_command()


if __name__ == "__main__":
    root = Tk()
    obj = Spare(root)
    root.mainloop()
