
text = ('Estoy creando un archivo de texto!\n '
        'a ver cómo sale todo esto')

with open("mytext.txt", 'w') as file: #cierra mytext.txt automaticamente cuando termina. Si no hay un archivo llamado así, lo crea automaticamente.
    file.write(text)