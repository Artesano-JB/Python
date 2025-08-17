"types"
#exit code 0 == exito!
#print("You don't love pizza")
#print("but you love dogs")

#first_name = "Juan"
#last_name = "Perez"
#full_name = first_name + " " + last_name
#el espacio es para que no queden los 2 nombres pegados
#print(full_name) imprime Juan Perez

#age = 21
#age = age + 1 # age += 1 hace lo mismo
#print("your age is " + str(age))

#height = 250.1
#print(height)
#print("your height is: "+ str(height) + "cm")
#print(type(height))

#human = False
#print("are you a human: "+ str(human))
#print(type(human))

"multiple assignment"
#name, age, attractive = "Brother ", 21, True
#print(name, age, attractive)

#Spongebob = Patrick = Sandy = Squidward = 30
#print(Spongebob, Patrick, Sandy, Squidward)

#print(len(name))
#print(name.find("B")) #indica el indice del caracter especificado, es decir en que parte del string está
#print(name.capitalize()) mayuscula a la primera letra
#print(name.upper()) todo en mayus
#print(name.lower()) todo en minus
#print(name.isdigit()) indica si es digito
#print(name.isalpha()) true si sólo tiene letras
#print(name.count("r")) cuenta cant de r
#print(name.replace("B", "P"))
#print(name*2) imprime el nombre 2 veces seguidas

"typecasting"
#x=1
#y=2.0
#z="3"

#z = float(z) #casteo permanente
#x = float(x)

#print("x is " + str(x))
#print("y is " + str(y)) #castea float a integer, pero sólo en el print. No es permanente


#print(z*3) #como z es int, ahora da 9

#name = input("Enter your name: ")
#age = int(input("Enter your age: "))
#height = float(input("How tall are you? In centimeters please "))

#print("hello "+ name + " you are " + str(age) + " years old and " + str(height) + "cm tall")

"math functions"
#import math  #habilita unas cuantas funciones matemáticas

#pi = 3.14
#x = 1
#y = 2
#z = 3

#print(round(pi)) #redondea pi a 3
#print(math.ceil(pi)) #redondea para arriba. Da 4
#print(math.floor(pi)) #redondeo hacia abajo, 3
#print(abs(pi)) #valor absoluto
#pint(pow(pi, 2)) #pow es power, de elevar. En este caso eleva al cuadrado
#print(math.sqrt(pi)) #sqrt es square root, saca raiz cuadrada
#print(max(x,y,z)) #saca el máx entre las 3 variables
#print(min(x,y,z)) #devuelve el mín

"string slicing"
#slicing = create a  substring by extracting elem from another string
#indexing[] or slice()
#[start:stop:step] step es para contar cada una cantidad determinada de caracteres
#name = "José Beretta"

#first_name = name[0:4] #el primer indice es inclusivo, el segundo exclusivo.
#name[0:4] #es como escribir name[0:4) no toma el indice 4, sino que toma hasta el 3
#last_name = name[4:12]
#print(first_name, last_name)

#bizarre_name = "Jeeowwsiié"
#normal_name = bizarre_name[0:10:3] #toma sólo las letras en posición 0, 3, 6 y 9
#reversed_name = normal_name[::-1] #invierte el orden del string, en vez de José, tiene ésoJ
#print(normal_name, reversed_name)
#website1 = "http://google.com"
#website2 = "http://wikipedia.com"
#slice = slice(7,-4,) #-4 elimina los últimos 4 caracteres, 7 será el caracter inicial
#print(website1[slice]) # imprime sólo google
#print(website2[slice]) # imprime sólo wikipedia

"if statement"
#if statement

#age = int(input("how old are you? "))

#if age >= 18:
#    if age >= 80:
#        print("You are too old! Take care, grandpa.")
#    else:
#        print("You are an adult")
#elif age < 0:
#    print("You haven't been born yet.Impossible!")
#else:
#    print("You are underage. No booze for you")
#
#logical operators (and, or, not)

#temp = int(input("What is the temperature outside? "))
#
#if not(temp < 5 or temp > 30): #es lo mismo que if temp >= 5 and temp <= 30
#    print("Temp is good, go outside!")
#elif temp < 5:
#    print("It's too cold, don't go outside!")
#else:
#    print("It's too hot.Search for an AC.")

