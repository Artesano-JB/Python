from tkinter import *
start_x = 0
start_y = 0

def show_coordinates(event):
    print("Initial coordinates:" + str(event.x) + ', ' +str(event.y))
    global start_x, start_y
    start_x = event.x
    start_y = event.y

def final_coordinates(event):
    final_x = event.x - start_x 
    final_y = event.y - start_y
    print("Final coordinates: " + str(event.x) + ',' + str(event.y) , "\nDisplacemente: x=" + str(final_x) + ", y=" + str(final_y))

window = Tk()

window.bind("<Button-1>", show_coordinates) #left mouse click
#window.bind("<Button-2>", show_coordinates) #scroll wheel click
#window.bind("<Button-3>", show_coordinates) #right mouse click
#window.bind("<Leave>", show_coordinates) #right mouse click
window.bind("<Motion>", show_coordinates) #right mouse click

window.bind("<ButtonRelease>", final_coordinates)
window.mainloop()
