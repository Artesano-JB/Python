import shutil
#copyfile() = copies contents of a file
#copy() = copyfile() + permission mode + destination can be a directory
#copy2() = copy + copies metadata (file's creation and modif times)

shutil.copyfile('mytext.txt', 'mytext_copy.txt')
