from tkinter import *
import time
from Ball import *

window = Tk()

WIDTH = 600
HEIGHT = 600



canvas = Canvas(window, width=WIDTH, height=HEIGHT)
canvas.pack()

volleyball_ball = Ball(canvas, 0,0,100,2,1,"yellow")
tennis_ball = Ball(canvas, 0,0,25,4,6,"#B1D31C")
basketball_ball = Ball(canvas, 0,0,120,2,3,"#DD7600")

while True:
    volleyball_ball.move()
    basketball_ball.move()
    tennis_ball.move()
    window.update()
    time.sleep(0.01)

window.mainloop()