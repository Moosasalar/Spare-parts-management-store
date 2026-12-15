from tkinter import Toplevel, Label, Button, Tk
import tkinter as tk

class AboutWindow:
    def __init__(self, parent):
        self.top = Toplevel(parent)
        self.top.title("About")
        self.top.geometry("400x200")
        self.top.resizable(False, False)

        # Background color and layout
        self.top.configure(bg="#2b2b2b")

        # Create and place the about content
        self.label_info = Label(self.top, text="Spare Parts Management System\nVersion 1.0\n\nDeveloped by Qazi Developer",
                                bg="#2b2b2b", fg="white", font=("Times New Roman", 10))
        self.label_info.pack(pady=20)

        # Close button
        self.close_button = Button(self.top, text="Close", command=self.top.destroy, bg="#45494d", fg="white", bd=0,
                                   font=("Times New Roman", 10, "bold"))
        self.close_button.pack(pady=10)

    def show(self):
        self.top.grab_set()  # Makes the window modal
        self.top.mainloop()

# Main block for direct execution
if __name__ == "__main__":
    root = Tk()
    root.withdraw()  # Hide the root window
    about_window = AboutWindow(root)
    about_window.show()
