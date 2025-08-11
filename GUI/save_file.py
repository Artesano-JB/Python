from tkinter import *
from tkinter import filedialog

def save_file():
    file = filedialog.asksaveasfile(initialdir='C:\\Users\\usuario\\Desktop\\proyectos\\python\\GUI',
                                    defaultextension='.txt',
                                    filetypes = [
                                        ('Text file', '.txt'),
                                        ('HTML file', '.html'),
                                        ('All files', '.*')
                                    ])
    if file is None:
        return #si nos salimos del menú de guardado sin guardar nada, no tira error.
    #file_text = str(text.get(1.0, END))
    file_text = input("Write the name of a song: ") #Esto hace que reciba texto desde la consola y se guarde en el archivo
    file.write(file_text)
    file.close()


window = Tk()

button = Button(text='save', command=save_file)
button.pack()
text = Text(window)
text.pack()

window.mainloop()