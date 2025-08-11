from tkinter import *
from tkinter import ttk

def create_window():
    pass

window = Tk()

ntbook = ttk.Notebook(window) #widget that manages collection of windows/displays

tab1 = Frame(ntbook) #new frame for tab 1
tab2 = Frame(ntbook) #new frame for tab 2

ntbook.add(tab1, text="tab1")
ntbook.add(tab2, text="tab2")
ntbook.pack(expand=True, fill="both") #expand = fills space not used. fill = fills space on x and y axis 

Label(tab1, text="Hello adventurer! Don't escape to the other tab", width=50, height=50).pack()
Label(tab2, text="Shouldn't have done that", width=50, height=50).pack()

window.mainloop()

