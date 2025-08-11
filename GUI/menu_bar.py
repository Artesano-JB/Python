from tkinter import *
from tkinter import filedialog, messagebox
import os 

def open_file():
    filepath = filedialog.askopenfilename(initialdir='C:\\Users\\usuario\\Desktop\\proyectos\\python\\GUI',
                                          title="Open file",
                                          filetypes = (('text files', "*.txt"),
                                          ("All files", "*.*")))
    if not filepath:
        return
    else:
        file = open(filepath, 'r')
        print(file.read())
        file.close()

def save_file():
    file = filedialog.asksaveasfile(initialdir='C:\\Users\\usuario\\Desktop\\proyectos\\python\\GUI',
                                    defaultextension='.txt',
                                    filetypes = [
                                        ('Text file', '.txt'),
                                        ('HTML file', '.html'),
                                        ('All files', '.*')
                                    ])
    if not file:
        return #si nos salimos del menú de guardado sin guardar nada, no tira error.  
    text = text_area.get(1.0,END)
    file.write(text)
    file.close()


def cut():
    pass 

def copy():
    pass

def paste():
    pass


#Ventana
window = Tk()
window.title("Editor de texto")
window.geometry("640x640")

# Área de texto
text_area = Text(window, wrap=WORD)#salto de linea automático después de palabras
text_area.pack(expand=True, fill=BOTH)#expand es para que se expanda si necesita espacio, fill es la dirección de la expansión, puede ser x, y o both
menubar = Menu(window)
window.config(menu=menubar)

file_menu = Menu(menubar, tearoff=0) #saca tearoff, que son lineas ---
menubar.add_cascade(label = "File", menu= file_menu)
file_menu.add_command(label="Open", command= open_file)
file_menu.add_command(label="Save", command = save_file)
file_menu.add_separator()
file_menu.add_command(label="Exit", command=quit)

edit_menu = Menu(menubar, tearoff=0)
menubar.add_cascade(label = "Edit", menu= edit_menu)
edit_menu.add_command(label = "Cut", command= cut)
edit_menu.add_command(label = "Copy", command= copy)
edit_menu.add_command(label = "Paste", command= paste)

window.mainloop()