"while loops"
#while loops

#name = "Juan"

#while 1==1:
#    print(name + " is stuck in a loop")

#name = "" #longitud 0
#
#while len(name) == 0: #mientras su longitud sea 0, el loop se repite.
#    name = input("enter your name: ")
#otra forma de hacerlo : name = None -> es como asignar null
#None es un valor falsy: valor que en contexto booleano equivale a false. Cualquier string distinto de "" (vacio) equivale a true en un contexto booleano
#while not name... not name = not null = not 0 = 1 = true. Cuando escriben algo, el valor cambia de 0.
#print("hello " + name)

"for loops"
#for loop: ejecuta una cantidad limitada de veces el loop.
#while loop: ilimitado; for loop: limitado.

#for i in range(10):
#    print(i+1)

#for i in range(50,100,2): #primer nro: inicio (inclusivo), segundo nro: final (exclusivo) cuenta de 50 hasta 99
#print(i)         #2 -> cuenta cada 2 nros

#for i in "Line": #imprime L i n e separados por saltos de linea
#print(i)

#import time
#
#for seconds in range(5, 0, -1): #con el -1 le indico que empieza en 5 y baja hasta 0.
#    print(seconds)
#    time.sleep(1) #frena 1 segundo
#print("I'm awake!")

"Nested loops"
#Nested loops

#rows = int(input("How many rows would you like?"))
#columns = int(input("How many columns would you like?"))
#symbol = input("enter a symbol to use")
#
#for i in range(rows):
#    for j in range(columns):
#        print(symbol, end=" ") #end le indica que no haga salto de línea. Imprimirá todas las columnas consecutivamente
#    print() #agrega el salto de línea al final de la columna. Por defecto, end = "\n"

#Loop control statement: break, continue and pass

#while True:
#    name = input("Write your name: ")
#    if name != "":
#        break
#print("your name is " + name)

#phone_number = "12-333-211"

#for i in phone_number:
#    if i == "-":
#        continue
#    print(i, end="")

#for i in range(1,21):
#    if i == 13:
#        pass
#    else:
#        print(i)

"list"

#food = ["orange", "banana", "meat", "eggs"]
#food.append("milk") #agrega milk al final de la lista
#food.remove("meat")
#food.pop() #quita el ultimo elem de la lista
#food.insert(1, "apple") #agrega elem en el indice 1
#food.sort() #ordena alfabéticamente
#food.clear() #borra todo de la lista

#for x in food:
#    print(x, end=" ")

"2D list"
#2D list: list of lists

#drinks = ["water", "wine", "orange juice"]
#dinner = ["chicken breast", "steak", "spaghetti"]
#dessert = ["ice cream", "pavlova", "fruits"]
#food = [drinks, dinner, dessert]

#print(food[0]) #imprime todos los elem de drinks o la lista en la posición 0
#print(food[0][0]) #imprime el primer elem de la primera lista
#for i in range(3):
#    for j in range(3):
#        print(food[i][j], end=", ")
#    print()

"Tuples"

#student = ("Juan", 15, "H")
#print(student.count("H"))
#print(student.index("H"))

#for x in student:
#    print(x, end=", ")
#print()
#if "Juan" in student:
#    print("Student's name is Juan")

#set : conj sin orden ni indice
#utensils = {"fork", "spoon", "knife", "knife"}
#dishes = {"bowl", "cup", "spoon"}

#utensils.add("napkin")
#utensils.remove("fork")
#utensils.clear()
#utensils.update(dishes)
#dinner_table = utensils.union(dishes) #hace un set a partir de la unión de otros 2
#print(utensils.difference((dishes)))
#print(utensils.intersection(dishes)) #devuelve los elementos que están en ambos sets.

#for x in dinner_table: #si un elemento se repite, sólo lo usa 1 vez
#    print(x)

"Dictionary"
#Dictionary: collection of unique key:value pairs

#capitals = {"Córdoba" : "Córdoba", "Chaco" : "Resistencia", "Jujuy": "San Salvador"}

