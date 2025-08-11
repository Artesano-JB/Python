#primer programa en python

print("testeando 1,2,3")

if 3>2:  
    print("tres es mayor que dos") #4 espacios de indentación indican que 
                                 #es parte del if.
    '''
    This is a multi-line comment
    using triple single quotes.
    It can span multiple lines.
    '''

    """
    This is also a multi-line comment
    using triple double quotes.
    It's often preferred for docstrings.
    python ignora los strings que no estén asignados a una función
    """

#variables en python

x = 10
y = "luca" #es lo mismo que escribir 'luca'
print(x, y) #10 luca
print(x, y, sep=', ') #10, luca

#casting: indico el tipo de la variable.

x = str(3) #x -> "3"
y = int(3) #y -> 3
X = float(10) # X -> 10.0, x!=X mayusculas se distinguen de minusculas
z = float(3) #z -> 3.0
print(x, y, z, sep=', ') #3, 3, 3.0

#saber el type de una variable: type(variable)
print(type(x), type(y), type(z), "X is " + str(type(X)), sep=', ') #se pueden concatenar srtings en un print.
#tuve que cambiar el tipo de type X a un string para poder concatenar

#variable name rules: 
#Must start with a letter or underscore 
#cannot start with a number -> age2 -> true, 2age -> false
#can only contain alphanumeric char and underscores _
#Names are case sensitive: age != Age != AGE
#not be a keyword: if, else, while, for.
#ej ilegales: 2myvar, my-var, my var.

#multiword variable:
#3 ways of writing them:
#Camel case: every word except the first start with capital letter: myVariableName
#Pascal Case: every word starts with capital letter: MyVariableName
#snake case: every word separated by underscore: my_variable_name

#assign multiple values to variables:
x, y, z = "Blue", 13, "Black"
print(x,y,z) #blue 13 black

#assign single value tu multiple variables
x = y = z = "Blue"
print(x,y,z) #blue blue blue

#unpacking a collection 
colors = ["red", "yellow", "blue", "purple"] #collection
w,x,y,z = colors 
print(w,x,y,z) #red yellow blue purple
print(w + x + y + z) #redyellowbluepurple

g = "g es una variable global"
def myfunc():
    global g1 
    g1 = " y g1 también"
    b = "variables locales"
    a = "y usa sólo "
    print("primera funcion mia " +  a + b)

myfunc()
print(g + g1)