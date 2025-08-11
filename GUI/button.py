from tkinter import *
#print(button.keys()) imprime las opciones del widget
window = Tk()

counter = 0

def click():
    global counter
    counter += 1
    print(counter)
    if counter == 10:
        counter=0
        print("BOOM!")
        button["state"] = DISABLED 

rb = PhotoImage(file ="red_button.png")

button = Button(window,
                text = "Don't press",
                command=click,
                font=("Sans",15),
                fg="#00FF00",
                bg="gray",
                activeforeground="green",
                activebackground="gray",
                state=ACTIVE,
                image=rb,
                compound='bottom'
                )
button.pack()


window.mainloop()
