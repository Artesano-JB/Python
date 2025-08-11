import os
import shutil

#path = 'mytext.txt'
path = 'folder'
try:
    #os.remove(path) #delete a file
    #os.rmdir(path) #delete a directory
    shutil.rmtree(path) #delete directory containing file
except FileNotFoundError:
    print(path,"was not found")
except PermissionError:
    print("You do not have permission to delete that")
except OSError:
    print("you cannot delete that")
else:
    print(path,"was deleted")
