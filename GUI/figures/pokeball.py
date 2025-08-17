from tkinter import *

window = Tk()

canvas= Canvas(window, height=600, width=600)

upper_half = canvas.create_arc(0,0, 600,600, fill="red",extent=180, width=10)
lower_half = canvas.create_arc(0,0, 600,600, fill="white", extent = 180, start=180, width=10)
middle_part = canvas.create_oval( 230, 230, 370, 370, fill="white", width=10)


canvas.pack()


window.mainloop()