from tkinter import *

def move_up(event):
    label.place(x=label.winfo_x(), y=label.winfo_y()-4)

def move_down(event):
    label.place(x=label.winfo_x(), y=label.winfo_y()+4)

def move_left(event):
    label.place(x=label.winfo_x()-4, y=label.winfo_y())

def move_right(event):
    label.place(x=label.winfo_x()+4, y=label.winfo_y())

window = Tk() 

window.geometry("600x600")

window.bind("<a>", move_left)
window.bind("<d>", move_right)
window.bind("<w>", move_up)
window.bind("<s>", move_down)
window.bind("<Up>", move_left)
window.bind("<Down>", move_right)
window.bind("<Left>", move_up)
window.bind("<Right>", move_down)


my_image = PhotoImage(file='racecar.png')
label = Label(window, image=my_image, bg="red")
label.place(x=0, y=0)

window.mainloop()