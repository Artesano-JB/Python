from tkinter import *

window = Tk()

def select():
    metals = []

    for index in listbox.curselection(): #agrega los items seleccionados a metals
        metals.insert(index, listbox.get(index))

    print("The metals that you chose for your sword are:" )

    for index in metals: #recorre los elementos recién agregados y los imprime
        print(index)
    
    #Todo esto era para selectonMode= single
    #selected = listbox.curselection()
    #
    #if not selected : #si no seleccionaste nada, devuelve una tupla () vacía. La misma tiene el valor False.
    #    print("no hay nada seleccionado")
    #else:
    #    index = selected[0]
    #    if index == 3 or index == 4:
    #        print("You chose a soft metal")
    #    elif index < 3:
    #        print("You chose a hard metal") 
    #    else:
    #        print("This is the new material you wrote")

    



def add():
    listbox.insert(END, entry_box.get())
    #listbox.insert(listbox.size(), entry_box.get) menos claro y seguro
    listbox.config(height=listbox.size())

def delete():
    for index in reversed(listbox.curselection()): #como los índices al eliminar de atrás para adelante, los elimino de adelante para atrás, entonces no pasa nada.
                                                   #ej: elimino 1,2,4 -> de atrás para adelante al eliminar 1, el antiguo 2 se transforma en 1. Si elimino del último indice al primero, elimino el 4, luego el 2 y luego el 1.
        listbox.delete(index)
        
    listbox.config(height=listbox.size())

label = Label(window, text="Choose metals for a sword")
label.pack()
listbox = Listbox(window, 
                  bg="#4D5352",
                  fg="#E4DDD9",
                  font=("Constantia", 20),
                  width=12,
                  selectmode=MULTIPLE
                  
                  )
listbox.pack()

listbox.insert(0,"Steel")
listbox.insert(1,"Iron")
listbox.insert(2,"Bronze")
listbox.insert(3,"Aluminium")
listbox.insert(4,'Gold')

listbox.config(height=listbox.size())

entry_box = Entry(window)
entry_box.pack()


submit_button = Button(window, 
                       text="submit",
                       command=select)
submit_button.pack()

add_button = Button(window, 
                       text="add",
                       command=add)
add_button.pack()

delete_button = Button(window, 
                       text="delete",
                       command=delete)
delete_button.pack()

window.mainloop()