#capitals.update({"Tucumán":"San Miguel"}) #agrega el nuevo par a capitals
#capitals.update({"Tucumán":"San Miguel de Tucumán"}) #actualiza el valor existente en Tucumán.
#capitals.pop("Tucumán")
#capitals.clear()

#capitals es ahora un diccionario
#print(capitals.get("Tucumán")) # como no está la key Tucumán, imprime none. Útil para saber qué keys están en el diccionario
#print(capitals["Chaco"]) #imprime Resistencia, el valor asociado a la key Chaco.
#print(capitals.keys())
#print(capitals.values())
#print(capitals.items())
#for key,value in capitals.items():
#    print(key,value)

"index operator []"

#name = "jojo Bizarro"
#if(name[0].islower()):
#    print(name + " it's lowercase. Let´s correct it.")
#    name = name.capitalize()
#print(name)
#
#first_name = name[0:4].upper()
#print(first_name)
#last_name = name[5:].lower() #al dejar vacio el 2do indice, guarda todo hasta el final.
#print(last_name)
#last_character = name[-1] #toma el último caracter
#print(last_character)

"functions"

#def advice(f_name, l_name, money):
#    print("Don't waste money, " + f_name + " " + l_name)
#    print("you have "+str(money)+" dollars left")
#    print("have a nice day")
#first_name = "Noto"
#last_name = "Copona"
#advice(first_name, last_name, 40)

"return statement"


#def multiply(number1, number2):
#    return number1 * number2


#x = multiply(3, 2)
#print(x)

"keyword arguments"
#arguments preceded by an identifier when we pass them
#to a function
#def welcome(first,middle,last):
#    print("Welcome, " +first,middle,last)

#welcome(last = "friend", first="my", middle="dear")

"nested function calls" #function calls inside
#other function calls.

#print(round(abs(float(input("enter a whole positive number")))))
#recibe un numero, lo convierte a float, saca su valor absoluto,
#lo redondea y lo imprime

"scope" #the region that a variable is recognized

#name = "Arturo"#global variable, global scope
#
#def display_name():
#    name = "Juno"#local variable, local scope
#    print(name)
#display_name() #Juno
#print(name) #Arturo

"args parameter" #pack all argumentss in a tuple

#def add(*numbers): #lo que sigue al asterisco
#    sum = 0        #puede ser cualquier cosa.
#    for i in numbers:
#        sum += i
#    return sum
#
#print(add(1,2,3,4,5,6,7,8,9))
#
#def add2(*num_list):
#    sum = 0
#    num_list = list(num_list) #modifiable type. Now i can modify the arguments as I wish.
#    num_list[6] = 0 #first arg will be 0. must have at least 7 arguments to work.
#    for i in num_list:
#        sum += i
#    return sum
#
#print(add2(1,2,3,4,5,6,7,8,9))

"kwargs" #parameter that packs all argumens into a dictionary
         #useful so a function can accept a varying amount of keyword arguments.
#def hello(**kwargs):
    #print("hello" + kwargs['first'],kwargs['last'])
    #print('hello', end=' ')
    #for key,value in kwargs.items(): es key,value porque primero le doy la key y dsps el valor de la misma.
        #print(value, end=' ')

#hello(title='Mr.', first='Kato', middle='Jun', last='Amano' )

"str.format()"

#animal = "cow"
#item = 'moon'
#print('The',animal , "jumped over the", item)
#print('the {} jumped over the {}'.format(animal, item))
#print('the {1} jumped over the {0}'.format(animal, item))#positional argument
#print('the {1} jumped over the {1}'.format(animal, item))#positional argument
#print('the {animal} jumped over the {item}'.format(animal='rat', item='hat'))#keyword argument.
#print('the {item} jumped over the {item}'.format(animal='rat', item='hat'))#keyword argument.
#para determinar cómo será el print, escribo en los {} las keywords en el orden que quiero
#{} es como el % en C.

#text = "the {} jumped over the {}"
#print(text.format(animal, item))

#spice = 'pepper'
#print("{} is spicy".format(spice))
#print("Well,that {:7} is spicy".format(spice)) #len(spice) < 7 para que haya padding, es decir deje espacios.
##si la string tiene 3 caracteres, deja 4 espacios a la derecha.
##si tiene más de 7, no cambia nada.
#print("Well,that {:>7} is spicy".format(spice))
#print("Well,that {:^8} is spicy".format(spice))

