from tkinter import *
from tkinter import filedialog, colorchooser, font 
from tkinter.messagebox import *
from tkinter.filedialog import *
import os

def change_color():
    color = colorchooser.askcolor(title="Pick a color")
    #color es una tupla con 2 valores: un arreglo de 3 valores decimales (RGB) y 1 valor hexadecimal (RGB en hex)
    text_area.config(fg=color[1])

def change_font(*args): #args es necesario porque tinker manda un argumento que si bien no lo voy a usar en la función,
                        #si no lo recibo me da error porque no lo esperaba
    text_area.config(font=(font_name.get(), size_box.get()))

def new_file():
    window.title("Untitled")
    text_area.delete(1.0, END) #borra el contenido de text area desde el principio al fin

def open_file():
    file = askopenfilename(defaultextension=".txt", file=[("All files", "*.*"), ("Text Documents", "*.txt")])

    try:
        window.title(os.path.basename(file))
        text_area.delete(1.0, END)

        file =open(file, "r")

        text_area.insert(1.0, file.read())
    except Exception:
        print("Couldn't read file")

def save_file():
    file = filedialog.asksaveasfilename(initialfile= "untitled.txt", defaultextension=".txt", filetypes=[("All files", "*.*"), ("Text Documents", "*.txt")])

    if file is None:
        return 
    else:
        try:
            window.title(os.path.basename(file))
            file=open(file, "w")
            file.write(text_area.get(1.0, END))
        except Exception:
            print("Couldn't save the file")
        finally:
            file.close()
        

def cut():
    text_area.event_generate("<<Cut>>")


def copy():
    text_area.event_generate("<<Copy>>")


def paste():
    text_area.event_generate("<<Paste>>")

def about():
    showinfo("About this program", "This program lets you write a new text, open an existing one and/or save the modifications done to a text.\n"
             "You can also modify a text using the edit cascade, with the cut, copy and paste functions.\n"
             "To exit the program, you go to the File menu and press the option Exit")

def quit():
    window.destroy()

window = Tk()
window.title("Text editor")
file = None 

window_width = 600
window_height = 600
screen_width = window.winfo_screenwidth() #devuelve width total
screen_height = window.winfo_screenheight() #devuelve height total

x = int((screen_width/2)-(window_width/2)) 
#al dividir por 2, voy a x en la mitad de la pantalla, y cuando le resto el ancho
#el ancho de la ventana, muevo x hacia la izquierda. lo mismo con y.
y = int((screen_height/2)-(window_height/2))
#ahora x,y son las coordenadas de la esquina superior izquierda

window.geometry("{}x{}+{}+{}".format(window_width, window_height, x, y))
# los primeros 2 parametros indican el tamaño de la ventana (600x600), luego siguen
#las coordenadas de la esquina superior izquierda

font_name = StringVar(window)
font_name.set("Georgia")

font_size = StringVar(window)
font_size.set("20")

text_area = Text(window, font=(font_name.get(), font_size.get()))
text_area.pack()
text_area.grid(sticky= N + E + S + W)



scrollbar = Scrollbar(text_area)
scrollbar.pack(side=RIGHT, fill=Y)
text_area.config(yscrollcommand=scrollbar.set) # actualiza la posición de la barra de desplazamiento dependiendo de dónde estemos en el texto


window.grid_rowconfigure(0, weight=1) #aparentemente no cambia nada
window.grid_columnconfigure(0, weight=1) #expande o contrae el texto dependiendo de la superficie de la ventana

frame = Frame(window)
frame.grid()

color_button = Button(frame, text="color", command=change_color)
color_button.grid(row=0, column=0)

font_box = OptionMenu(frame, font_name, *font.families(), command=change_font)
font_box.grid(row=0, column= 1)

size_box = Spinbox(frame, from_=1, to=100, textvariable=font_size, command=change_font)
size_box.grid(row=0, column=2)

menu_bar = Menu(window)
window.config(menu=menu_bar)   

file_menu = Menu(menu_bar, tearoff=0) #tearoff 0 impide que se desplegue en una ventana independiente.
menu_bar.add_cascade(label='File', menu=file_menu)
file_menu.add_command(label="New", command=new_file)
file_menu.add_command(label="Open", command=open_file)
file_menu.add_command(label="Save", command=save_file)
file_menu.add_separator()
file_menu.add_command(label="Exit", command=quit)

edit_menu = Menu(menu_bar, tearoff=0)
menu_bar.add_cascade(label='Edit', menu=edit_menu)
edit_menu.add_command(label='Cut', command=cut)
edit_menu.add_command(label='Copy', command=copy)
edit_menu.add_command(label='Paste', command=paste)


help_menu = Menu(menu_bar, tearoff=0)
menu_bar.add_cascade(label="Help", menu=help_menu)
help_menu.add_command(label="About", command=about)


window.mainloop()
