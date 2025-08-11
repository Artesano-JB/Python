from tkinter import *
from tkinter import filedialog


def open_file():
    filepath = filedialog.askopenfilename(initialdir='C:\\Users\\usuario\\Desktop\\proyectos\\python\\GUI',
                                          title="Open file",
                                          filetypes = (('text files', "*.txt"),
                                          ("all files", "*.*")))
    file = open(filepath, 'r')
    print(file.read())
    file.close()

window = Tk()

button = Button(text='Open text file', command=open_file)
button.pack()

window.mainloop()