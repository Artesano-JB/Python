
"abstract classes"
#prevents user from creating object of that class. Useful for unfinished or incomplete classes
#compels a user to override abstract methdos in a child class
#abstract class = class which contains one or more abstract methods.
#abstract method = method that has a declaration but not an implementation
from abc import ABC, abstractmethod


class Vehicle(ABC): # ABC lo convierte en clase abstracta (Abstract Base Class)
    @abstractmethod #esto impide que un usuario use vehicle.go(). Nos sirve pues no está definida todavía.
    def go(self):#le dice a la subclase: si heredas de mí, necesitas sobreescribir esta función.
        pass 
    @abstractmethod
    def stop(self):
        pass



class Car(Vehicle):
    def go(self): #overrides go
        print("You drive the car")
    def stop(self):
        print("Car has stopped")

class Motorcycle(Vehicle):
    def go(self):
        print("You drive the motorcycle")
    def stop(self):
        print("Motorcycle has stopped")

#vehicle = Vehicle()
car = Car()
motorcycle = Motorcycle()

car.go()
car.stop()
motorcycle.go()
motorcycle.stop()