#number = 3.14159
#
#print('the number pi is {:.2f}'.format(number))
#print('the number pi is {num:.3f}'.format(num=3.14159))#redondea a 3.142
#print('the number is {num:,}'.format(num=300000))#agrega comas cada 3 digitos
#print('the number is {num:b}'.format(num=3000))#numero en binario
#print('the number is {num:o}'.format(num=3000))#numero en octagesimal
#print('the number is {num:X}'.format(num=3000))#hexadecimal
#print('the number is {num:e}'.format(num=3000))#notación científica

"random module: random numbers"
#import random
#x = random.randint(1,6) #genera número random entre 1 y 6. útil para por ej juego de dados.
#print(x)
#y= random.random() #genera decimal random
#print(y)
#myList= ['rock', 'paper', 'scissors']
#z = random.choice(myList)
#print(z)
#
#cards = [1,2,3,4,5,6,7,8,9,10,'J','Q','K','A']
#random.shuffle(cards)
#print(cards)

"exception handling"
#try:
#    numerator = int(input("enter numerator: "))
#    denominator = int(input("enter denominator: "))
#    result = numerator/denominator
#except ZeroDivisionError as e:
#    print(e)
#    print("Division by zero is indeterminate")
#except ValueError as e:
#    print(e)
#    print('incorrect input, enter numbers')
#except Exception as e:
#    print(e)
#    print('something went wrong')
#else:
#    print(result)
#finally:
#    print('This line will always be printed')

"modules"
#Used with modular programming: separate a program into parts.

#import messages
#messages.hello()
#messages.goodbye()

#import messages as msg
#msg.polite()
#msg.goodbye()

#from messages import polite,goodbye
#polite()
#goodbye()

#help("modules")

"super function"
#super() is used to give acces to the methods (funciones de una clase) of a parent class
#returns a temporary object of a parent class when used.
#useful to reuse code from parent class, and to manage multiple inheritance.
#class Rectangle:
#    def __init__(self, length, width):
#        self.length = length
#        self.width = width
#
#class Square(Rectangle):
#    def __init__(self, length, width):
#        super().__init__(length, width) #I use super to acces init function on Rectangle (parent class)
#    def area(self):
#        print("area =", self.length*self.width)
#
#class Cube(Rectangle):
#    def __init__(self, length, width, height):
#        super().__init__(length, width) #again, super to use parent __init__. That way, I avoid writing the same thing twice.
#        self.height = height
#    def volume(self):
#        print("volume =", self.length*self.width*self.height)
#
#square = Square(3,3)
#cube = Cube(4,4,4)
#square.area()
#cube.volume()

"abstract classes"
#prevents user from creating object of that class. Useful for unfinished or incomplete classes
#compels a user to override abstract methdos in a child class
#abstract class = class which contains one or more abstract methods.
#abstract method = method that has a declaration but not an implementation

#from abc import ABC, abstractmethod
#
#
#class Vehicle(ABC): # ABC lo convierte en clase abstracta (Abstract Base Class)
#    @abstractmethod #esto impide que un usuario use vehicle.go(). Nos sirve pues no está definida todavía.
#    def go(self):#le dice a la subclase: si heredas de mí, necesitas sobreescribir esta función.
#        pass 
#    @abstractmethod
#    def stop(self):
#        pass
#
#
#
#class Car(Vehicle):
#    def go(self): #overrides go
#        print("You drive the car")
#    def stop(self):
#        print("Car has stopped")
#
#class Motorcycle(Vehicle):
#    def go(self):
#        print("You drive the motorcycle")
#    def stop(self):
#        print("Motorcycle has stopped")
#
##vehicle = Vehicle()
#car = Car()
#motorcycle = Motorcycle()
#
#car.go()
#car.stop()
#motorcycle.go()
#motorcycle.stop()

"objects as arguments"

