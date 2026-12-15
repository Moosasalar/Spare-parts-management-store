from tkinter import *
from tkinter import messagebox
import mysql.connector

def login_user():
    username = uservalue.get()
    password = passvalue.get()
    role = option.get()

    connection = mysql.connector.connect(
        host='localhost',
        user='root',
        password='1234',
        port='3306',
        database='SPAREPARTMANAGE'
    )
    my_connection = connection.cursor()

    try:
        my_connection.execute("SELECT * FROM users WHERE username=%s AND password=%s AND Role=%s",
                              (username, password, role))
        user = my_connection.fetchone()

        if user is None:
            messagebox.showinfo("Error", "Login failed")
        else:
            # Import and create the Home window
            import Home
            home_window = Toplevel(root)
            home_app = Home.SparePartsManagement(home_window, role)  # Pass the role to the SparePartsManagement class
            home_window.deiconify()  # Make the window visible

            # Close the login window
            root.withdraw()

            messagebox.showinfo("Success", "Login successful")

    except Exception as e:
        messagebox.showerror("Error", f"Login failed: {str(e)}")
    finally:
        my_connection.close()
        connection.close()

def center_window(window, width, height):
    screen_width = window.winfo_screenwidth()
    screen_height = window.winfo_screenheight()
    x = (screen_width // 2) - (width // 2)
    y = (screen_height // 2) - (height // 2)
    window.geometry(f'{width}x{height}+{x}+{y}')

root = Tk()
root.title("Login")
root.configure(bg="#2b2b2b")  # Dark gray background
root.resizable(False, False)

# Center the window on the screen
center_window(root, 800, 500)

# ===================================================Creating frames===============================================

f1 = Frame(root, bg="#3c3f41", border=0, relief=SUNKEN)  # Darker frame
f1.pack(side=TOP, fill=X, padx=155)

f2 = Frame(f1, bg="#3c3f41", border=0, relief=SUNKEN)  # Darker frame
f2.pack(side=TOP, fill=X, padx=10, pady=100)

f3 = Frame(f2, bg="#3c3f41", border=0, relief=SUNKEN)  # Darker frame
f3.pack(side=RIGHT, fill=X, padx=30, pady=60)

f4 = Frame(f1, bg="#3c3f41", border=0, relief=SUNKEN)  # Darker frame
f4.pack(side=BOTTOM, fill=X, padx=10, pady=10)

# =========================================== Creating Label for Heading ================================================

label = Label(f2, text="Login Form", font=("Time New Roman", 22, "bold"), bg="#3c3f41", fg="#f2a365")  # Light orange text
label.place(x=180, y=10)

# ======================================Creating label of username and Password========================================

label1 = Label(f2, text="Username:", font=("Arial", 14, "bold"), bg="#3c3f41", fg="white")
label1.place(x=90, y=65)

label2 = Label(f2, text="Password:", font=("Arial", 14, "bold"), bg="#3c3f41", fg="white")
label2.place(x=90, y=110)

# ========================================Creating variables for username and password===================================

uservalue = StringVar()
passvalue = StringVar()
option = StringVar()

# ====================================================Creating entry fields==============================================

userentry = Entry(f3, width=30, textvariable=uservalue, bg="#45494d", fg="white", insertbackground="white")  # Darker entry field with white text
userentry.pack(padx=35, pady=10)
passentry = Entry(f3, width=30, textvariable=passvalue, show="*", bg="#45494d", fg="white", insertbackground="white")
passentry.pack(padx=35, pady=20)

# ============================================== Creating Role option menu ==============================================

role_label = Label(f2, text="Role:", font=("Arial", 14, "bold"), bg="#3c3f41", fg="white")
role_label.place(x=90, y=160)

option.set("Select Role")
roles = ["ADMIN", "USER"]
role_menu = OptionMenu(f3, option, *roles)
role_menu.config(bg="#45494d", fg="white", highlightbackground="#45494d")  # Darker menu with white text
role_menu.pack(padx=35, pady=5)

# =================================================Creating buttons=====================================================

Button(f2, text="Login", font=("Arial", 10, "bold"), border=6, width=15, bg="#f2a365", fg="white", command=login_user).place(x=180, y=220)

root.mainloop()
