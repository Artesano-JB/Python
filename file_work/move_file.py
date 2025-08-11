import os

source = "mytext.txt" #como está en la carpeta del proyecto, sólo necesito el nombre
destination = "C:\\Users\\usuario\\Desktop\\mytext.txt"
#puedo mover una carpeta escribiendo su nombre en source y en destination
try:
    if os.path.exists(destination):
        print(source, "is already there")
    else:
        os.replace(source, destination)
        print(source, "was moved")

except FileNotFoundError:
    print(source + " was not found")