#class Car:
#    color = "white" 
#
#def change_color(auto, color):
#    auto.color = color
#car_1 = Car()
#car_2 = Car()
#car_3 = Car()
#
#change_color(car_1,"red")
#change_color(car_2,"blue")
#change_color
#
#print(car_1.color)
#print(car_2.color)
#print(car_3.color)

"duck typing"
#concept where class of object is less important than methods/attributes
#class type is not checked if minimum methods/attributes are present
"if it walks like a duck, and quaks like a duck, then it must be one"

#class Duck:
#    def walk(self):
#        print("This duck is walking")
#    def talk(self): 
#        print("This duck is qwacking")
#
#class Chicken:
#    def walk(self):
#        print("This chicken is walking")
#    def talk(self): 
#        print("This chicken is clucking") 
#    
#class Person:
#    def catch(self, duck): # como chicken tiene las mismas funciones que duck, puedo pasar chicken o duck equivalentemente.
#        duck.walk()
#        duck.talk()    
#        print("You caught the critter")
#
#duck = Duck()
#chicken = Chicken()
#person = Person()
#
#person.catch(duck)

"walrus operator :="
# assigns values to variables as part of a larger expressin

#print(happy := True)

#foods = list()
#while True:
#    food = input("What food do you like? ")
#    if food == "quit":
#        break
#    foods.append(food)

#while food := input("What food do you like? ") != "quit": #guarda input en food y compara con quit.
#    foods.append(food)

"functions to variables"

#amazed = print 
#amazed("This is amazing!")
#
#def test():
#    print("This is a test. I hope it works!")
#
#var = test 
#var() #me permite llamar a test a través de var, es decir con otro nombre.

"Higher order function"
#function that: accepts a function as an argument or returns a function

#def loud(text):
#    return text.upper()
#
#def quiet(text):
#    return text.lower()
#
#def hey(func):
#    text = func("Hey")
#    print(text)
#
#hey(quiet)
#hey(loud)
#
#def divisor(x):
#    def dividend(y):
#        return y / x 
#    return dividend
#
#divide = divisor(2)
#print(divide(10))

#Internamente, Python crea un objeto función con un entorno (closure) asociado,
#que recuerda los valores de las variables libres, como x.

"lambda function"
#function written in 1 line, using lambda keyword.
#any number of args, only 1 expression.
#useful as a throwaway/temporal function.
#estructura: lambda (variables) : valor de return (return automático, devuelve implicitamente lo que está a derecha de :).
#double = lambda x: x * 3
#multiply = lambda x, y: x * y 
#add = lambda x, y, z: x + y + z
#full_name = lambda first_name, last_name: first_name +" "+ last_name
#age_check = lambda age : True if age >= 18 else False 
#
#print(double(3))
#print(multiply(6,3.4))
#print(full_name("jo","be"))
#print(age_check(15))

"sort()"
#uses: method is var_name.sort(), function is sorted(var_name). function sorts var_name and returns it sorted
#at the right is how to write them vv
#sort() method = lists -> list.sort()
#sort() function = iterables -> sorted_iterable = sorted(unsorted_iterable)

#students = ["Lara", "Lautaro", "Andrea", "Pepe"]#list
#students = ("Lara", "Lautaro", "Andrea", "Pepe") #tuple, no funciona por ser inmutable.

#students.sort()
#students.sort(reverse = True)
#sorted_students = sorted(students) #devuelve la lista ordenada.
#sorted_students = sorted(students, reverse = True) #devuelve la lista ordenada en orden inverso

#for i in students:
#    print(i)

#students = [("Lara", 16, "A"), ("Lautaro", 17, "C"), ("Andrea", 15, "C"), ("Pepe", 16, "B")] #list of tuples
#students.sort()

#grade = lambda grades :grades[2] #grades a izq: nombre de la variable a usar. grades a derecha: en esa misma variable, tomo el elem en la posición 2 (python empieza en posición 0, pos 2 sería 3er elemento)
#students.sort(key=grade, reverse=True) #usa grade para obtener y asignar keys a cada elemento, luego los ordena según sus keys y así quedan los valores ordenados por grade


