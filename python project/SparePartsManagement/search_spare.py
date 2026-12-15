from datetime import datetime
from tkinter import *
from tkinter import ttk
import tkinter as tk
from tkinter import messagebox
import mysql.connector


class Search:
    def __init__(self, root):

        self.root = root
        self.root.title("Spare Parts Management System")
        self.root.geometry("900x500+250+100")
        self.root.resizable(False, False)
        self.root["bg"] = "#3c3f41"

        # ================Heading label======================
        label = Label(self.root, text="SPARE PARTS SEARCH", bg="#3c3f41", fg="#f2a365",
                      font=("Time New Roman", 20, "bold"))
        label.pack(fill=X)

        # ==================creating labels and entry fields==========
        label_search = Label(self.root, text="Search By", font=("Time New Roman", 16, "bold"), bg="#45494d",
                             fg="white").place(x=130, y=60)

        # Search Criteria Dropdown
        self.search_criteria = StringVar(value="Name")

        criteria_combo = ttk.Combobox(self.root, width=27, textvariable=self.search_criteria, state='readonly',
                                      font=("Time New Roman", 12))
        criteria_combo['values'] = ("ID", "Name")  # Dropdown values
        criteria_combo.place(x=50, y=100)
        criteria_combo.current(1)  # Set default to "Name"


        # Entry field for search input
        self.search_value = StringVar()
        search_entry = Entry(self.root, width=30, textvariable=self.search_value, fg="grey")
        search_entry.place(x=100, y=140)
        self.search_value.set("Type it here...")


        # Bind focus in and focus out events to handle placeholder text
        def on_entry_click(event):
            if self.search_value.get() == "Type it here...":
                search_entry.delete(0, "end")  # delete all the text in the entry
                search_entry.config(fg="black")  # change the text color to black

        def on_focusout(event):
            if self.search_value.get() == "":
                search_entry.config(fg="grey")
                self.search_value.set("Type it here...")

                # Bind the events to the entry widget
        search_entry.bind("<FocusIn>", on_entry_click)
        search_entry.bind("<FocusOut>", on_focusout)
        # ===================creating buttons=====================
        search_button = Button(self.root, text="Search", bg="#45494d", fg="white", bd=2, width=12,
                               font=("Time New Roman", 14, "bold"), command=self.search_command)
        search_button.place(x=30, y=180)

        reset_button = Button(self.root, text="Reset", bg="#45494d", fg="white", bd=2, width=12,
                              font=("Time New Roman", 14, "bold"), command=self.reset_command)
        reset_button.place(x=170, y=180)

        # =========== frame for separation ==========
        sep_frame = Frame(self.root, bd=5, width=2, height=400, bg="black")
        sep_frame.place(x=350, y=60)

        # =============================frame for tree==========================
        tree_frame = Frame(self.root, bd=5, width=400, height=400, bg="cadet blue", relief=RIDGE)
        tree_frame.place(x=370, y=60)

        scroll_x = Scrollbar(tree_frame, orient=HORIZONTAL)
        scroll_y = Scrollbar(tree_frame, orient=VERTICAL)

        self.st_detail = ttk.Treeview(tree_frame, height=15, columns=("ID", "Name", "Quantity", "Price"),
                                      xscrollcommand=scroll_x.set, yscrollcommand=scroll_y.set)
        self.st_detail.bind("<<TreeviewSelect>>", self.on_treeview_select)

        scroll_x.config(command=self.st_detail.xview)
        scroll_y.config(command=self.st_detail.yview)

        scroll_x.pack(side=BOTTOM, fill=X)
        scroll_y.pack(side=RIGHT, fill=Y)

        self.st_detail.heading("ID", text="ID")
        self.st_detail.heading("Name", text="Name")
        self.st_detail.heading("Quantity", text="Quantity")
        self.st_detail.heading("Price", text="Price")

        self.st_detail["show"] = "headings"

        self.st_detail.column("ID", anchor=tk.CENTER, width=100)
        self.st_detail.column("Name", anchor=tk.CENTER, width=100)
        self.st_detail.column("Quantity", anchor=tk.CENTER, width=100)
        self.st_detail.column("Price", anchor=tk.CENTER, width=100)

        self.st_detail.pack(fill=tk.BOTH, expand=1)
        self.view_command()



    def view_command(self):
        try:
            conn = mysql.connector.connect(
                host="localhost",
                user="root",
                password="1234",
                database="SPAREPARTMANAGE"
            )
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM SPARE")
            rows = cursor.fetchall()

            # Clear the treeview before inserting new data
            self.st_detail.delete(*self.st_detail.get_children())

            # Insert rows into the treeview
            for row in rows:
                self.st_detail.insert('', tk.END, values=row)

        except mysql.connector.Error as err:
            messagebox.showerror("Error", f"Error: {err}")
        finally:
            if conn.is_connected():
                conn.close()

    def search_command(self):
        search_value = self.search_value.get()
        search_criteria = self.search_criteria.get()

        if not search_value:
            messagebox.showwarning("Input Required", f"Please enter a {search_criteria} to search.")
            return

        # Constructing query based on the search criteria
        if search_criteria == "ID":
            query = "SELECT * FROM SPARE WHERE ID LIKE %s"
        else:
            query = "SELECT * FROM SPARE WHERE Name LIKE %s"

        values = [f"%{search_value}%"]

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

            # Clear previous results
            self.st_detail.delete(*self.st_detail.get_children())

            # Insert new results
            for row in rows:
                self.st_detail.insert('', tk.END, values=row)

            if not rows:
                messagebox.showinfo("No Results", f"No spare parts found matching the search criteria for {search_criteria}.")

        except mysql.connector.Error as err:
            messagebox.showerror("Error", f"Error: {err}")
        finally:
            if conn.is_connected():
                conn.close()

    def clear_entry_fields(self):
        # Clear entry fields
        self.search_value.set("")

    def on_treeview_select(self, event):
        selected_item = self.st_detail.selection()
        if not selected_item:
            return

        # Get the data of the selected item
        item_values = self.st_detail.item(selected_item, 'values')

        # Populate entry fields with the selected item's data
        if item_values:
            self.search_value.set(item_values[1])

    def reset_command(self):
        self.view_command()
        self.clear_entry_fields()


if __name__ == "__main__":
    root = Tk()
    obj = Search(root)
    root.mainloop()
