from tkinter import *
from tkinter import messagebox
import mysql.connector

class RegistrationWindow:
    def __init__(self, root):
        self.root = root
        self.root.title("User Registration")
        self.root.geometry("700x500")
        self.root.resizable(False, False)
        self.root.configure(bg="#2b2b2b")

        # Title label
        label = Label(self.root, text="Register User", font=("Time New Roman", 20, "bold"), bg="#3c3f41", fg="#f2a365")
        label.grid(row=0, column=0, columnspan=2, pady=20, padx=20, sticky=W+E)

        # Configure columns and rows for better alignment
        self.root.grid_columnconfigure(0, weight=1)
        self.root.grid_columnconfigure(1, weight=2)
        self.root.grid_rowconfigure(0, weight=1)
        self.root.grid_rowconfigure(1, weight=1)
        self.root.grid_rowconfigure(2, weight=1)
        self.root.grid_rowconfigure(3, weight=1)

        # Username label and entry
        username_label = Label(self.root, text="Username:", font=("Arial", 14, "bold"), bg="#3c3f41", fg="white")
        username_label.grid(row=1, column=0, padx=20, pady=10, sticky=E)
        self.username_entry = Entry(self.root, width=30, bg="#45494d", fg="white", insertbackground="white")
        self.username_entry.grid(row=1, column=1, padx=20, pady=10, sticky=W)

        # Password label and entry
        password_label = Label(self.root, text="Password:", font=("Arial", 14, "bold"), bg="#3c3f41", fg="white")
        password_label.grid(row=2, column=0, padx=20, pady=10, sticky=E)
        self.password_entry = Entry(self.root, width=30, show="*", bg="#45494d", fg="white", insertbackground="white")
        self.password_entry.grid(row=2, column=1, padx=20, pady=10, sticky=W)

        # Registration button
        register_button = Button(self.root, text="Register", font=("Arial", 12, "bold"), bg="#f2a365", fg="white", command=self.register_user)
        register_button.grid(row=3, column=0, columnspan=2, pady=20)

    def register_user(self):
        username = self.username_entry.get()
        password = self.password_entry.get()

        if not (username and password):
            messagebox.showerror("Error", "Please fill in all fields")
            return

        connection = mysql.connector.connect(
            host='localhost',
            user='root',
            password='1234',
            port='3306',
            database='SPAREPARTMANAGE'
        )
        my_connection = connection.cursor()

        try:
            insert_query = "INSERT INTO users (username, password, Role) VALUES (%s, %s, 'USER')"
            data = (username, password)
            my_connection.execute(insert_query, data)
            connection.commit()
            messagebox.showinfo("Success", "Registration successful")
            self.root.destroy()  # Close the registration window after success
        except Exception as e:
            messagebox.showerror("Error", f"Registration failed: {str(e)}")
        finally:
            my_connection.close()
            connection.close()

# Create the main window and pass it to RegistrationWindow
if __name__ == "__main__":
    root = Tk()
    app = RegistrationWindow(root)
    root.mainloop()