# keys : value -> "A" : ("Lara"...), "C" : ("Lautaro"...), "C" : ("Andrea"...), "B" : ("Pepe",...)
#luego los ordena por las keys de mayor a menor (orden alfabético):
#"A" : ("Lara"...), "B" : ("Pepe",...), "C" : ("Lautaro"...), "C" : ("Andrea"...)

#age = lambda age :age[1] 
#students.sort(key=age) 
#for i in students:
#    print(i)

#iterable:

#students_iterable = (("Lara", 16, "A"), ("Lautaro", 17, "C"), ("Andrea", 15, "C"), ("Pepe", 16, "B")) #tuple of tuples
#
#sorted_students = sorted(students_iterable, key=age)
#
#for i in sorted_students:
#    print(i)


"map function"
#applies function to each item in an iterable (list, tuple, etc)
#use: map(function, iterable)

#jewelry = [("golden necklace", 3000),
#           ("diamond ring", 5000),
#           ("silver bracelet", 300),
#           ("saphire earrings", 1000)]

#to_euros = lambda data: (data[0], data[1]*0.86)

#def to_euros(data):
#    return (data[0], data[1]*0.86)
#
#
#jewelry_euros = map(to_euros, jewelry) #iterador perezoso. no aplica inmediatamente la función a todos.
#                                       #aplica to_euros cuando se lo recorre, por ej con el for que hago abajo.
#for i in jewelry_euros:
#    print(i)
#
#to_dollars = lambda data: (data[0], round(data[1]/0.86, 2)) #round(var, 2) redondea a 2 decimales.
#
#jewelry_dollars = map(to_dollars, jewelry)
#
#for i in jewelry_dollars:
#    print(i)

"filter fun"
#filter() = creates collection of elem from iterable for which a function returns True
#básicamente filtra aquellos elem que cumplen la condición de la función booleana
#filter(function, iterable)
#
#bottles = [("medium", 1.5),
#           ("big", 2.25),
#           ("average", 1),
#           ("small", 0.5),
#           ("XL", 5)]
#
#def less_than_2L(bottles):
#    if bottles[1] < 2:
#        return True
#
#smaller_bottles = list(filter(less_than_2L, bottles))
#for i in smaller_bottles:
#    print(i)
#
#def bigger_than_2L(b):
#    if b[1] > 2:
#        return True
#    
#bigger_bottles = list(filter(bigger_than_2L, bottles))
#
#for i in bigger_bottles:
#    print(i)

"reduce function"
#   reduce() apply a function to an iterable and reduce it to a single cumulative value.
#   performs function on first two elements and repeats process until 1 value remains.
# reduce(function, iterable)

#import functools

#numbers_summatory = []

#for i in range(10+1): # funcion sumatoria i, iniciando en i = 1 hasta i = 10
#    numbers_summatory.append(i)
#
#def sum(x,y):
#    return x+y

#summatory = functools.reduce(sum, numbers)
#summatory = functools.reduce((lambda x,y: x + y), numbers)

#numbers_factorial = []
#
#for i in range(1,6): #debo indicar que inicie en 1 o dará siempre 0
#    numbers_factorial.append(i)
#
#def multiply(x,y):
#    return x*y
#
#factorial = functools.reduce(multiply, numbers_factorial)
#
#print(factorial)

"list comprehension"
#   a way to create a list with less syntax
#   can mimic certain lambda functions, easier to read.
# list = [exrpression for item in iterable] -> first the expression, for example a multiplication, then write a for i in iterable range
# list = [exrpression for item in iterable if conditional]
# list = [exrpression if/else for item in iterable]

#squares = []
#for i in range(1,11):
#    squares.append(i*i)
#print(squares)

#let's rewrite it with less syntax

#squares = [ i * i for i in range(1,11)]
#squares_bool = [ ((i * i) < 50) for i in range(1,11)]
#
#people = [("Juan", 19), ("Pedro", 21), ("Juanito", 15), ("Laila", 17)]
#
#age = ["Adult" if i[1] >= 18 else "Minor" for i in people]
#
#print(squares)
#print(squares_bool)
#print(age)

"dictionary comprehension"
#   create dictionaries using an expression
#   can replace for loops and certain lambda functions
# dictionary = {key: expression for (key, value) in iterable}

