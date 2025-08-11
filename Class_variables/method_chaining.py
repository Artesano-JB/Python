
class Car: 


    def drive(self): 
        print("You drive the car")
        return self #permite que se puedan usar en cadena (method chaining)

    @staticmethod #debo escribir el self en cada caso. 
    def turn_on(self):
        print("You start the engine")
        return self
    #static method es útil para funciones que no dependen de self, es decir del estado de la instancia.

    def brake(self):
        print("You step on the brakes")
        return self
        

    def turn_off(self):
        print("You turn off the engine")
        return self

car = Car()
#car.turn_on(car).drive() #self = car, lo escribo porque si es estatico no se lo pasa
                         #automáticamente.
# el \ es un line continuation char
car.turn_on(car)\
.drive()\
.brake()\
.turn_off()