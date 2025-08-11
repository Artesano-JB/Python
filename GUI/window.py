from tkinter import *

window = Tk()
window.geometry("200x200")
window.title("only a window")

window_icon = PhotoImage(file="logo.png")
window.iconphoto(True, window_icon)
window.config(background="#A365A1")
 
window.mainloop()