"clases, objetos, atributos"

class Car: #si es un programa pequeño, puede estar en main, si es un programa grande, conviene hacer un modulo aparte con esa clase

    wheels = 4 #class variable, iguales en todos los elem de esa clase.

    def __init__(self, make, model, year, color):#acá estarán las variables unicas de cada objeto.
        self.make = make #instance variable, son particulares a cada elemento de esa clase.
        self.model = model #instance variable
        self.year = year #instance variable
        self.color = color #instance variable

    def drive(self): #no va @classmethod porque usa instancias de clase.
        print("this", self.model,"is driving")

    def stop(self):
        print("this", self.model,"has stopped")

    