#average_weight_KG = { 'hippopotamus': 3000, 'tiger': 200, 'giraffe': 1000, 'crocodile': 450}
#average_weight_pounds = {key : round(value*2.2) for (key,value) in average_weight_KG.items()} #si no uso .items(), sólo obtengo claves
#
#print(average_weight_pounds)

#if cond

#animals = {"eagle": "predator", "lion": "predator", "dove": "prey", "cow":"prey"}
#predators_only = {key : value for (key,value) in animals.items() if value == "predator"}
#prey_only = {key : value for (key,value) in animals.items() if value == "prey"}
#
#
#print(predators_only)
#print(prey_only)

#if/else 

#animals_weight = {"eagle": 5, "lion": 190, "dove": 1, "wolf": 55, "cow":500}
#weight_check = {key : ("heavy!" if value >= 50 else "light") for (key,value) in animals_weight.items() }
#
#print(weight_check)
#
#def lift_check(kg):
#    if kg < 10:
#        return "easy lift!"
#    elif kg < 60:
#        return "kinda heavy"
#    else:
#        return "Too heavy to lift!"
#
#lifter = { key : lift_check(value) for (key,value) in animals_weight.items()}
#
#print(lifter)
    
"zip function"
#   agregate elems from two or more iterables (list, tuples, sets, etc)
#   creates zip object with paired elems stored in tuples for each elem

#boys = ["John", "Juan", "Peter"]
#girls = ("Ana", "Sylvia", "Guada")
#
#couples = zip(boys, girls)
#print(type(couples))
#
#for i in couples: 
#    print(i)
#
#couples = dict(zip(boys, girls))
#print(type(couples))
#
#for key,value in couples.items(): 
#    print(key,"and",value)
#
#usernames = ["LoboLoco", "MrYuyo", "Ladrador_Silencioso"]
#passwords = ["m4n4d4", "plantsvszombies11", "huau..."]
#login_date = [ "3/4/2022", "21/12/2012", "25/5/2025"]
#
#users = zip(usernames, passwords, login_date)
#
#for i in users:
#    print(i)


"if __name__ == '__main__'"
#1. Module can be run as a standalone program
#2. Module can be imported and used by other modules
#  permite hacer reutilizable un modulo al impedir que se corran 
#  automaticamente ciertas funciones si es importado
#  Python interpreter sets "special variables", one of which is __name__
#  Python will assign the __name__ variable a value of '__main__' if it's
#  the initial module being run
#import module_two
#
#print(__name__) #prints '__main__'
#print(module_two.__name__) 'prints module_two'

#if __name__ == '__main__': #to check if this module is run directly or indirectly.
#    print("running this module directly")
#else:
#    print("running other module indirectly")


#def salute():
#    print("I salute you!")
#
#
#if __name__ == '__main__': #se ejecuta directamente si corro este módulo
#    salute()               #pero si importo este módulo a otro, no se ejecuta a menos que llame a la función.

"time module"

#import time 
#print(time.ctime(0)) #obtains pc epoch, which is a fixed point in time used as reference.
#                     #epoch = when your computer thinks time began (reference point)
#print(time.ctime(100000000)) #adds 100000000 seconds to epoch
#
#print(time.time()/60/60/24/365) #amount of seconds/minutes/hours/days/years passed since epoch


#print(time.ctime(time.time())) #current date and time: time.time() devuelve la cant de seg desde el epoch, 
                               #ctime() toma esa cant de segundos y se los suma a la fecha y se los suma al epoch, devolviendo la fecha actual

#time_object = time.localtime() #info sobre tiempo, día de la semana, nro de día en el año, etc.
#time_object = time.gmtime() #UTC
#print(time_object)
#time.strftime(format, time_object) #ver format en documentación de python, hay muchos formatos
#print(time.strftime("%a", time_object)) #día de la semana
#local_time = time.strftime("%B, %d %Y %H:%M:%S", time_object)
#print(local_time) 

#time_string = "20 April, 2020"
#time_object = time.strptime(time_string, "%d %B, %Y")
#print(time_object)

#time_tuple = (2022, 6, 23, 6, 33, 12, 4, 128, 0) #año, mes, dia, hora, minutos, seg, dia de la semana, cant de días desde inicio del año, daylight saving time
#time_string = time.asctime(time_tuple)
#print(time_string)

