from tkinter import *

window = Tk()

"Check"

def display():
    if(x.get() ==1):
        print("you agree")
    else:
        print("you disagree")

mess = PhotoImage(file="mess.png")

x = IntVar()

check_button = Checkbutton(window,  
                           text= "What a",
                           variable=x, #es una variable "global" dentro del módulo, por ende display puede usar x, ya que
                           onvalue=1,  #Python permite que una función acceda a variables definidas en su ámbito exterior
                           offvalue=0,
                           command=display,
                           font=('Arial',20),
                           fg='#F0F4A4',
                           bg='#808080',
                           activeforeground='#F0D4F4',
                           activebackground="#606060",
                           padx=0,
                           pady=0,
                           image=mess,
                           compound=BOTTOM
                           )
check_button.pack(side=BOTTOM)
window.mainloop()