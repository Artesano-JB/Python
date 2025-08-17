from tkinter import *

# widgets = GUI elements: buttons, textboxes, labels, images
# windows = serves as a container to hold or contain these widgets.

window = Tk() #instantiate an instance of a window
window.geometry("450x450")
window.title("First GUI program")

icon = PhotoImage(file='logo.png')#sólo lee png, no lee jpg ni aunque estén renombrados
window.iconphoto(True,icon)
window.config(background = "#383838")


"creating labels"

#area widget with texts and/or images within a window

photo = PhotoImage(file='eyes.png')

label = Label(window,
              text="Write your name!",
              font=("Sans", 10, 'bold'),
              fg='black', 
              bg="#FFFFF1",
              padx = 40,
              pady = 40,
              image=photo,
              compound='right')

label.pack()
label.place(x=45, y=0)
#window.mainloop() #place window on computer scree, listen for eveclsnts

"buttons"

count = 0

def click():
    global count 
    count += 1
    print(count)
    if count == 15:
        count=0
        print("Pulsaste 15 veces! Se resetea el contador")

red_button = PhotoImage(file="red_button.png")

button = Button(window, 
                text="click this!",
                command = click,
                font = ("Sans", 25),
                fg = "#003F3F",
                image = red_button,
                compound = "bottom")#la imagen se ubica al tope
button.pack()
button.place(x=130, y=190)
#window.mainloop()


"Entry box"

done = FALSE

def submit():
    global done 
    if (done == FALSE):
        username = entry.get()
        print("Hello", username)
        entry.config(state=DISABLED)
        done = TRUE
    else:
        pass

def delete():
    global done
    entry.config(state=NORMAL)
    entry.delete(0,END)
    done = FALSE

def backspace():
    entry.delete(len(entry.get())-1, END)#elimina el último elem de entry.

entry = Entry(window, 
              font=("Arial", 10),
              fg ="#707070",
              bg="white",
              #show="*"
               )#en vez de mostrar los caracteres escritos, muestra siempre el mismo caracter *. Útil para passwords.
#entry.insert(0,'Spongebob')
entry.pack()
entry.place(x=60, y=150)



submit_button = Button(window, text="submit", command=submit)
submit_button.pack()
submit_button.place(x=210,y=150 )

delete_button = Button(window, text="delete", command=delete)
delete_button.pack()
delete_button.place(x=260,y=150 )

backspace_button = Button(window, text="backspace", command=backspace)
backspace_button.pack()
backspace_button.place(x=305,y=150 )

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
                           fg='#00F4A4',
                           bg='#808080',
                           activeforeground='#00F4F4',
                           activebackground="#606060",
                           padx=0,
                           pady=0,
                           image=mess,
                           compound=BOTTOM
                           )
check_button.pack(side=BOTTOM)
#window.mainloop()


"radio button"

def choose():
    print("You chose", size[var_x.get()])

size =["Small", "Medium", "Large", "Extra Large"]
sock = PhotoImage(file="sock.png")
var_x = IntVar()
y_place= 230
for index in range(len(size)):
    radiobutton = Radiobutton(window,
                              text=size[index], #adds text to radio buttons
                              variable=var_x, #groups radiobuttons together if they share the same variable
                              value=index,    #assigns each radiobutton a dif value
                              padx = 0,
                              font=("sans", 8),
                              image = sock,
                              compound='right', #moves img to the right
                              indicatoron=0, #eliminate circular indicators.
                              #width= 80# sets width of radio buttons
                              command=choose)
    radiobutton.pack(anchor=W)
    radiobutton.place(x=0, y=y_place)
    y_place += 40

"scale"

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
scale_title.place(x=395, y=142)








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
scale.place(x=395, y=187)

button = Button(window, text='submit',
                command=submit,
                image=hot_image,
                compound="top",
                fg = "#DF4F11",
                bg = "#204050"
                )
button.pack(side=RIGHT)
button.place(x=395, y=390)
window.mainloop()


"listbox"