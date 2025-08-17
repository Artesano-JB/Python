from tkinter import * 

def show_msg(event):
    print("You pressed " + event.keysym)

def quit(event):
    print("You quit")

def show_key(event):
    label.config(text=event.keysym)

window = Tk() 

window.bind("<Return>", show_msg)
window.bind("<Key>", show_key)
window.bind("<q>", quit)

label = Label(window, font=("Helvetica",100))
label.pack()
window.mainloop()