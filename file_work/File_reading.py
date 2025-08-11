
#file_path = input('enter the filepath to read said file')
file_path = 'C:\\Users\\usuario\\Desktop\\juegos.txt' 
with open(file_path) as file: #closes files automatically after opening
    print(file.read())
print(file.closed)

try: #if this can fail, we use try to print the error in case it fails.
    with open('test.tx') as file:
        print(file.read())
except FileNotFoundError:
    print("File not found")
    