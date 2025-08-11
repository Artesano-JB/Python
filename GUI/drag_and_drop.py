from tkinter import * 

def drag_start(event):
    widget = event.widget
    widget.startX = event.x 
    widget.startY = event.y

def drag_motion(event):
    widget = event.widget
    x = widget.winfo_x() - widget.startX + event.x #winfo: gets top left x coordinate of our label in our window
    y = widget.winfo_y() - widget.startY + event.y #winfo dice dónde está el widget en la ventana
    #básicamente tomo como punto de referencia la esquina superior izquierda con winfo_x y winfo_y, le resto coordenadas iniciales y le sumo coordenadas actuales del mouse
    #se actualiza cada 0.1 a 1 ms, entonces llama a drag_motion miles de veces. Eso hace que le reste 1 o sume 1 a x/y cada muy poco tiempo y se mueva muy fluido.
    widget.place(x=x, y=y) #place toma como referencia las coordenadas de la esquina sup izq, coordenadas que tomé con winfo_x/y y actualicé restando inicio y sumando punto actual después de mover el mouse.

window = Tk()

label = Label(window, bg="light blue", width=10, height=5)
label.place(x=0, y=0)

label2 = Label(window, bg="dark blue", width=10, height=5)
label2.place(x=100, y=100)

label.bind("<Button-1>", drag_start)
label.bind("<B1-Motion>", drag_motion)

label2.bind("<Button-1>", drag_start)
label2.bind("<B1-Motion>", drag_motion)




window.mainloop()