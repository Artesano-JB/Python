from tkinter import *

window = Tk()

canvas = Canvas(window, height=600, width= 600)
gold_line = canvas.create_line(0,0, 600,600, fill="gold", width=5)
violet_line = canvas.create_line(0,600, 600,0, fill="violet", width=5)
green_rectangle = canvas.create_rectangle(50,50, 250,250, fill="green") #las primeras coordenadas son la esq sup izq, las segundas la esq inf der
points = [400,300, 500,400, 300,400]
#yellow_triangle = canvas.create_polygon(400,300, 500,400, 300,400, fill="gray", outline="black", width=5)
yellow_triangle = canvas.create_polygon(points, fill="gray", outline="black", width=5)
red_arc = canvas.create_arc(400,100, 600,300, fill="red", style=PIESLICE, start=270, extent=180)



canvas.pack()


window.mainloop()