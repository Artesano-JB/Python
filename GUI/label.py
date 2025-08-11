from tkinter import *


window = Tk() #instantiate an instance of a window



photo = PhotoImage(file = "eyes.png")

label = Label(window, 
              text = "This python thing is funny",
              font = ("comic sans", 20),
              fg = 'black',
              bg = "#FFFFFF",
              relief=SUNKEN,
              bd=5,
              image = photo,
              compound='bottom')
label.pack()

window.mainloop()