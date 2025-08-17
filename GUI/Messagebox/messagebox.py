from tkinter import *
from tkinter import messagebox

window = Tk()

def click():
    #messagebox.showinfo(title="Surprise", message="It works!")
    
    #for i in range(3):
    #    messagebox.showwarning(title="Don't click it", message="leave me alone")
    #messagebox.showerror(title="ERROR", message="Dunno what happened")
    
    #if messagebox.askokcancel(title="Choose carefully", message="Do you want to play a game?"):
    #    print("'twas a joke! No game for you")
    #else:
    #    print("bummer")
    
    #if messagebox.askretrycancel(title="Choose carefully", message="Try it again?"):
    #    print("Oh, I forgot what we were doing")
    #else:
    #    print("Your choice...")

    #if messagebox.askyesno(title='Food choice', message="Empanadas árabes?"):
    #    print("best empanadas")
    #else:
    #    print("Bah")

    #answer = messagebox.askquestion(title="Outside temperature", message="Is it cold outside?")
    #if(answer == 'yes'):
    #    print("Grab a coat before going outside!")
    #else:
    #    print("You won't need a coat then")

    answer=messagebox.askyesnocancel(title="A drink", message="Let's grab something to drink",icon='info') #icon puede ser tmb warning o error
    if (answer==True):
        print("A smoothie would be nice")
    elif (answer==False):
        print("So you aren't thirsty")
    else:
        print("Just water")
button = Button(window, command=click, text="click this")
button.pack()






window.mainloop()