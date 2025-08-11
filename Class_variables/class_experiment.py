from car import Car

car_1 = Car("Toyota", "Corolla", 2020, "Red")
car_2 = Car("Tesla", "Ford", 2020, "Blue")

print(car_1.make)
print(car_1.model)
print(car_1.year)
print(car_1.color)

car_2.drive()
car_2.stop()

car_1.wheels = 2 #esto crea una nueva variable de instancia sólo para car_1 que pisa la variable de clase general por un valor particular.
                  #Entonces si bien generalmente la clase car tiene 4 ruedas, para car_1 tendrá 2.
print("car 1 has " + str(car_1.wheels) + " wheels")

Car.wheels = 2 #esto modifica la class variable para todos los objetos.

print("car 2 has " + str(car_2.wheels) + " wheels")
