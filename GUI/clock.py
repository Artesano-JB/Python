from tkinter import *
from time import *

def update():
    time_string = strftime("%I:%M:%S %p") #%I: hora actual con reloj de 12hs., %M minutos actuales, %S segundos, %p AM o PM
    time_label.config(text=time_string)
    
    day_string = strftime("%A") 
    day_label.config(text=day_string)
    
    date_string = strftime("%d %B, %Y") 
    date_label.config(text=date_string)

    #time_label.after(1000, update)
    window.after(1000, update)

window = Tk()

time_label = Label(window, font=("Console", 30), fg="#0FFFF0", bg="#000000")
time_label.pack()

day_label = Label(window, font=("Ink free", 20), fg="#0FFFF0", bg="#000000")
day_label.pack()

date_label = Label(window, font=("Ink free", 20), fg="#0FFFF0", bg="#000000")
date_label.pack()

update()

window.mainloop()