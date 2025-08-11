from tkinter import *

window = Tk()

frame = Frame(window, bg='gray', bd=5, relief=FLAT)
frame.pack(side=BOTTOM)

Button(frame, text="W", font=("Consolas", 20), width = 3).pack(side=TOP)
Button(frame, text="S", font=("Consolas", 20), width = 3).pack(side=LEFT)
Button(frame, text="A", font=("Consolas", 20), width = 3).pack(side=LEFT)
Button(frame, text="D", font=("Consolas", 20), width = 3).pack(side=LEFT)
#como todos los botones están en el mismo frame, se mueven juntos al expandir la ventana.
window.mainloop()
