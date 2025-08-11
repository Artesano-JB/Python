from tkinter import *


def submit():
    input = text.get('1.0', END)
    print(input)
window = Tk()

text = Text(window,
            font=("courier new", 20),
            bg = ("light yellow"),
            height=8,
            width=20,
            padx=5,
            pady=5,
            fg="brown"
            )
text.pack()

button = Button(window, text='submit', command=submit)
button.pack()
window.mainloop()