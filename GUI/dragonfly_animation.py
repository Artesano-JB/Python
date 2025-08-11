from tkinter import *
import time

window = Tk()

WIDTH=800
HEIGHT=533
xVelocity = 2
yVelocity = 2


running = True
 
canvas = Canvas(window, width=WIDTH, height=HEIGHT)
canvas.pack()

lake = PhotoImage(file='lake.png')
background = canvas.create_image(0,0,image=lake, anchor=NW)

dragonfly = PhotoImage(file='dragonfly.png')
flying_bug = canvas.create_image(0, 0, image=dragonfly, anchor=NW)

image_width = dragonfly.width()
image_height = dragonfly.height()


while running:
    coordinates = canvas.coords(flying_bug)
    print(coordinates)
    if(coordinates[0] >= (WIDTH - image_width) or coordinates[0] < 0 ):
        xVelocity = -xVelocity
    if(coordinates[1] >= (HEIGHT - image_height) or coordinates[1] < 0 ):
        yVelocity = -yVelocity

    canvas.move(flying_bug, xVelocity, yVelocity)
    window.update()
    time.sleep(0.01)

window.mainloop()
