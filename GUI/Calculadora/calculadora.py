from tkinter import * 

def create_button(content, row, column, frame):
    boton = Button(frame, text=content, height=4, width=9, 
                            font=35, command=lambda: button_press(content))
    boton.grid(row=row, column=column)
    return boton



def button_press(num):
    global equation_text 

    equation_text = equation_text + str(num)
    equation_label.set(equation_text)

def equal():
    global equation_text 
    try:
        total = str(eval(equation_text)) #eval interpreta texto como si fuese código y lo ejecuta.
    
        equation_label.set(total)
    
        equation_text = total
    except ZeroDivisionError:
        equation_label.set("Undefined")
    except SyntaxError:
        if equation_text == "":
            equation_label.set("No input")    
        else:
            equation_label.set("Syntax error")


def clear():
    global equation_text
    equation_text=""
    equation_label.set(equation_text)

window = Tk()

window.title("Calculadora")
window.geometry("600x600")

equation_text = "" #texto que aparecerá al pulsar botones

equation_label = StringVar() #label en el que aparecerá equation_text

label = Label(window, textvariable=equation_label, font=("georgia", 20), bg = "#FFFFFF", width=24, height=2)
label.pack()

frame=Frame(window)
frame.pack()

button = {}
#agrego botones del 1 al 9
for i in range (1,10): #crea botones del 1 al 10
    row = (i-1) // 3 #// hace división entera, 0//3=0, 1//3=0, 2//3=0, 3//3=1, 4//3=1 y así
    column = (i-1) % 3 #obtiene el resto -> de 0 a 2 repetidas veces
    button[i] = create_button(i, row, column, frame) 
#agrego boton 0
button[0] = create_button(0,3,0,frame) #crea el numero 0.
#agrego botones operaciones básicas
add = create_button('+', 0, 3, frame)
subtract = create_button('-', 1, 3, frame)
multiply = create_button('*', 2, 3, frame)
divide = create_button('/', 3, 3, frame)
#boton igual
equal_sign = create_button('=', 3, 2, frame)
equal_sign.config(command=equal)
#botones decimal y clear
decimal = create_button('.', 3, 1, frame)
clear_button = create_button('clear', 4, 1, frame)
clear_button.grid_configure(columnspan=2)
clear_button.config(command=clear, width=19)
window.mainloop()


#problema: en boton_clear e igual, había configurado command=equal() y command=clear(), lo cual llama y ejecuta 1 vez a la funcion en lugar de
#pasar la referencia. Como inicialmente no había nada en equation_text, equal me daba error.