from tkinter import *

window = Tk()
"radio button"

size =["Large", "Extra Large", "Medium", "Small"]

for index in range(len(size)):
    radiobutton = Radiobutton(window, text=size[index])
    radiobutton.pack(side=RIGHT)
window.mainloop()