#time_tuple = (2022, 6, 23, 6, 33, 12, 4, 128, 0) #año, mes, dia, hora, minutos, seg, dia de la semana, cant de días desde inicio del año, daylight saving time
#time_string = time.mktime(time_tuple) #convierte una fecha en segundos desde epoch
#print(time_string)

"multithreading"

#  thread: flow of execution. Like a separate order of instruction.
#  however, each thread takes a turn running to achieve concurrency
#  GIL = Global Interpreter Lock: allows only one thread to hold the control of the Python interpreter at any one time

#  CPU bound = program/task spends most of it's time waiting for internal events (CPU intensive)
#              use multiprocessing
# I/O bound = program/task spends most of it's time waiting for external events (user input, web scraping)
#              use multithreading

#import threading 
#import time 
#
#def eat_breakfast():
#    print("eating breakfast...")
#    time.sleep(3)
#    print("You ate breakfast")
#
#def drink_water():
#    print("Drinking water...")
#    time.sleep(5)
#    print("You drank water")
#
#def study():
#    print("Studying!")
#    time.sleep(6)
#    print("You finished studying")

# secuencialmente:
# eat_breakfast()
# drink_water()
# study()
# Total: 14 segundos en ejecutarse

#start = time.perf_counter()

# creemos threads para estas funciones
#x = threading.Thread(target = eat_breakfast, args=())
#x.start()

#y = threading.Thread(target = drink_water, args=())
#y.start()
#
#z = threading.Thread(target = study, args=())
#z.start()

# thread synchronization
# main thread has to wait for every other thread  to finish 
# only then can it continue with the rest of the instructions
#x.join()
#y.join()
#z.join()

# ahora el programa toma 6 seg en vez de 14, pues lo hacemos concurrente

#print(threading.active_count())
#print(threading.enumerate())
#end = time.perf_counter()
#print(end-start)

"daemon threads"
#  thread that runs in the background, not important for program to run
#  your program will not wait for daemon threads to complete before exiting
#  non daemon threads cannot normally be killed, stay alive until task is complete.

#  ex: background tasks, garbage collection, waiting for input, long running processes

#mport threading 
#mport time
#
#ef timer():
#   print()
#   count = 0
#   while True:
#       time.sleep(3)
#       count += 3
#       print("logged in for:", count, "seconds")

# = threading.Thread(target=timer, daemon=True)# así de facil se hace un daemon
#x.setDaemon(True) #otra forma de cambiar un thread normal a daemon
#.start()

#nswer = input("Do you want to exit?")

"multiprocessing"

#  running tasks in parallel on different CPU cores, bypasses GIL used for threading
#  Better for CPU bound tasks (heavy CPU usage)

#from multiprocessing import Process, cpu_count
#import time
#
#def counter(num):
#    count = 0
#    while count < num:
#        count += 1


#def main():
#    start = time.perf_counter()
#
#    print(cpu_count())
#
#    a = Process(target = counter, args = (100000000,))
#    b = Process(target = counter, args = (100000000,))
#    c = Process(target = counter, args = (100000000,))
#    d = Process(target = counter, args = (100000000,))
#    e = Process(target = counter, args = (100000000,))
#    f = Process(target = counter, args = (100000000,))
#    g = Process(target = counter, args = (100000000,))
#    h = Process(target = counter, args = (100000000,))
#     
#    
#    a.start()
#    b.start()
#    c.start()
#    d.start()
#    e.start()
#    f.start()
#    g.start()
#    h.start()
#
#    a.join() 
#    b.join()
#    c.join()
#    d.join()
#    e.join()
#    f.join()
#    g.join()
#    h.join() #como tengo 4 procesadores y 8 procesos, el SO los alterna y distribuye en los 4 nucleos disponibles. Eso hace que tarde aproximadamente el doble de tiempo.
#
#    end = time.perf_counter()
#    print("finished in", round(end-start,2) , "seconds")
#
#if __name__ == '__main__': #necesario si estoy en windows. Si creamos un child process, va a copiar el modulo pero no lo ejecutará
#   main()

