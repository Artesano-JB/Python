from tkinter import *

def create_window():
    new_window = Tk()
    original_window.destroy() #closes original win


original_window = Tk()

Button(original_window, text="create new window", command=create_window).pack()

original_window.mainloop()