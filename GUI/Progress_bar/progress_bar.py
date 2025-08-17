from tkinter import * # * en un import es como escribir import everything
from tkinter.ttk import *
import time 

def start():
    GB = 10
    download = 0
    speed = 0.25
    while(download<GB):
        time.sleep(0.1)
        bar['value']+= (speed/GB) * 100
        download+=speed
        percent.set(str(int((download/GB)*100))+ "%")
        text.set(str(download) + "/" + str(GB) + " GB downloaded") #set debe recibir sólo 1 argumento, no usar comas.
        window.update_idletasks()


window=Tk()

percent = StringVar() #con esta función, Tkinter maneja variables que se pueden enlazar dinámicamente a widgets 
text = StringVar()

bar = Progressbar(window, orient=HORIZONTAL, length=200) #length=100 por default
bar.pack(pady=5)

progress_label = Label(window, textvariable=percent).pack() #con textvariable enlazo percent a este label
task_label = Label(window, textvariable=text).pack()
button = Button(window, text="download", command=start).pack()

window.mainloop()