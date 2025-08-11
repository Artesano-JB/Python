from tkinter import *
from tkinter import colorchooser #submodule


def click():
    color = colorchooser.askcolor() #guarda una tupla de 2 elem, el 2do elem es el color en hexadecimal. Lo podemos usar luego para colorear cosas, como bg o fg.
    window.config(bg=color[1])

window = Tk()

window.geometry("420x420")

button = Button(text='Choose window color', command=click)
button.pack()
window.mainloop()

