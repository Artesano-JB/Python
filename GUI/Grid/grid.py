from tkinter import *

#grid() = geometry manager that organizes widgets in a table-like structure in a parent

def show_info():
    f_name = f_name_entry.get()
    l_name = l_name_entry.get()
    email = email_entry.get()
    print("your full name is:",f_name, l_name, "; your email is:", email)

window = Tk()

titleLabel = Label(window, text="Enter info", font=("Console", 20)).grid(row=0, column=0, columnspan=2)

f_name_label = Label(window, text="First name:",width=20, bg="orange")
f_name_label.grid(row=1, column=0)

f_name_entry = Entry(window)
f_name_entry.grid(row=1, column=1)

l_name_label = Label(window, text="Last name:", bg="purple")
l_name_label.grid(row=2, column=0)

l_name_entry = Entry(window)
l_name_entry.grid(row=2, column=1)

email_label = Label(window, text="Email:", bg="gray")
email_label.grid(row=3, column=0)

email_entry = Entry(window)
email_entry.grid(row=3, column=1)

submitButton = Button(window, text="Submit", command=show_info).grid(row=4, column=0, columnspan=2)

window.mainloop()