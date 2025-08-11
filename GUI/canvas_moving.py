from tkinter import *

def move_up(event):
    canvas.move(canvas_image, 0,-10)
def move_down(event):
    canvas.move(canvas_image, 0,10)

def move_left(event):
    canvas.move(canvas_image, -10,0)

def move_right(event):
    canvas.move(canvas_image, 10,0)

window = Tk() 

window.bind("<a>", move_left)
window.bind("<d>", move_right)
window.bind("<w>", move_up)
window.bind("<s>", move_down)
window.bind("<Up>", move_left)
window.bind("<Down>", move_right)
window.bind("<Left>", move_up)
window.bind("<Right>", move_down)
#bind sólo acepta 1 input a la vez, no se puede mover en diagonal.


canvas = Canvas(window, width=600, height=600)
canvas.pack()

my_image = PhotoImage(file='racecar.png')

canvas_image= canvas.create_image(0,0,image=my_image, anchor=NW)

window.mainloop()