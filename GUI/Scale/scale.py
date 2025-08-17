from tkinter import *

window = Tk()
window.config(background="#204050")

def submit():
    print("The temperature is:", scale.get(), "degrees celsius")

hot_image= PhotoImage(file="hot.png")
cold_image= PhotoImage(file="cold.png")

scale_title = Label(window,
                    text= "temp",
                    image=cold_image,
                    compound="bottom",
                    font=("sans",13),
                    fg = "#DF4F11",
                    bg = "#204050",
                    padx=3)
scale_title.pack()









scale = Scale(window,from_=0,
              to=100,
              length = 200,
              orient=VERTICAL, #orientation of scale
              font = ("Sans",10),
              tickinterval=10,#adds numeric indicators
              showvalue=0, #hide current value
              resolution = 5,
              troughcolor = "#F6Af3a",
              fg = "#DF4F11",
              bg = "#204050",
              highlightthickness=0,
              highlightcolor="#DF4F11"
              #bd=0,
              )
scale.set((scale['from']+scale['to'])/2) #posiciona slider en el medio.
#from es el valor inicial, to es el valor final, suma a+b/2 y obtiene el promedio entre los 2.
scale.pack()

scale_end = Label(window, image=hot_image, bg="#204050")
scale_end.pack(

)
button = Button(window, text='submit',
                command=submit,
                compound="top",
                fg = "#DF4F11",
                bg = "#204050"
                )
button.pack()

window.mainloop()

